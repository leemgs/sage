# SAGE — Reference Audit (2026-12-31)

> **What this page gives you:** a live check of all 25 references in the SAGE manuscript (`paper/section/095_reference_nature.tex`) — every entry verified, 2 rendering fixes with evidence, a reproducible PDF rebuild, and the notes left for the authors.

## At a glance

| Metric | Value | Source |
|---|---|---|
| 📚 References checked | **25** (`\bibitem` entries; 0 duplicates) | §1 Audit summary |
| ✅ Verified real / existing | **25 / 25** | §1 |
| ✅ Verified, no change | **23** (산출) | counted from §3 rows |
| 🛠️ Fixed | **2** (1 wrong URL, 1 title hyphen) | §1, §2 |
| ❌ Hallucinated · retracted | **0 · 0** | §1 |
| 🔗 Cited ↔ bibliography | **25 / 25** cited, 0 undefined, 0 uncited | §1 |
| 📄 Rebuilt PDFs | `main.pdf` 26 pp. · `supplementary.pdf` 10 pp. (both unchanged) | §1 |
| ⚠️ Author-decision notes | **5** (산출) | counted from §4 list |

> [!NOTE]
> Values marked (산출) were counted directly from this file's own rows (§3 table, §4 list); every other value is quoted from §1. Audit date 2026-12-31 (Asia/Seoul).

### Verification outcome by category

```mermaid
pie showData title Outcome of the 25 references (counted from §3 rows)
    "Verified - no change" : 23
    "URL fixed" : 1
    "Title hyphen fixed" : 1
```

### Which sources confirmed the references

Each reference was checked against one or more sources (legend in §3); the bars count how many of the 25 rows list each source.

```mermaid
xychart-beta
    title "Rows citing each verification source (counted from §3, 산출)"
    x-axis [ "CR", "OA", "WS", "AX", "ACL", "OR", "NP", "OL" ]
    y-axis "References" 0 --> 16
    bar [14, 13, 10, 6, 4, 4, 3, 1]
```

| Code | Source | Rows (산출) |
|---|---|---:|
| CR | Crossref REST API | 14 |
| OA | OpenAlex API (`is_retracted`) | 13 |
| WS | web search / publisher page | 10 |
| AX | arXiv API + abs page | 6 |
| ACL | ACL Anthology | 4 |
| OR | OpenReview live forum page | 4 |
| NP | NeurIPS proceedings metadata | 3 |
| OL | Open Library API | 1 |

### How the audit was run

```mermaid
flowchart LR
    A["25 bibitem entries<br/>095_reference_nature.tex"] --> B["Query primary records<br/>CR, OA, ACL, AX, NP, OL"]
    B --> C["Open OpenReview IDs<br/>in a live browser"]
    C --> D["Request all 25 URLs live<br/>DOI redirect check"]
    D --> E{"Field or URL<br/>mismatch?"}
    E -- "2 entries" --> F["Fix chen2021timeqa URL<br/>+ kim2025tdbench title"]
    E -- "23 entries" --> G["Verified, no change"]
    F --> H["./run.sh rebuild twice<br/>identical SHA-256"]
    G --> H
    H --> I["Update PDF lines in<br/>paper/SHA256SUMS.txt"]
```

> [!TIP]
> The full 25-row verification table in §3 is folded — expand it, or search for the bib key.

---


Full live verification, correction and PDF rebuild of every reference in the
Nature Machine Intelligence submission of **SAGE** (`leemgs/sage`,
*Situation engineering: separating evidence applicability from availability in AI systems*).

- **Audit date:** 2026-12-31 (Asia/Seoul)
- **Base commit:** `92d8e91631bc7031656e0e4ac037c9bf64306118` (`main`)
- **Bibliography source audited:** `paper/section/095_reference_nature.tex`
  (embedded `\begin{thebibliography}{25}`, 25 `\bibitem` entries; the repo has no `.bib`
  file and the build needs no BibTeX). `paper/supplementary.tex` contains no citations or
  bibliography of its own.
- **Manuscript entry point / build:** `paper/main.tex`, built with `paper/run.sh`
  (3 × `pdflatex` for `main.pdf` and 3 × `pdflatex` for `supplementary.pdf`,
  `SOURCE_DATE_EPOCH=1794700800`, `\pdftrailerid{}` for reproducible output).
- **Rebuilt deliverables:** `paper/main.pdf` (26 pp., 473,208 bytes) and
  `paper/supplementary.pdf` (10 pp., 226,107 bytes).

## 1. Audit summary

| Item | Result |
|---|---:|
| Unique references audited | **25** (25 `\bibitem` entries; duplicate keys/entries 0) |
| `\cite` ↔ bibliography sync | **25 / 25 cited, 0 undefined, 0 uncited** |
| Verified real / existing | **25 / 25** |
| Hallucinated or nonexistent | **0** (one *URL* pointed to a nonexistent OpenReview note; corrected — see §2) |
| Retracted | **0** (14 DOI records checked in OpenAlex `is_retracted=false`; arXiv/OpenReview/ACL/NeurIPS pages show no retraction/withdrawal) |
| References modified | **2 entries** (`chen2021timeqa` URL; `kim2025tdbench` title hyphen) |
| Wrong URL fixed | **1** (`chen2021timeqa`: OpenReview forum `Mn1lWz3F4x` → `9-LSfSU74n-`) |
| Title typography fixed | **1** (`kim2025tdbench`: `question answering` → `question-answering`) |
| DOI / URL added | **0** (all 25 entries already carried a DOI/official URL; all verified live) |
| LaTeX errors in rebuild | **0** (`main.log`, `supplementary.log`: 0 `!` errors, 0 undefined citations/references) |
| `??` in rebuilt `main.pdf` | **0** |
| Page counts | `main.pdf` **26** (unchanged), `supplementary.pdf` **10** (unchanged) |

No claim, number, experimental prose, section text or figure was edited; the only source
change is in the two bibliography entries above, plus the rebuilt PDFs, the matching checksum
lines in `paper/SHA256SUMS.txt`, and this report.

### Build verification

| Check | Result |
|---|---|
| `./run.sh` (TinyTeX TeX Live 2026 `pdflatex`, 3+3 passes) | exit 0 |
| `main.log` errors / undefined references or citations | 0 / 0 |
| `supplementary.log` errors / undefined references or citations | 0 / 0 |
| `main.pdf` pages / bytes / SHA-256 | 26 / 473,208 / `d8abee3530ac7b53b6bec42f2ac7b6cb3888d95c35665375a47636a9b90bbba1` |
| `supplementary.pdf` pages / bytes / SHA-256 | 10 / 226,107 / `e23d6a9ab05d5bd2bbc3b184e52541956a59a31934a853a11d3b21d907638d75` |
| Rebuild determinism (`./run.sh` run twice) | identical SHA-256 both runs |
| `sha256sum -c paper/SHA256SUMS.txt` | all reference/PDF-related entries OK; one **pre-existing** mismatch in `../code/annotation_cli.py` (see §5) |

## 2. Corrections applied — before / after with evidence

| # | Key | Field | Before | After | Evidence |
|---:|---|---|---|---|---|
| 1 | `chen2021timeqa` | `\refurl` | `https://openreview.net/forum?id=Mn1lWz3F4x` | `https://openreview.net/forum?id=9-LSfSU74n-` | Live OpenReview forum `Mn1lWz3F4x` returns **“The Note Mn1lWz3F4x was not found”**. OpenReview search for the title returns the accepted record *A Dataset for Answering Time-Sensitive Questions* (Wenhu Chen, Xinyi Wang, William Yang Wang; NeurIPS 2021 Datasets and Benchmarks Track, Round 2, Paper 19, Decision: Accept) at `https://openreview.net/forum?id=9-LSfSU74n-`. Official proceedings page (`datasets-benchmarks-proceedings.neurips.cc/.../1f0e3dad99908345f7439f8ffabdffc4-Abstract-round2.html`) and NeurIPS virtual poster 29880 also confirm title, authors, venue, year. |
| 2 | `kim2025tdbench` | title | `… factual time-sensitive question answering in large language models.` | `… factual time-sensitive question-answering in large language models.` | ICLR 2026 proceedings page (`proceedings.iclr.cc/paper_files/paper/2026/hash/2cbeff05cd646fcc09f6c3c48ba56f74-Abstract-Conference.html`) and OpenReview `W7RNxsTKKZ` give the title *Harnessing Temporal Databases for Systematic Evaluation of Factual Time-Sensitive Question-Answering in Large Language Models*; the compound modifier is hyphenated. |

No DOI, page range, author, venue or year was changed: all other fields matched their
primary records exactly.

## 3. Complete verification table (all 25 references)

<details>
<summary>Full verification table — all 25 references, one row per reference</summary>


Legend — **CR**: Crossref REST API `https://api.crossref.org/works/<DOI>`; **AX**: arXiv
API `https://export.arxiv.org/api/query?id_list=<id>` + `https://arxiv.org/abs/<id>`;
**ACL**: `https://aclanthology.org/<id>.bib` + landing page; **OR**: OpenReview live forum
page (note ID); **NP**: `proceedings.neurips.cc` / `datasets-benchmarks-proceedings.neurips.cc`
metadata; **OL**: Open Library API; **OA**: OpenAlex API (`is_retracted`); **WS**: web search /
publisher page.

| # | Key | Reference (as printed) | Verified record / ID | Source(s) | Status |
|---:|---|---|---|---|---|
| 1 | `zhang2021situatedqa` | Zhang & Choi, *SituatedQA: incorporating extra-linguistic contexts into QA* | EMNLP 2021, pp. 7371–7387; DOI `10.18653/v1/2021.emnlp-main.586`; ACL `2021.emnlp-main.586`; URL HTTP 200 | ACL, CR, OA | Verified |
| 2 | `vu2023freshqa` | Vu et al., *FreshLLMs: refreshing large language models with search engine augmentation* | Findings of ACL 2024, pp. 13697–13720; DOI `10.18653/v1/2024.findings-acl.813`; ACL `2024.findings-acl.813`; URL HTTP 200 | ACL, CR, OA | Verified |
| 3 | `meem2024pat` | Meem, Rashid, Dong & Hristidis, *PAT-Questions: a self-updating benchmark for present-anchored temporal question-answering* | Findings of ACL 2024, pp. 13129–13148; DOI `10.18653/v1/2024.findings-acl.777`; ACL `2024.findings-acl.777`; URL HTTP 200 | ACL, CR, OA | Verified |
| 4 | `chen2021timeqa` | Chen, Wang & Wang, *A dataset for answering time-sensitive questions* | NeurIPS 2021 Track on Datasets and Benchmarks 1, Round 2, Paper 19 (Accept); OR `9-LSfSU74n-`; arXiv `2108.06314`; NeurIPS proceedings hash `1f0e3dad…` | OR, NP, AX | **URL fixed** (old OR ID not found) |
| 5 | `chen2025chronoqa` | Chen et al., *A question answering dataset for temporal-sensitive retrieval-augmented generation (ChronoQA)* | *Sci. Data* **12**, 1855 (2025); DOI `10.1038/s41597-025-06098-y`; Crossref issued 2025-11-21; first author Ziyang Chen | CR, OA, WS (nature.com, PMC) | Verified |
| 6 | `lewis2020rag` | Lewis et al., *Retrieval-augmented generation for knowledge-intensive NLP tasks* | NeurIPS **33**, 9459–9474 (2020); arXiv `2005.11401`; NeurIPS proceedings page (`…/2020/hash/6b493230…`) confirms vol. 33, pp. 9459–9474 | AX, NP | Verified (URL is arXiv) |
| 7 | `asai2024selfrag` | Asai, Wu, Wang, Sil & Hajishirzi, *Self-RAG: learning to retrieve, generate, and critique through self-reflection* | ICLR 2024 (oral); OR `hSyW5go0v8`; arXiv `2310.11511` | OR, WS (official repo BibTeX) | Verified |
| 8 | `yao2023react` | Yao et al., *ReAct: synergizing reasoning and acting in language models* | ICLR 2023 (notable top 5%); OR `WE_vluYUL-X`; arXiv `2210.03629` | OR, WS | Verified |
| 9 | `schick2023toolformer` | Schick et al., *Toolformer: language models can teach themselves to use tools* | NeurIPS **36**, 68539–68551 (2023); proceedings page `d842425e…-Abstract-Conference.html` metadata | NP, WS | Verified |
| 10 | `mei2025context` | Mei et al., *A survey of context engineering for large language models* | arXiv `2507.13334` (v1 2025-07-17), first author Lingrui Mei | AX, WS | Verified |
| 11 | `zhong2026harness` | Zhong & Zhu, *AI harness engineering: a runtime substrate for foundation-model software agents* | arXiv `2605.13357` (2026-05-13), Hailin Zhong, Shengxin Zhu | AX, WS | Verified |
| 12 | `lin2026ahe` | Lin et al., *Agentic harness engineering: observability-driven automatic evolution of coding-agent harnesses* | arXiv `2604.25850` (2026-04-28), first author Jiahang Lin | AX, WS | Verified |
| 13 | `kim2025tdbench` | Kim, Wang, Xie & Whang, *Harnessing temporal databases for systematic evaluation of factual time-sensitive question-answering in large language models* | ICLR 2026 Poster (Submission 16700); OR `W7RNxsTKKZ`; arXiv `2508.02045`; published 26 Jan 2026 | OR, AX, WS | **Title hyphen fixed** |
| 14 | `barwise1983situations` | Barwise & Perry, *Situations and Attitudes* | MIT Press, 1983; ISBN `0262021897` (Open Library OL3504568M, 352 pp.) | OL | Verified |
| 15 | `mccarthy1969problems` | McCarthy & Hayes, *Some philosophical problems from the standpoint of artificial intelligence* | *Machine Intelligence 4* (eds Meltzer & Michie), pp. 463–502, Edinburgh Univ. Press, 1969; author PDF at Stanford (51 pp., title/authors/year 1969 match, HTTP 200) | WS (APICe record), live PDF | Verified |
| 16 | `kowalski1986event` | Kowalski & Sergot, *A logic-based calculus of events* | *New Gener. Comput.* **4**, 67–95 (1986); DOI `10.1007/BF03037383` | CR, OA | Verified |
| 17 | `reiter2001knowledge` | Reiter, *Knowledge in Action: Logical Foundations for Specifying and Implementing Dynamical Systems* | MIT Press, 2001; DOI `10.7551/mitpress/4074.001.0001`; OpenAlex full title confirms subtitle | CR, OA | Verified |
| 18 | `allen1983interval` | Allen, *Maintaining knowledge about temporal intervals* | *Commun. ACM* **26**(11), 832–843 (1983); DOI `10.1145/182.358434` | CR, OA | Verified |
| 19 | `alchourron1985logic` | Alchourrón, Gärdenfors & Makinson, *On the logic of theory change: partial meet contraction and revision functions* | *J. Symb. Logic* **50**(2), 510–530 (1985); DOI `10.2307/2274239` | CR, OA | Verified |
| 20 | `doyle1979truth` | Doyle, *A truth maintenance system* | *Artif. Intell.* **12**(3), 231–272 (1979); DOI `10.1016/0004-3702(79)90008-0` | CR, OA | Verified |
| 21 | `kaelbling1998pomdp` | Kaelbling, Littman & Cassandra, *Planning and acting in partially observable stochastic domains* | *Artif. Intell.* **101**(1–2), 99–134 (1998); DOI `10.1016/S0004-3702(98)00023-X` | CR, OA | Verified |
| 22 | `henderson2014second` | Henderson, Thomson & Williams, *The second dialog state tracking challenge* | SIGDIAL 2014, pp. 263–272; ACL `W14-4337`; DOI `10.3115/v1/W14-4337` | ACL, CR, OA | Verified |
| 23 | `snodgrass1992temporal` | Snodgrass, *Temporal databases* | In *Theories and Methods of Spatio-Temporal Reasoning in Geographic Space* (eds Frank, Campari & Formentini), LNCS **639**, pp. 22–64, Springer 1992; DOI `10.1007/3-540-55966-3_2` | CR, WS (Springer book page) | Verified |
| 24 | `vanbenthem1996dynamic` | van Benthem, *Dynamic logic for belief revision* | *J. Appl. Non-Classical Logics* **17**(2), 129–155 (2007); DOI `10.3166/jancl.17.129-155` | CR, OA | Verified |
| 25 | `stalnaker2002common` | Stalnaker, *Common ground* | *Linguist. Philos.* **25**(5–6), 701–721 (2002); DOI `10.1023/A:1020867916902` | CR, OA | Verified |

</details>


### URL / DOI resolution checks

- All 25 reference URLs were requested live. ACL Anthology, arXiv, NeurIPS proceedings,
  Stanford PDF and OpenReview (via a live browser session; scripted API access is web-challenge
  403) returned the expected pages. DOI links resolve with HTTP 302 to the publisher
  (`doi.org/10.7551/…`, `10.1145/…`, `10.3166/jancl.17.129-155` publisher pages return 403 to
  scripted GETs, but the Crossref records and `doi.org` redirects confirm the DOIs).
- OpenReview IDs were opened in a live browser because OpenReview blocks automated API
  clients with a challenge: `WE_vluYUL-X`, `hSyW5go0v8`, `W7RNxsTKKZ` opened their papers;
  `Mn1lWz3F4x` returned “The Note … was not found”.

## 4. Conflicts and author-decision notes

1. **Citation-key years differ from printed publication years (cosmetic, not visible in the
   PDF).** `vu2023freshqa` prints (2024) (Findings of ACL 2024), `vanbenthem1996dynamic`
   prints (2007) (*JANCL* 17, 2007), and `kim2025tdbench` prints (2026) (ICLR 2026). Keys were
   left unchanged to keep the diff confined to the two rendering fixes and to avoid touching
   `\cite` sites/`paper/results/reference_check.json`.
2. **`chen2021timeqa` URL provenance.** The wrong forum ID (`Mn1lWz3F4x`) was not caught by
   `code/check_references.py` because its OpenReview branch falls back to an arXiv title
   search when openreview.net is unreachable (it never validates the forum ID itself). The
   replacement `9-LSfSU74n-` was opened live and shows the accepted NeurIPS 2021 D&B Paper 19.
   Optional follow-up (outside reference scope): make `check_references.py` verify OpenReview
   IDs, or replace the URL with the NeurIPS proceedings page
   `https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/1f0e3dad99908345f7439f8ffabdffc4-Abstract-round2.html`.
3. **`lewis2020rag` and `schick2023toolformer` link style.** `lewis2020rag` keeps its arXiv URL
   (resolves), while the archival NeurIPS 33 page was also verified
   (`https://proceedings.neurips.cc/paper_files/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html`);
   `schick2023toolformer` already uses the NeurIPS proceedings page. No change made.
4. **`barwise1983situations` link.** Open Library ISBN URL works in a browser (it passes a
   human-verification interstitial); the ISBN record itself was verified through the Open
   Library API (MIT Press, 1983, 352 pp.).
5. **Uncited entries / duplicate keys:** none (25/25 cited, 0 duplicates, 0 undefined).

## 5. Pre-existing repository notes (not changed by this audit)

- `paper/SHA256SUMS.txt` carries `../code/annotation_cli.py` =
  `9ac0676f…` while the committed `code/annotation_cli.py` at `HEAD` hashes to
  `d897838a7057f50bb530cc0b1f860b0206638c56f45d8be86f55671b8b3c904b`. This mismatch already
  existed at the base commit (`92d8e91` modified `code/annotation_cli.py` without updating
  `SHA256SUMS.txt`), so `python code/audit_submission.py` reports `checksum mismatch:
  ../code/annotation_cli.py` independently of this audit. It is left untouched to keep this
  change scoped to references; the two rebuilt-PDF checksum lines were updated
  (`main.pdf`, `supplementary.pdf`) and verify OK.
- Build logs/aux files (`main.log`, `main.aux`, `supplementary.log`) were regenerated during
  the verification build and then restored to their committed versions so the commit stays
  limited to references, the rebuilt PDFs, checksums, and this report.

## 6. How to reproduce

```bash
cd paper && PATH=/path/to/TinyTeX/bin/x86_64-linux:$PATH ./run.sh
# 3x pdflatex main.tex + 3x pdflatex supplementary.tex; reproducible (SOURCE_DATE_EPOCH fixed)
python code/check_references.py        # 25/25 (note: OpenReview branch falls back to arXiv title search)
sha256sum -c paper/SHA256SUMS.txt       # PDFs OK; pre-existing annotation_cli.py mismatch remains
```
