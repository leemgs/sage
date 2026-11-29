# Human inter-annotator agreement (three volunteer annotators)

**Provenance: human annotations.** Three volunteer annotators, recruited by the author,
each completed one blinded packet of the 70-item stratified subset
(`paper/data/annotation_subset_70.jsonl`, 10 items per category) independently, using the
Excel workbooks from `code/annotation_workbooks.py` (query time shown, evidence as
readable lines, drop-down codebook values) and `paper/annotation_packets/ANNOTATOR_INSTRUCTIONS.md`.
The worked examples shown to annotators are not among the 70 items. Annotators were not
authors, received no compensation, and were asked not to discuss items or view the
manuscript or code; the author confirmed with annotator 2, whose labels match the
reference on every item, that the labels were their own judgement without AI tools,
the manuscript or the code. The author reports that institutional ethics review was not
required (exempt / not applicable). Names are not stored: files are `annotator_1..3.csv`.

**Data handling (before scoring).**
1. Returned workbooks were converted with `code/annotation_workbooks.py to-csv`
   (fixed columns restored from the original packets; ratings taken from the workbook).
2. Codebook rule applied mechanically: annotator 1 chose `action = ABSTAIN` but left
   `answer` blank on `modality-0422` and `temporal-0113`; the codebook says the answer
   repeats the action token, so `answer = ABSTAIN` was filled in.
3. Annotator 1's `answer` cell for `source_conflict-0262` (`action = ANSWER`) was empty
   in the returned workbook (the same file was uploaded twice; the annotator reports
   having typed an answer, most likely an unsaved edit). The author obtained that one
   value from annotator 1 afterwards without showing other annotators' labels:
   `answer = Cato`, entered on 2026-11-23. All slots therefore use all 70 items.

**Reproduce.**
```bash
python code/annotation_cli.py score --annotations paper/results/human_iaa \
  --out paper/results/human_iaa/agreement.json --provenance human_annotations
python code/annotation_cli.py adjudicate --annotations paper/results/human_iaa \
  --out paper/results/human_iaa/disagreements.csv
python code/human_vs_reference.py   # descriptive
```

`disagreements.csv` lists every item and slot without unanimous agreement; it has not
been adjudicated. `vs_reference.json` (descriptive, not pre-specified) compares labels
with the reference labels implied by each item's generated state. Interpretation caveat:
the walkthrough given to annotators summarises which slot usually decides each category
and suggests default values for the others, so agreement with the reference partly
reflects these instructions.

**Robustness to skewed labels (added 2026-11-29).** In six slots one label makes up
82-94% of all labels, which lowers Fleiss' kappa even when raters usually agree.
`python code/human_agreement_robustness.py` adds Gwet's AC1 (multi-rater, nominal), the
share of the most frequent label, and pairwise agreement (`agreement_robustness.json`;
Supplementary Table 3). AC1 is 0.73-0.98 for every slot except temporal relevance
(-0.06; pairwise agreement 21-61%), so the temporal disagreement is genuine, not a
skew artefact. Pairwise agreement depends on the pair: on answer, action, modality and
scope annotators 2 and 3 agree on 97-100% of items, whereas pairs that include annotator 1
agree on 69-79%. On temporal relevance even annotators 2 and 3 agree on only 61%.
