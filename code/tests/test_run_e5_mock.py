"""The credit-free mock harness check must not touch the committed E5 study files."""
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SAMPLE = "paper/data/situationcatch_llm_sample.jsonl"


def test_mock_smoke_writes_only_to_scratch_dir(tmp_path):
    shutil.copytree(REPO / "code", tmp_path / "code",
                    ignore=shutil.ignore_patterns("__pycache__", "tests"))
    (tmp_path / "paper" / "data").mkdir(parents=True)
    shutil.copy(REPO / SAMPLE, tmp_path / SAMPLE)

    proc = subprocess.run([sys.executable, "code/run_e5.py", "--provider", "mock", "--smoke", "2"],
                          cwd=tmp_path, capture_output=True, text=True, timeout=300)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert not (tmp_path / "paper" / "results").exists()
    assert not (tmp_path / "paper" / "section").exists()
    scratch = tmp_path / "dist" / "e5_mock"
    raw = list((scratch / "raw").glob("e5_*.jsonl"))
    assert len(raw) == 1 and raw[0].read_text().strip()
    for name in ("multimodel_summary.csv", "e5_integrity_audit.json",
                 "e5_audited_summary.csv", "e5_multimodel_table.tex"):
        assert (scratch / name).exists(), name
