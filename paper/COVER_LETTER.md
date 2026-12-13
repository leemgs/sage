# Cover letter

Two versions are provided. **A** is for submitting the current manuscript as an
Article; every claim in it matches the manuscript as it stands. **B** is a
presubmission enquiry if you prefer to ask the editor about fit first. Before
sending, replace the two bracketed fields in A (suggested reviewers and any
excluded reviewers) and state any preprint. Do not include any AI-model
identifier.

---

## Version A — Article submission (current manuscript)

Dear Editor,

I submit the manuscript **"Situation engineering: separating evidence
applicability from availability in AI systems"** for consideration as an Article
in *Nature Machine Intelligence*.

AI systems increasingly answer from retrieved documents, tools and memory, yet a
distinct failure persists: a system retrieves a well-supported fact and applies
it to the wrong time, scope, epistemic state or possible world. I name this
failure **situation blindness** and separate two properties that current
evaluation conflates: whether evidence is *available* and whether it is
*applicable* to the query.

The manuscript contributes (i) a testable failure class and a query-relative
state interface distinct from prompt, context, retrieval, memory and harness
engineering; (ii) **SituationCatch-Bench**, a released 4,200-item diagnostic over
seven applicability axes in which no constant answer or recency rule exceeds
chance, with a deterministic reference system whose seven matched ablations
each produce a failure confined to their category; and (iii) a stress test
showing that accuracy falls from 100.0% with oracle states to 66.5% when states
must be sensed from text by a rule-based sensor and 45.1% under targeted
corruption, consistent with a sensing bottleneck.

I report the neural evidence as it stands. Across nine models from seven
developers (three Gemini models and two pre-registered replications with Meta,
DeepSeek, Qwen, NVIDIA, rednote and Recursive models, n = 210 each), prompting
for an explicit situation state never detectably beats a matched structured
prompt under the pre-registered decision rule, whereas giving the same claims
without timestamps collapses accuracy on time-dependent items for every
developer. On independently written SituatedQA questions, adding the date
(300 temporal questions) or the location (297 geographic questions) raises
accuracy by 22–41 points, while the situation prompt again adds no detectable
benefit. A further pre-registered
study shows that language-model sensors recover most situation cues that a
rule-based sensor misses, but not information absent from the text. I present
the null result plainly because it supports the paper's point: a prompt-level
"situation" field is not situation awareness. Proprietary families beyond
Gemini and natural text beyond temporal and geographic questions are stated as
limitations and not claimed. Three volunteer annotators labelled a 70-item
subset: Fleiss' κ is 0.20–0.92 for seven slots, lowered by one dominant label
(Gwet's AC1 0.73–0.98), and −0.07 for temporal relevance, where the
disagreement is genuine and which I report as an ambiguity of the codebook.

Code, data, generator and item-level outputs are openly available at
https://github.com/leemgs/sage under the MIT licence; an archival DOI will be
minted on acceptance. Use of generative AI tools is documented in Methods. The
work has not been published elsewhere and is not under consideration by another
journal. [If a preprint has been posted, state where.] The work received no
funding and was carried out as an unpaid contribution to the research
community; the author declares no competing interests. I suggest as potential reviewers: [names; areas: temporal
QA, belief-state tracking, RAG evaluation]. I request that [any conflicted
parties, or "no one"] be excluded.

Thank you for your consideration.

Sincerely,
Geunsik Lim, Sungkyunkwan University — leemgs@g.skku.edu

---

## Version B — presubmission enquiry

The final text of the presubmission enquiry (letter, summary of at most 200 words, facts for the
editor and anticipated questions) is in `PRESUBMISSION_ENQUIRY.md`. It replaces the earlier
Version B so that only one copy has to be kept consistent with the manuscript.
