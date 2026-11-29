# Source Data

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
