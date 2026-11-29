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
