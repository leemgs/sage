#!/usr/bin/env bash
# Assemble the files for the Nature Machine Intelligence submission system into
# dist/nmi_submission/ (git-ignored): PDFs, a self-contained LaTeX source archive
# (checked to compile on its own), the cover letter, the reporting-summary draft
# and a SHA-256 manifest. Run from the repository root: bash code/make_submission_bundle.sh
set -euo pipefail
cd "$(dirname "$0")/.."
OUT=dist/nmi_submission
# The bundle must describe a committed state: refuse a dirty tree (PDFs and logs
# rebuilt by run.sh are tolerated because the build is byte-reproducible).
if [ -n "$(git status --porcelain -- . ':!paper/main.log' ':!paper/supplementary.log' ':!paper/*.aux')" ]; then
  echo "working tree has uncommitted changes; commit first" >&2; exit 1
fi
rm -rf "$OUT"; mkdir -p "$OUT"
(cd paper && ./run.sh >/dev/null)
python3 code/audit_submission.py >/dev/null

cp paper/main.pdf "$OUT/Lim_situation_engineering_main.pdf"
cp paper/supplementary.pdf "$OUT/Lim_situation_engineering_SI.pdf"
cp paper/COVER_LETTER.md "$OUT/cover_letter.md"
cp paper/PRESUBMISSION_ENQUIRY.md "$OUT/presubmission_enquiry.md"
cp paper/REPORTING_SUMMARY_DRAFT.md "$OUT/reporting_summary_draft.md"
cp paper/SUBMISSION_CHECKLIST.md "$OUT/submission_checklist.md"
mkdir -p "$OUT/figures"; cp paper/figures/accuracy.pdf paper/figures/by_category.pdf paper/figures/ablations.pdf "$OUT/figures/"
python3 code/make_source_data.py >/dev/null
mkdir -p "$OUT/source_data"; cp paper/source_data/* "$OUT/source_data/"
{ echo "repository: https://github.com/leemgs/sage"
  echo "branch: $(git rev-parse --abbrev-ref HEAD)"
  echo "commit: $(git rev-parse HEAD)"
  echo "manuscript last changed in commit: $(git log -1 --format=%H -- paper/main.pdf paper/supplementary.pdf paper/main.tex paper/supplementary.tex paper/section paper/figures)"
  echo "(later commits add documents or code only; use the manuscript commit in the submission form and the enquiry)"
  echo "commit date: $(git log -1 --format=%cI)"
  echo "tag at this commit: $(git tag --points-at HEAD | tr '\n' ' ')"; } > "$OUT/VERSION.txt"

# LaTeX source: only what main.tex and supplementary.tex read.
SRC=$(mktemp -d); trap 'rm -rf "$SRC"' EXIT
mkdir -p "$SRC/src"
(cd paper && cp --parents main.tex supplementary.tex sn-jnl.cls run.sh \
   section/*.tex section/tables/*.tex supplementary/*.tex \
   figures/ablations.pdf figures/accuracy.pdf figures/by_category.pdf "$SRC/src/")
(cd "$SRC/src" && ./run.sh >/dev/null 2>&1) || { echo "source archive does not compile on its own"; exit 1; }
(cd "$SRC/src" && rm -f ./*.aux ./*.log ./*.out ./*.pdf ./*.toc && zip -qr "$OLDPWD/$OUT/Lim_situation_engineering_source.zip" .)

(cd "$OUT" && find . -type f ! -name MANIFEST.sha256 -print0 | sort -z | xargs -0 sha256sum > MANIFEST.sha256)
echo "Wrote $OUT:"; ls -l "$OUT"
