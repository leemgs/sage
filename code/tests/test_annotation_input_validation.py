"""Synthetic-only regression tests for malformed annotation packet inputs."""
import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import annotation_cli as cli


class InputValidationTest(unittest.TestCase):
    def test_invalid_init_preserves_output(self):
        invalid_inputs = [
            [],
            [{"id": "x", "question": "q"}, {"id": "x", "question": "q2"}],
            [{"id": "", "question": "q"}],
            [{"id": "x"}],
        ]
        for items in invalid_inputs:
            with self.subTest(items=items), TemporaryDirectory() as td:
                root = Path(td)
                source = root / "input.jsonl"
                source.write_text("".join(json.dumps(item) + "\n" for item in items))
                output = root / "packets"
                output.mkdir()
                existing = output / "annotator_1.csv"
                existing.write_text("sentinel")
                with self.assertRaises(SystemExit):
                    cli.init(SimpleNamespace(input=source, out=output, annotators=3, seed=1))
                self.assertEqual(existing.read_text(), "sentinel")
                self.assertEqual(list(output.iterdir()), [existing])

    def test_valid_init(self):
        with TemporaryDirectory() as td:
            root = Path(td)
            source = root / "input.jsonl"
            source.write_text(json.dumps({"id": "x", "question": "q"}) + "\n")
            output = root / "packets"
            cli.init(SimpleNamespace(input=source, out=output, annotators=3, seed=1))
            self.assertEqual(len(list(output.glob("annotator_*.csv"))), 3)
            for path in output.glob("annotator_*.csv"):
                with path.open(newline="") as stream:
                    row = next(csv.DictReader(stream))
                self.assertEqual(row["item_id"], "x")
                self.assertEqual(row["action"], "")

    def test_malformed_csv_fails_closed(self):
        for kind in ("short", "extra", "blank-id", "missing-header"):
            with self.subTest(kind=kind), TemporaryDirectory() as td:
                fields = ["item_id", "question", *cli.RATING_SLOTS]
                row = ["x", "q", *[cli.ALLOWED[s][0] if s in cli.ALLOWED else "a"
                                   for s in cli.RATING_SLOTS]]
                for i in range(3):
                    with (Path(td) / f"annotator_{i}.csv").open("w", newline="") as stream:
                        writer = csv.writer(stream)
                        writer.writerow(fields[:-1] if kind == "missing-header" else fields)
                        writer.writerow(row[:-1] if kind in ("short", "missing-header") else
                                        row + ["extra"] if kind == "extra" else [""] + row[1:])
                with self.assertRaises(SystemExit):
                    cli.load_completed_annotations(td)


if __name__ == "__main__":
    unittest.main()
