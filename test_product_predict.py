"""Automated validation, fractional-input, inference, and comparison unit tests for SC03."""

from pathlib import Path
import tempfile
import unittest

import pandas as pd

from src.compare_step6_predictions import compare_prediction_files, read_prediction
from src.product_predict import (
    FEATURES,
    INTEGER_FEATURES,
    ROOT,
    load_model,
    predict_one,
    validate_inputs,
)


class ValidationTests(unittest.TestCase):
    """Unit tests for student indicator schema, fractional-input rejection, and inference."""

    def setUp(self):
        """Prepare a baseline valid input dictionary before each test."""
        self.values = {
            "code_module": "DDD",
            "code_presentation": "2014J",
            "gender": "F",
            "region": "East Anglian Region",
            "highest_education": "Lower Than A Level",
            "imd_band": "30-40%",
            "age_band": "35-55",
            "num_of_prev_attempts": "0",
            "studied_credits": "60",
            "disability": "N",
            "assessment_average": "62.5",
            "assessment_count": "2",
            "assessment_max": "65.0",
            "assessment_min": "60.0",
            "assessment_weighted_average": "63.33",
            "total_clicks": "152",
            "average_clicks": "2.24",
            "maximum_clicks": "6",
            "active_days": "16",
            "unique_resources": "19",
        }

    def test_normal(self):
        """Verify that a valid normal student record passes validation."""
        clean = validate_inputs(self.values)
        self.assertEqual(clean["assessment_average"], 62.5)
        self.assertEqual(clean["code_module"], "DDD")
        self.assertIsInstance(clean["studied_credits"], int)
        self.assertEqual(clean["studied_credits"], 60)
        self.assertEqual(clean["active_days"], 16)

    def test_assessment_boundaries(self):
        """Verify boundary inputs at exactly 0% and 100% for academic scores."""
        for boundary_val in ("0", "100", 0.0, 100.0):
            self.values["assessment_average"] = boundary_val
            clean = validate_inputs(self.values)
            self.assertEqual(clean["assessment_average"], float(boundary_val))

    def test_invalid_assessment_scores(self):
        """Verify rejection of out-of-range, blank, non-numeric, and non-finite scores."""
        for invalid_val in ("-1", "101", "150", "", "   ", "abc", "nan", "inf"):
            self.values["assessment_average"] = invalid_val
            with self.assertRaises(ValueError):
                validate_inputs(self.values)

    def test_negative_measurements(self):
        """Verify rejection of negative values for counts, attempts, credits, and engagement."""
        for field in ("num_of_prev_attempts", "studied_credits", "total_clicks", "active_days"):
            with self.subTest(field=field):
                original = self.values[field]
                self.values[field] = "-5"
                with self.assertRaises(ValueError):
                    validate_inputs(self.values)
                self.values[field] = original

    def test_fractional_integer_fields_rejected(self):
        """Verify rejection of fractional values on count and credit integer fields."""
        for field in sorted(INTEGER_FEATURES):
            for bad_val in ("1.5", "2.25", "0.5"):
                with self.subTest(field=field, bad_val=bad_val):
                    original = self.values[field]
                    self.values[field] = bad_val
                    with self.assertRaises(ValueError):
                        validate_inputs(self.values)
                    self.values[field] = original

        # Continuous fields must still accept valid fractional decimals
        self.values["assessment_average"] = "76.5"
        self.values["average_clicks"] = "3.07"
        clean = validate_inputs(self.values)
        self.assertEqual(clean["assessment_average"], 76.5)
        self.assertEqual(clean["average_clicks"], 3.07)

    def test_missing_feature(self):
        """Verify that omitting a mandatory input feature raises ValueError."""
        self.values.pop("assessment_average")
        with self.assertRaises(ValueError):
            validate_inputs(self.values)

    def test_end_to_end_inference(self):
        """Verify that load_model and predict_one return complete decision-support payload."""
        model = load_model()
        result = predict_one(model, self.values)
        self.assertIn("predicted_class", result)
        self.assertIn("risk_probability", result)
        self.assertIn("label", result)
        self.assertIn("recommendation", result)
        self.assertIn("notice", result)
        self.assertIn(result["predicted_class"], (0, 1))
        self.assertTrue(0.0 <= result["risk_probability"] <= 1.0)
        for feat in FEATURES:
            self.assertIn(feat, result)

    def test_disengaged_high_risk_prediction(self):
        """Verify that a severely disengaged student profile triggers high-risk recommendation."""
        model = load_model()
        disengaged = self.values.copy()
        disengaged["assessment_average"] = "15.0"
        disengaged["assessment_max"] = "20.0"
        disengaged["assessment_min"] = "10.0"
        disengaged["assessment_weighted_average"] = "15.0"
        disengaged["total_clicks"] = "5"
        disengaged["active_days"] = "2"
        disengaged["unique_resources"] = "3"
        result = predict_one(model, disengaged)
        self.assertEqual(result["predicted_class"], 1)
        self.assertGreater(result["risk_probability"], 0.70)
        self.assertIn("Higher Risk", result["label"])

    def test_unknown_categorical_resilience(self):
        """Verify that unseen categorical values do not crash model inference."""
        model = load_model()
        unseen = self.values.copy()
        unseen["region"] = "Nonexistent Custom Region"
        unseen["highest_education"] = "Unknown Degree"
        result = predict_one(model, unseen)
        self.assertIn(result["predicted_class"], (0, 1))
        self.assertTrue(0.0 <= result["risk_probability"] <= 1.0)

    def test_comparison_checker_rejects_empty_and_malformed(self):
        """Verify that compare_step6_predictions rejects empty, malformed, and mismatched CSVs."""
        ref_path = ROOT / "data" / "reports" / "step5_ui_reference_prediction.csv"
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)

            empty_csv = tmp_dir / "empty.csv"
            empty_csv.write_text("", encoding="utf-8")
            with self.assertRaises(ValueError):
                read_prediction(empty_csv)

            malformed_csv = tmp_dir / "malformed.csv"
            malformed_csv.write_text("predicted_class,label\n0,Lower Risk\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                read_prediction(malformed_csv)

            # Mismatched prediction values must be flagged
            ref_df = pd.read_csv(ref_path)
            altered = ref_df.copy()
            altered.loc[0, "predicted_class"] = 1
            altered_csv = tmp_dir / "altered.csv"
            altered.to_csv(altered_csv, index=False)
            diffs, _ = compare_prediction_files(ref_path, altered_csv)
            self.assertIn("predicted_class", diffs)


if __name__ == "__main__":
    unittest.main()
