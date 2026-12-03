"""The manuscript-number check must fail when a quoted number is altered."""
import importlib.util
from pathlib import Path

CODE = Path(__file__).parents[1]
spec = importlib.util.spec_from_file_location("check_numbers", CODE / "check_numbers.py")
cn = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cn)


def test_current_manuscript_matches_results():
    assert cn.main() == 0


def test_altered_number_is_detected(monkeypatch):
    assert "-14.8" in cn.TEXT
    monkeypatch.setattr(cn, "TEXT", cn.TEXT.replace("-14.8", "-14.9"))
    assert cn.main() == 1


def test_rounding_helper():
    assert cn.num(0.04) == "0.0" and cn.num(-2.857) == "-2.9" and cn.num(19.46) == "+19.5"


def test_altered_cover_letter_number_is_detected(monkeypatch):
    assert "22-41 points" in cn.DOCS["cover letter"]
    monkeypatch.setitem(cn.DOCS, "cover letter", cn.DOCS["cover letter"].replace("22-41 points", "22-47 points"))
    assert cn.main() == 1


def test_presubmission_summary_fits_the_enquiry_limit():
    text = (cn.P / "PRESUBMISSION_ENQUIRY.md").read_text()
    summary = text.split("## 2. Summary for the enquiry form")[1].split("---")[0]
    summary = summary.split("\n", 1)[1]  # drop the rest of the heading line
    assert 100 < len(summary.split()) <= 200, len(summary.split())


def test_enquiry_names_the_current_manuscript_commit():
    """The enquiry cites the commit of the manuscript; it must be updated if the paper changes."""
    import re
    import subprocess
    letter = (cn.P / "PRESUBMISSION_ENQUIRY.md").read_text()
    cited = re.search(r"manuscript version: commit `([0-9a-f]{40})`", letter).group(1)
    last = subprocess.run(["git", "log", "-1", "--format=%H", "--", "paper/main.pdf", "paper/supplementary.pdf",
                           "paper/main.tex", "paper/supplementary.tex", "paper/section", "paper/figures"],
                          capture_output=True, text=True, cwd=cn.ROOT).stdout.strip()
    assert cited == last, f"enquiry cites {cited[:7]} but the manuscript last changed in {last[:7]}"
