#!/usr/bin/env python3
"""Assemble Source Data files (one CSV per figure/table) from the archived results.

Nothing is computed here beyond reshaping: every value is read from paper/results
(which is produced from the item-level raw responses by the analysis scripts) and
written to paper/source_data/ with a README that names the origin of each file.

Usage: python code/make_source_data.py
"""
from __future__ import annotations
import csv
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
R, OUT = ROOT / "paper/results", ROOT / "paper/source_data"


def j(name):
    return json.loads((R / name).read_text())


def write(name, header, rows):
    with (OUT / name).open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def stats_rows(name, study):
    d = j(name)
    rows = []
    for model, v in d["models"].items():
        for cond, c in v["conditions"].items():
            rows.append([study, model, cond, c["n"], c["accuracy"], *c["ci95"], c.get("mean_tokens"),
                         c.get("median_latency_ms"), "", "", ""])
        for key, c in v["contrasts"].items():
            rows.append([study, model, key, c["n_pairs"], "", "", "", "", "", c["delta"], *c["ci95"]])
    return rows


def main():
    OUT.mkdir(exist_ok=True)
    for src, dst in (("summary.csv", "Fig2_oracle_accuracy.csv"), ("by_category.csv", "Fig3_accuracy_by_category.csv"),
                     ("ablations.csv", "Fig4_ablations.csv"),
                     ("predicted_state_slots_summary.csv", "ExtendedData1_slot_sensing.csv")):
        shutil.copyfile(R / src, OUT / dst)
    hdr = ["study", "model", "condition_or_contrast", "n", "accuracy", "ci95_low", "ci95_high",
           "mean_tokens", "median_latency_ms", "paired_difference", "difference_ci95_low", "difference_ci95_high"]
    rows = []
    for name, study in (("e5_stats.json", "E5"), ("e6_stats.json", "E6"), ("e8_stats.json", "E8a"),
                        ("e10_stats.json", "E8a+E10")):
        rows.extend(stats_rows(name, study))
    write("ExtendedData2_6_10_prompting_studies.csv", hdr, rows)

    s = j("llm_sensor_summary.json")
    rows = []
    for name, v in {"rule_based": s["rule_sensor"], **s["models"]}.items():
        rows.append([name, v["end_to_end_accuracy"], v["cue_slot_accuracy"],
                     *[v["by_category"][k] for k in sorted(v["by_category"])],
                     *[v["slot_accuracy"][k] for k in v["slot_accuracy"]]])
    cats = sorted(s["rule_sensor"]["by_category"])
    slots = list(s["rule_sensor"]["slot_accuracy"])
    write("ExtendedData5_llm_sensors.csv",
          ["sensor", "end_to_end_accuracy", "cue_slot_accuracy", *[f"acc_{c}" for c in cats],
           *[f"slot_{k}" for k in slots]], rows)

    rows = []
    for name, study, h1, h2, extra in (
            ("e8_nl_stats.json", "E8b temporal", "nl_h1_situation_minus_structured",
             "nl_h2_dated_minus_undated_time_dependent", "nl_h2_dated_minus_undated_static_control"),
            ("e9_geo_stats.json", "E9 geographic", "geo_h1_situation_minus_structured",
             "geo_h2_located_minus_unlocated", None)):
        for model, v in j(name)["models"].items():
            for cond, acc in v["accuracy_pct"].items():
                rows.append([study, model, f"accuracy_{cond}", v["n"], acc, "", ""])
            for label, key in (("H1 situation-structured", h1), ("H2 context-undated", h2),
                               ("control (static items)", extra)):
                if key:
                    c = v[key]
                    rows.append([study, model, label, c["n"], c["estimate_pp"], *c["ci_pp"]])
    write("ExtendedData8_9_natural_text.csv",
          ["study", "model", "quantity", "n", "value_pct_or_pp", "ci95_low_pp", "ci95_high_pp"], rows)

    ag, rb, vr = j("human_iaa/agreement.json")["slots"], j("human_iaa/agreement_robustness.json")["slots"], \
        j("human_iaa/vs_reference.json")["majority_pct"]
    write("SupplementaryTable3_human_agreement.csv",
          ["slot", "n_items", "fleiss_kappa", "gwet_ac1", "most_frequent_label_share", "mean_pairwise_agreement",
           "pairwise_min", "pairwise_max", "unanimous_rate", "majority_equals_reference_pct"],
          [[k, ag[k]["n_items"], ag[k]["fleiss_kappa"], rb[k]["gwet_ac1"], rb[k]["most_frequent_label_share"],
            rb[k]["mean_pairwise_agreement"], *rb[k]["pairwise_agreement_range"], ag[k]["unanimous_rate"], vr[k]]
           for k in ag])

    (OUT / "README.md").write_text("""# Source Data

One CSV per figure or table, reshaped from the archived analysis outputs in `paper/results/`
(no value is computed here; see `code/make_source_data.py`). The analysis outputs are
produced from the item-level raw responses in `paper/results/raw*` by the scripts named in
the manuscript's Methods. Accuracies are fractions in [0, 1] unless a column says `pct`/`pp`.

| File | Content |
|---|---|
| `Fig2_oracle_accuracy.csv` | Fig. 2: accuracy of SCQA and the three controls (n = 4,200), with intervals |
| `Fig3_accuracy_by_category.csv` | Fig. 3: accuracy per category and system (n = 600 per category) |
| `Fig4_ablations.csv` | Fig. 4: accuracy and errors per component ablation |
| `ExtendedData1_slot_sensing.csv` | Extended Data Table 1: claim-level accuracy of the rule-based sensor |
| `ExtendedData2_6_10_prompting_studies.csv` | Extended Data Tables 2, 6 and 10: accuracy by condition with category-clustered 95% intervals, and paired differences (E5, E6, E8a, E10) |
| `ExtendedData5_llm_sensors.csv` | Extended Data Table 5: LLM and rule-based sensors |
| `ExtendedData8_9_natural_text.csv` | Extended Data Tables 8 and 9: SituatedQA temporal and geographic studies |
| `SupplementaryTable3_human_agreement.csv` | Supplementary Table 3: agreement of three annotators |

Fig. 1 is a schematic and has no data. Extended Data Tables 3, 4 and 7 (retrieval and agent
conditions by category) are computed from the raw files in `paper/results/raw_rag`,
`raw_agent`, `raw_e6` and `raw_e8` by `code/make_rag_table.py`.
SituatedQA question texts are not redistributed (the source states no licence).
""")
    print(f"Wrote {len(list(OUT.glob('*.csv')))} CSV files and README to {OUT}")


if __name__ == "__main__":
    main()
