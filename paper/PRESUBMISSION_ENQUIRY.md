# Presubmission enquiry — Nature Machine Intelligence (final text, "Version B")

**How to use.** Paste section 1 as the enquiry or cover letter and section 2 into the summary
field; section 3 lists the facts an editor usually asks for; section 4 is for you, not for the
editor. The journal's own enquiry form could not be read (its page needs a login), so check the
requested fields and length there first.

**One sentence to confirm before sending:** "no preprint has been posted" (section 1, last
paragraph). The public GitHub repository is not a preprint. If you have posted one, say where.

---

## 1. Letter

Dear Editor,

I would like to ask whether *Nature Machine Intelligence* would be interested in the manuscript
**"Situation engineering: separating evidence applicability from availability in AI systems"**,
and under which article type.

**The question.** AI systems can retrieve a well-supported fact and still apply it to the wrong
time, scope, observer or possible world. The manuscript calls this failure *situation blindness*
and argues that two properties that current evaluations conflate should be measured separately:
whether evidence is *available* and whether it is *applicable* to the query.

**Contribution.** A formal failure class and a query-relative state interface; SituationCatch-Bench,
a released 4,200-item diagnostic over seven applicability axes; an executable reference system
whose seven matched ablations each fail only their own category; and audited studies of nine
language models from seven developers (six of them in pre-registered replications), 597 natural
SituatedQA questions and three volunteer annotators.

**Findings, including the null.** Prompting a model for an explicit situation state never
detectably beats a matched structured prompt, nor chain-of-thought or self-reflection prompts.
What decides accuracy is the applicability variable itself: identical evidence without timestamps
fails on time-dependent items in every model, and on natural questions adding the date or the
location raises accuracy by 22–41 percentage points, while temporal control items whose answer
does not depend on the date show no detectable effect. Language-model sensors recover most of the
cues that a rule-based sensor misses (65.7% to 79–87%), but not information that the text does
not contain.

**Limits, stated plainly.** The controlled benchmark is co-designed with its solver, so it is a
conformance suite and not an estimate of natural-language performance. Natural-text evidence
covers two of the seven categories and two models; the only proprietary family is Gemini; and
three volunteers agree well on seven annotation slots (Gwet's AC1 0.73–0.98) but not on temporal
relevance, an ambiguity of our codebook that we report rather than recode.

**Question to the editors.** Would NMI consider this work as an Analysis of a missing evaluation
axis, or as an Article? Or would you advise strengthening the evidence first, for example with
proprietary model families and a revised annotation round, before a full submission? I would
rather calibrate the framing to your expectations than over-claim.

**Practical details.** The work has not been published and is not under consideration elsewhere;
no preprint has been posted. It received no funding, and I declare no competing interests. Code,
data, pre-registrations and item-level outputs are public at https://github.com/leemgs/sage
(manuscript version: commit `c55b0d25f6e4d7a3893b891a2e35c48c61306d59`); SituatedQA question
texts are not redistributed because the source states no licence. The use of generative AI tools
is documented in the Methods.

Thank you for your time.

Sincerely,
Geunsik Lim
College of Information and Communication Engineering, Sungkyunkwan University, Suwon, South Korea
leemgs@g.skku.edu · ORCID 0000-0003-1845-7132

---

## 2. Summary for the enquiry form (≤ 200 words)

AI systems can retrieve a well-supported fact yet apply it to the wrong time, place, observer or
possible world. We call this failure situation blindness and propose situation engineering:
constructing the query-relative state that decides whether evidence applies. We release
SituationCatch-Bench (4,200 items, seven applicability categories) and a reference system that
satisfies every invariant under oracle states (100%), falls to 66.5% with text-inferred states
and 45.1% under corruption, and whose seven ablations each fail only their own category. Across
nine language models from seven developers, including pre-registered replications, prompting for
an explicit situation state never detectably beats structured, chain-of-thought or
self-reflection prompting. Instead, the applicability variable itself decides: identical evidence
without timestamps fails on time-dependent items, and on 597 natural SituatedQA questions, adding
the date or location raises accuracy by 22–41 points. Language-model sensors recover most cues a
rule-based sensor misses, but not information absent from the text. The contribution is an
executable evaluation axis and a bounded, partly null empirical record, not a superior method;
natural text for five further categories and proprietary families beyond Gemini remain open.

---

## 3. Facts for the editor

| Item | Value |
|---|---|
| Title | Situation engineering: separating evidence applicability from availability in AI systems |
| Author | Geunsik Lim (single author, corresponding), Sungkyunkwan University |
| Article type asked about | Analysis, or Article (the question to the editors) |
| Manuscript | abstract 149 words; main text 3,491 words; Methods 2,978 words; 4 figures + 2 tables; 10 Extended Data tables; 25 references; Supplementary Information 10 pages |
| Evidence | synthetic benchmark (4,200 items); 9 models, 7 developers; 597 natural questions; 3 annotators, 70 items |
| Pre-registration | E6–E10 (`paper/PREREGISTRATION_*.md`); Git history timestamps each before the first call |
| Funding / competing interests | none / none |
| Human participants | three adult volunteer annotators of synthetic items; no personal data; ethics review reported as not required |
| Generative AI | used for drafting and software development; documented in Methods; the author is responsible for all content |
| Code and data | https://github.com/leemgs/sage (MIT); source data in `paper/source_data/`; reproduction of the controlled results checked in a clean clone |

---

## 4. For you: questions an editor is likely to ask, with honest answers

1. **Why does a null prompting result belong in this journal?** It rules out the obvious fix
   (add a "situation" field to the prompt) across nine models and two stronger baselines, and
   it shows where accuracy is actually decided: in the applicability variables the evidence
   carries. The benchmark, the pre-registered replications and the natural-text checks make the
   null interpretable rather than an absence of effort.
2. **Isn't a benchmark co-designed with its solver circular?** Yes, and the manuscript says so.
   It is positioned as a conformance suite. The SituatedQA studies test the same variable
   outside the generator, but only for time and place.
3. **Why only one proprietary family?** The planned Anthropic and OpenAI runs stopped when API
   credit ran out (documented as a pre-registration amendment). They are the most direct
   extension, and a plan with costs is in `paper/PLAN_P0_1B_PROPRIETARY.md`.
4. **People do not agree on every slot.** Fleiss' kappa is low because one label dominates six
   slots (82–94% of labels); Gwet's AC1 is 0.73–0.98. Temporal relevance is different: AC1 is
   −0.06 and pairwise agreement 47%, which we attribute to an ambiguous codebook item. A revised
   codebook and a second round are the natural fix, and would need new annotators.
5. **Is the community-facing claim bigger than the evidence?** The title and abstract promise a
   separation of two properties and an executable diagnostic, and say that prompting does not
   help; they do not claim a better method.
