#!/usr/bin/env python3
"""Cross-check the numbers quoted in the manuscript against the result files.

Each claim is recomputed from the archived data (paper/results) and the expected
string must occur in the LaTeX sources of the abstract, main text, Methods or
Extended Data captions. Fails closed: exit code 1 if any claim is missing, so a
number that was edited in the text, or a result that changed after the text was
written, cannot go unnoticed.

Usage: python code/check_numbers.py
"""
from __future__ import annotations
import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
P, R = ROOT / "paper", ROOT / "paper/results"
SECTIONS = ["006_abstract_nmi", "010_introduction_nmi", "015_situation_engineering", "025_results_ncs",
            "026_results_e5", "060_discussion", "070_methods"]


def norm(tex):
    tex = re.sub(r"(?m)(?<!\\)%.*$", "", tex)
    tex = tex.replace("\\%", "%").replace("~", " ").replace("\\,", "").replace("--", "-")
    tex = tex.replace("$", "")
    return " ".join(tex.split())


TEXT = norm("\n".join((P / "section" / f"{s}.tex").read_text() for s in SECTIONS))


def j(path):
    return json.loads((R / path).read_text())


def num(x, signed=True, d=1):
    v = round(x, d)
    if v == 0:
        return f"{0:.{d}f}"
    return f"{v:+.{d}f}" if signed else f"{v:.{d}f}"


def ci(lo, hi, scale=100):
    return f"[{num(lo * scale)}, {num(hi * scale)}]"


def jsonl(path):
    out = {}
    for line in Path(path).read_text().splitlines():
        if line.strip():
            r = json.loads(line)
            if r.get("error") is None:
                out[(r["model"], r["id"], r["condition"])] = r
    return out


def temporal_acc(files, condition):
    """Pooled temporal-item accuracy (%) over the given raw files, one value per model."""
    per = defaultdict(list)
    for f in files:
        for (m, i, c), r in jsonl(f).items():
            if c == condition and i.startswith("temporal-"):
                per[m].append(int(r["correct"]))
    return {m: 100 * sum(v) / len(v) for m, v in per.items()}


claims = []  # (label, expected string)


def want(label, expected):
    claims.append((label, expected))


# --- controlled results -------------------------------------------------------------
summ = {r["method"]: float(r["accuracy"]) for r in csv.DictReader(open(R / "summary.csv"))}
for name, key in (("SCQA", "SCQA"), ("lexical retrieval", "Lexical-RAG"), ("recency ranking", "Recency-RAG")):
    want(f"controlled accuracy {name}", f"{100 * summ[key]:.1f}%")
want("latest-mention accuracy", f"{100 * summ[[k for k in summ if k.lower().startswith('latest')][0]]:.1f}%")
sc = {r["condition"]: float(r["accuracy"]) for r in csv.DictReader(open(R / "state_conditions_summary.csv"))}
want("predicted-state accuracy", f"{100 * sc['predicted_state']:.1f}%")
want("corrupted-state accuracy", f"{100 * sc['corrupted_state']:.1f}%")
abl = list(csv.DictReader(open(R / "ablations.csv")))
want("ablation errors", f"exactly {abl[1]['errors']} errors")

# --- E5, E6, E8a: situation - structured ---------------------------------------------
tok_ratios, sens_deltas = [], []
for tag, f in (("E5", "e5_stats.json"), ("E6", "e6_stats.json"), ("E8a", "e8_stats.json")):
    for m, v in j(f)["models"].items():
        d = v["contrasts"]["situation_minus_structured"]
        want(f"{tag} situation-structured {m}", num(100 * d["delta"]))
        if tag == "E6" and "llama" in m:
            want("E6 Llama CI", f"{num(100 * d['delta'])} {ci(*d['ci95'])}")
        if tag != "E8a":
            c = v["conditions"]
            tok_ratios.append(c["situation"]["mean_tokens"] / c["direct"]["mean_tokens"])
want("situation/direct token ratio min-max", f"{min(tok_ratios):.1f}-{max(tok_ratios):.1f} times")
for f in ("sensitivity/e5_stats.json", "sensitivity/e6_stats.json"):
    for m, v in j(f)["models"].items():
        d = v["contrasts"]["situation_minus_structured"]
        sens_deltas.append(100 * d["delta"])
        if "llama" in m:
            want("sensitivity Llama", f"{num(100 * d['delta'])} {ci(*d['ci95'])}")
want("sensitivity range", f"{num(max(sens_deltas))} to {num(min(sens_deltas))} points")
# records changed by the sensitivity rescoring for Llama
a = jsonl(R / "raw_e6/main/e5_llama_4_maverick.jsonl")
b = jsonl(R / "sensitivity/e6/e5_llama_4_maverick.jsonl")
changed = sum(1 for k in a if k in b and a[k]["correct"] != b[k]["correct"])
want("Llama records changed by rescoring", f"changes {changed} Llama records")
tr = j("e8_truncation.json")["models"]["recursive/flint-v1.0:free"]["situation_minus_structured_untruncated"]
want("Flint untruncated contrast", f"{num(tr['estimate_pp'])} [{num(tr['ci_pp'][0])}, {num(tr['ci_pp'][1])}]")

# --- metadata removal (retrieval without metadata) -----------------------------------
rag, meta = {}, {}
for files in (sorted((R / "raw_rag").glob("e5_gemini_*.jsonl")), sorted((R / "raw_e6/rag").glob("*.jsonl")),
              sorted((R / "raw_e8/rag").glob("*.jsonl"))):
    rag.update(temporal_acc(files, "direct"))
for files in (sorted((R / "raw").glob("e5_gemini_*.jsonl")), sorted((R / "raw_e6/main").glob("*.jsonl")),
              sorted((R / "raw_e8/main").glob("*.jsonl"))):
    for cond in ("structured", "situation"):
        for m, v in temporal_acc(files, cond).items():
            meta.setdefault(m, {})[cond] = v
want("temporal accuracy without metadata, per model",
     f"falls to {min(rag.values()):.0f}-{max(rag.values()):.0f}% in each of the {len(rag)} models".replace("9 models", "nine models"))
gem = [v for m, v in rag.items() if "gemini" in m]
want("Gemini mean temporal accuracy without metadata", f"Gemini mean {sum(gem) / len(gem):.1f}%")
want("temporal accuracy with metadata, per model",
     f"{min(min(v.values()) for v in meta.values()):.0f}-{max(max(v.values()) for v in meta.values()):.0f}% with metadata")
if not all(rag[m] < meta[m]["structured"] for m in rag):
    claims.append(("pre-registered H2 does not hold in every model", "\0"))
want("Gemini agent temporal", f"{sum(v := temporal_acc(sorted((R / 'raw_agent').glob('*.jsonl')), 'agent').values()) / len(v):.1f}%")
want("E6 agent temporal", f"{sum(v := temporal_acc(sorted((R / 'raw_e6/agent').glob('*.jsonl')), 'agent').values()) / len(v):.1f}%")

# --- E7 LLM sensors ----------------------------------------------------------------------
s = j("llm_sensor_summary.json")
want("rule sensor accuracy", f"{100 * s['rule_sensor']['end_to_end_accuracy']:.1f}%")
llm = [m["end_to_end_accuracy"] for m in s["models"].values()]
want("LLM sensor accuracy range", f"{100 * min(llm):.1f}-{100 * max(llm):.1f}%")
nontemp = lambda x: 100 * sum(v for k, v in x["by_category"].items() if k != "temporal") / 6
want("rule sensor non-temporal accuracy", f"{nontemp(s['rule_sensor']):.1f}%")
want("LLM sensor non-temporal range",
     f"{min(nontemp(m) for m in s['models'].values()):.1f}-{max(nontemp(m) for m in s['models'].values()):.1f}%")
temp = [100 * x["by_category"]["temporal"] for x in [s["rule_sensor"], *s["models"].values()]]
want("temporal accuracy across sensors", f"{min(temp):.0f}-{max(temp):.0f}%")

# --- natural text -----------------------------------------------------------------------------
h2s, h1s = [], []
for f, key_h1, key_h2 in (("e8_nl_stats.json", "nl_h1_situation_minus_structured", "nl_h2_dated_minus_undated_time_dependent"),
                          ("e9_geo_stats.json", "geo_h1_situation_minus_structured", "geo_h2_located_minus_unlocated")):
    for m, v in j(f)["models"].items():
        h1, h2 = v[key_h1], v[key_h2]
        want(f"{f} H2 {m}", f"{num(h2['estimate_pp'])} [{num(h2['ci_pp'][0])}, {num(h2['ci_pp'][1])}]")
        h1s.append(h1["estimate_pp"]); h2s.append(h2["estimate_pp"])
want("natural-text H1 range", f"{num(min(h1s))} to {num(max(h1s))} points")
want("abstract natural-text gain", f"{min(h2s):.0f}-{max(h2s):.0f} points")
for m, v in j("e8_nl_stats.json")["models"].items():
    want(f"E8b control {m}", num(v["nl_h2_dated_minus_undated_static_control"]["estimate_pp"]))
want("E9 items", f"{next(iter(j('e9_geo_stats.json')['models'].values()))['n']} geographic")

# --- human agreement -----------------------------------------------------------------------------
ag = j("human_iaa/agreement.json")["slots"]
rb = j("human_iaa/agreement_robustness.json")["slots"]
vr = j("human_iaa/vs_reference.json")["majority_pct"]
others = [k for k in ag if k != "temporal_state"]
want("Fleiss kappa range (seven slots)", f"{min(ag[k]['fleiss_kappa'] for k in others):.2f}-{max(ag[k]['fleiss_kappa'] for k in others):.2f}")
want("temporal kappa", num(ag["temporal_state"]["fleiss_kappa"], d=2))
want("AC1 range", f"{min(rb[k]['gwet_ac1'] for k in others):.2f}-{max(rb[k]['gwet_ac1'] for k in others):.2f}")
want("temporal AC1", num(rb["temporal_state"]["gwet_ac1"], d=2))
dom = [100 * rb[k]["most_frequent_label_share"] for k in rb if rb[k]["most_frequent_label_share"] > .8]
want("dominant-label share", f"{len(dom)} slots one label makes up {min(dom):.0f}-{max(dom):.0f}%".replace("6 slots", "six slots"))
want("majority = reference, temporal", f"{vr['temporal_state']:.0f}%")
want("majority = reference, other slots", f"{min(vr[k] for k in others):.0f}-{max(vr[k] for k in others):.0f}%")

# --- model and developer counts --------------------------------------------------------------------------
models = {m for f in ("e5_stats.json", "e6_stats.json", "e8_stats.json") for m in j(f)["models"]}
developers = {m.split("/")[0] for m in models}
want("model count", "nine models")
want("developer count", "seven developers")
if len(models) != 9 or len(developers) != 7:
    claims.append((f"data has {len(models)} models and {len(developers)} developers, not 9 and 7", "\0"))

# --- the cover letter and the response to reviewers quote the same results -------------------------
def norm_md(path):
    t = Path(path).read_text().replace("\u2013", "-").replace("\u2212", "-").replace("\u2192", "->")
    return " ".join(t.split())


DOCS = {"cover letter": norm_md(P / "COVER_LETTER.md"), "response to reviewers": norm_md(P / "RESPONSE_TO_REVIEWERS.md"),
        "presubmission enquiry": norm_md(P / "PRESUBMISSION_ENQUIRY.md")}
doc_claims = []  # (document, label, expected)


def want_doc(doc, label, expected):
    doc_claims.append((doc, label, expected))


for doc in DOCS:
    want_doc(doc, "controlled predicted/corrupted accuracy", f"{100 * sc['predicted_state']:.1f}%")
    want_doc(doc, "controlled corrupted accuracy", f"{100 * sc['corrupted_state']:.1f}%")
want_doc("cover letter", "natural-text gain", f"{min(h2s):.0f}-{max(h2s):.0f} points")
want_doc("cover letter", "AC1 range", f"{min(rb[k]['gwet_ac1'] for k in others):.2f}-{max(rb[k]['gwet_ac1'] for k in others):.2f}")
want_doc("cover letter", "Fleiss kappa range", f"{min(ag[k]['fleiss_kappa'] for k in others):.2f}-{max(ag[k]['fleiss_kappa'] for k in others):.2f}")
want_doc("cover letter", "model and developer counts", "nine models from seven developers")
for _doc in ("presubmission enquiry",):
    want_doc(_doc, "natural-text gain", f"{min(h2s):.0f}-{max(h2s):.0f}")
    want_doc(_doc, "sensor accuracy", f"{100 * s['rule_sensor']['end_to_end_accuracy']:.1f}% to {100 * min(llm):.0f}-{100 * max(llm):.0f}%")
    want_doc(_doc, "AC1 range", f"AC1 {min(rb[k]['gwet_ac1'] for k in others):.2f}-{max(rb[k]['gwet_ac1'] for k in others):.2f}")
    want_doc(_doc, "temporal AC1", f"AC1 is {num(rb['temporal_state']['gwet_ac1'], d=2)}")
    want_doc(_doc, "dominant-label share", f"{min(dom):.0f}-{max(dom):.0f}%")
    want_doc(_doc, "temporal pairwise agreement", f"{100 * rb['temporal_state']['mean_pairwise_agreement']:.0f}%")
    want_doc(_doc, "controlled accuracy", "100%")
    want_doc(_doc, "predicted/corrupted", f"{100 * sc['predicted_state']:.1f}% with text-inferred")
    want_doc(_doc, "corrupted", f"{100 * sc['corrupted_state']:.1f}% under corruption")
    want_doc(_doc, "models and developers", "nine language models from seven developers")
    want_doc(_doc, "natural questions", f"{j('e8_nl_stats.json')['models'][next(iter(j('e8_nl_stats.json')['models']))]['n'] + next(iter(j('e9_geo_stats.json')['models'].values()))['n']} natural")
temporal_gain = [v["nl_h2_dated_minus_undated_time_dependent"]["estimate_pp"] for v in j("e8_nl_stats.json")["models"].values()]
want_doc("response to reviewers", "temporal gain range", f"{min(temporal_gain):.0f}-{max(temporal_gain):.0f} points")
want_doc("response to reviewers", "dominant-label share", f"{min(dom):.0f}-{max(dom):.0f}%")
want_doc("response to reviewers", "temporal AC1", num(rb["temporal_state"]["gwet_ac1"], d=2).replace("-", "-"))
want_doc("response to reviewers", "temporal pairwise agreement", f"{100 * rb['temporal_state']['mean_pairwise_agreement']:.0f}%")
want_doc("response to reviewers", "temporal pairwise range",
         f"{100 * rb['temporal_state']['pairwise_agreement_range'][0]:.0f}-{100 * rb['temporal_state']['pairwise_agreement_range'][1]:.0f}%")
want_doc("response to reviewers", "majority = reference range", f"{min(vr[k] for k in others):.0f}-{max(vr[k] for k in others):.0f}%")
want_doc("response to reviewers", "majority = reference, temporal", f"{vr['temporal_state']:.0f}%")


def main():
    missing = [(label, exp) for label, exp in claims if exp not in TEXT]
    missing += [(f"{doc}: {label}", exp) for doc, label, exp in doc_claims if exp not in DOCS[doc]]
    for label, exp in missing:
        print(f"MISSING in text: {label}: expected {exp!r}")
    total = len(claims) + len(doc_claims)
    print(f"{total - len(missing)}/{total} numeric claims found in the manuscript text and cover documents")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
