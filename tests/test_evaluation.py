import csv
import json
import tempfile
import unittest
from pathlib import Path

from src.evaluation import evaluate, load_dataset, make_llm_prompt, metrics, read_predictions


class EvaluationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.dataset = self.root / "sample.csv"
        self.rows = [
            {"id": "a", "text": "Hava nasıl?", "intent": "WEATHER"},
            {"id": "b", "text": "Alarm kur", "intent": "ALARM"},
            {"id": "c", "text": "Bana hikâye anlat", "intent": "OTHER"},
        ]
        self.write_rows(self.rows)

    def write_rows(self, rows):
        with self.dataset.open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, ["id", "text", "intent"])
            writer.writeheader()
            writer.writerows(rows)

    def test_valid_dataset(self):
        self.assertEqual(load_dataset(self.dataset), self.rows)

    def test_duplicate_normalized_text_rejected(self):
        self.write_rows(self.rows + [{"id": "d", "text": "HAVA NASIL? ", "intent": "WEATHER"}])
        with self.assertRaises(ValueError):
            load_dataset(self.dataset)

    def test_empty_label_rejected(self):
        self.rows[0]["intent"] = ""
        self.write_rows(self.rows)
        with self.assertRaises(ValueError):
            load_dataset(self.dataset)

    def test_perfect_metrics(self):
        report = metrics(self.rows, {"a": "WEATHER", "b": "ALARM", "c": "OTHER"})
        self.assertEqual(report["accuracy"], 1.0)
        self.assertEqual(report["macro_f1"], 1.0)

    def test_wrong_prediction_metrics(self):
        report = metrics(self.rows, {"a": "OTHER", "b": "ALARM", "c": "OTHER"})
        self.assertAlmostEqual(report["accuracy"], 2 / 3)
        self.assertAlmostEqual(report["macro_f1"], (0 + 1 + 2 / 3) / 3)
        self.assertEqual(report["confusion_matrix"]["WEATHER"]["OTHER"], 1)

    def test_missing_id_rejected(self):
        with self.assertRaises(ValueError):
            metrics(self.rows, {"a": "WEATHER"})

    def test_extra_id_rejected(self):
        with self.assertRaises(ValueError):
            metrics(self.rows, {"a": "WEATHER", "b": "ALARM", "c": "OTHER", "d": "OTHER"})

    def test_prompt_has_no_row_labels(self):
        prompt = make_llm_prompt(self.dataset)
        payload = json.loads(prompt.split("\n\n", 1)[1])
        self.assertTrue(all(set(row) == {"id", "text"} for row in payload))

    def test_import_duplicate_rejected(self):
        p = self.root / "pred.json"
        p.write_text(json.dumps([{"id": "a", "intent": "OTHER"}] * 2), encoding="utf-8")
        with self.assertRaises(ValueError):
            read_predictions(p)

    def test_import_unknown_label_rejected(self):
        p = self.root / "pred.json"
        p.write_text('[{"id": "a", "intent": "UNKNOWN"}]', encoding="utf-8")
        with self.assertRaises(ValueError):
            read_predictions(p)

    def test_real_import_path_with_synthetic_fixture(self):
        # A software unit-test fixture only, NOT an LLM run.
        p = self.root / "fixture.json"
        p.write_text(json.dumps([{"id": r["id"], "intent": r["intent"]} for r in self.rows]), encoding="utf-8")
        report = evaluate(self.dataset, self.root / "out", p, "UNIT_TEST_FIXTURE_ONLY")
        self.assertEqual(report["correct"], 3)
        self.assertTrue((self.root / "out" / "errors.csv").exists())

    def test_evaluate_baseline_outputs(self):
        out = self.root / "out"
        report = evaluate(self.dataset, out)
        self.assertEqual(report["correct"], 3)
        self.assertTrue((out / "predictions.csv").exists())
        self.assertTrue((out / "metrics.json").exists())


if __name__ == "__main__":
    unittest.main()
