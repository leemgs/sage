"""Source Data files are exact reshapes of the archived results."""
import csv
import importlib.util
from pathlib import Path

CODE = Path(__file__).parents[1]
spec = importlib.util.spec_from_file_location("make_source_data", CODE / "make_source_data.py")
msd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(msd)


def test_source_data_matches_results(tmp_path, monkeypatch):
    monkeypatch.setattr(msd, "OUT", tmp_path)
    msd.main()
    for src, dst in (("summary.csv", "Fig2_oracle_accuracy.csv"), ("by_category.csv", "Fig3_accuracy_by_category.csv"),
                     ("ablations.csv", "Fig4_ablations.csv")):
        assert (msd.R / src).read_text() == (tmp_path / dst).read_text()
    rows = list(csv.reader((tmp_path / "ExtendedData2_6_10_prompting_studies.csv").open()))
    assert {len(r) for r in rows} == {12} and len(rows) > 50
    kappa = {r[0]: float(r[2]) for r in csv.reader((tmp_path / "SupplementaryTable3_human_agreement.csv").open())
             if r[0] != "slot"}
    assert round(kappa["world"], 2) == 0.92 and round(kappa["temporal_state"], 2) == -0.07
