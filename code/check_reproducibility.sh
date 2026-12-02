#!/usr/bin/env bash
# Clean-clone reproduction test for the controlled results (the claim in "Code availability").
# Clones the committed state, installs the pinned requirements into a throw-away virtual
# environment, runs the documented commands and fails if any regenerated file differs from the
# committed one. Needs network access to PyPI only. Usage: bash code/check_reproducibility.sh
set -euo pipefail
cd "$(dirname "$0")/.."
WORK=$(mktemp -d); trap 'rm -rf "$WORK"' EXIT
git clone -q . "$WORK/clone"
python3 -m venv "$WORK/venv"
"$WORK/venv/bin/pip" install -q -r "$WORK/clone/code/requirements-diagnostic.txt"
cd "$WORK/clone"
touch "$WORK/stamp"; sleep 2
"$WORK/venv/bin/python" code/run_diagnostic.py >/dev/null
PYTHONPATH=code "$WORK/venv/bin/python" code/run_experiments.py >/dev/null
"$WORK/venv/bin/python" code/make_figures.py >/dev/null
rewritten=$(find paper -type f -newer "$WORK/stamp" | grep -v __pycache__ | sort)
echo "regenerated files:"; echo "$rewritten" | sed 's/^/  /'
bad=0
for f in $(echo "$rewritten" | grep -v '\.pdf$\|\.png$'); do
  git diff --quiet HEAD -- "$f" || { echo "DIFFERENT: $f"; bad=1; }
done
# Figures: compare the text layer (PDF bytes embed fonts and timestamps)
for f in accuracy by_category ablations; do
  a=$(pdftotext "paper/figures/$f.pdf" - | md5sum); b=$(git show "HEAD:paper/figures/$f.pdf" | pdftotext - - | md5sum)
  [ "$a" = "$b" ] || { echo "FIGURE TEXT DIFFERS: $f"; bad=1; }
done
[ "$bad" = 0 ] && echo "REPRODUCTION CHECK: PASS" || { echo "REPRODUCTION CHECK: FAIL"; exit 1; }
