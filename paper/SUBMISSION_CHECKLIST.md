# Final submission checklist — Nature Machine Intelligence

Manuscript: *Situation engineering: separating evidence applicability from availability in AI systems*
(G. Lim). Reviewed version: Git tag `v1.0.0` of https://github.com/leemgs/sage (the commit
hash is in `VERSION.txt` of this bundle). Everything below that says "verified" was checked by
script on the built PDFs (`python code/check_desk_reject.py` (includes `check_numbers.py`), `python code/check_references.py`,
`python code/audit_submission.py`, `python -m pytest code/tests`).

## 1. Files to upload

| File | Use |
|---|---|
| `Lim_situation_engineering_main.pdf` | Main manuscript (26 pages including Extended Data) |
| `Lim_situation_engineering_SI.pdf` | Supplementary Information (10 pages, Notes 1–15) |
| `Lim_situation_engineering_source.zip` | LaTeX source; compiles on its own (`./run.sh`) |
| `figures/*.pdf` | Vector files of Figs. 2–4 (Fig. 1 is drawn in LaTeX/TikZ inside the source) |
| `source_data/*.csv` | Source Data for every figure and table (reshaped from `paper/results`; see its README) |
| `cover_letter.md` | Version A (Article) or Version B (presubmission enquiry) |
| `reporting_summary_draft.md` | Answers to copy into the Nature Portfolio Reporting Summary web form |
| `VERSION.txt`, `MANIFEST.sha256` | Reviewed commit and file checksums |

## 2. Verified limits (Nature-family guidance; confirm on the journal site, which needs a login)

| Item | Limit | Manuscript |
|---|---|---|
| Abstract | ≤ 150 words | 149 |
| Main text (Introduction–Discussion, no floats) | ≤ 3,500 words | 3,497 (texcount 3,439) |
| Methods | ≈ 3,000 words | 2,967 (texcount 2,989) |
| Display items | ≤ 6 | 4 figures + 2 tables |
| Extended Data | ≤ 10 | 10 tables |
| Figure legends | ≤ 350 words each | ≤ 74 |
| References | ≤ 50 | 25, all cited, numbered in order of first citation, 25/25 verified against primary records |
| Text in figures | 5–7 pt | 5.1–6.2 pt |
| Numbers quoted in the text | equal to the archived results | 50/50 recomputed from the data (`code/check_numbers.py`) |
| Reproduction of the controlled results | documented commands regenerate the committed files | 11 files byte-identical in a clean clone; Figs. 2-4 regenerate with the pinned `matplotlib==3.11.2` (`bash code/check_reproducibility.sh`) |
| Total pages | **no limit could be confirmed** (the journal's guidelines need a login) | main PDF 26 pages (text to Methods end p. 19, references pp. 20–21, Extended Data pp. 22–26), SI 10 pages; limits are in words and display items |
| Width | nothing beyond the text block | no page wider; no overfull boxes |

## 3. Statements, ready to paste (identical to the manuscript)

**Funding.** No funding. The author received no specific funding for this work.

**Competing interests.** The author declares no competing interests.

**Author contributions.** G.L.: Conceptualization, Formal analysis, Investigation, Methodology,
Software, Validation, Visualization, Writing – original draft, Writing – review & editing.

**Ethics / human participants.** Three adult volunteer annotators labelled synthetic benchmark
items, agreed to take part, were not compensated and provided no personal data; the author reports
that institutional ethics review was not required (exempt / not applicable). Labels are released
without names.

**Use of generative AI.** Documented in Methods ("Ethics and use of generative AI"): AI assisted
drafting and software development; the author inspected the code, outputs, calculations and
references and is responsible for the manuscript. No empirical values were fabricated.

**Pre-registration.** `paper/PREREGISTRATION_E6_E7.md`, `_E8.md`, `_E9.md`, `_E10.md`; the Git
history timestamps each before the first study call.

**Data availability / Code availability.** Paste from `main.tex` (sections "Data availability",
"Code availability"). Both name tag `v1.0.0`; no DOI is claimed.

## 4. You still have to do (nobody else can)

0. **Push the tag `v1.0.0`.** The manuscript names this tag as the reviewed version, but the
   session that prepared the bundle may not push tags (the remote answered HTTP 403), so the tag
   exists only in that session. From any clone with push rights run, using the commit in
   `VERSION.txt`:
   ```bash
   git fetch origin
   git tag -a v1.0.0 <commit from VERSION.txt> -m "Reviewed version submitted to Nature Machine Intelligence"
   git push origin v1.0.0
   ```
   If you prefer not to tag, change the two sentences in "Data availability" and "Code availability"
   to name the commit hash instead, rebuild (`cd paper && ./run.sh`) and re-run the checks.
1. **Confirm the limits** on the journal's own Author Guidelines page (it requires a login that
   automated tools do not have): abstract, main text and Methods words, line numbers, article type.
2. **Ethics wording.** Check with Sungkyunkwan University that "institutional ethics review was not
   required" is correct for volunteer annotation of synthetic items.
3. **Cover letter, Version A.** Fill the two bracketed fields: suggested reviewers and excluded
   reviewers, and state whether a preprint exists. Reviewers must be your choice and free of
   conflicts of interest. Authors of cited works in your area (for example temporal QA and dialogue
   state tracking) are natural candidates; their current affiliations and e-mail addresses were not
   verified here.
4. **Article type.** Version A submits an Article; Version B asks the editor whether an Analysis fits
   better. Human agreement is low for most state slots (κ 0.20–0.49) and there is one proprietary
   family (Gemini), so the presubmission enquiry remains the safer first step.
5. **Reporting Summary.** Copy `reporting_summary_draft.md` into the Nature Portfolio web form and
   choose the matching life/behavioural/social or "not applicable" sections yourself.
6. **Archival DOI (optional).** Creating a GitHub Release of `v1.0.0` with the Zenodo integration
   enabled would mint a permanent DOI from `.zenodo.json`; this cannot be undone, so it was not done.
   If you do it, replace "no DOI is claimed" in the two statements with the DOI.

## 5. Known limitations the manuscript states (do not remove)

Co-designed synthetic benchmark; one proprietary family (Gemini); natural-text evidence only for the
temporal and scope categories with two models; human agreement from three volunteers and 70 items,
with temporal relevance ambiguous as coded; SituatedQA question texts not redistributed (no licence).
