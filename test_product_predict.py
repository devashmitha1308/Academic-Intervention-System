"""Automated validation unit tests for SC03 Product V1."""

import unittest
from src.product_predict import FEATURES, validate_inputs, load_model, predict_one


class ValidationTests(unittest.TestCase):
    """Unit tests for student indicator schema and range validation."""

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
            "assessment_count": "2.0",
            "assessment_max": "65.0",
            "assessment_min": "60.0",
            "assessment_weighted_average": "63.33",
            "total_clicks": "152.0",
            "average_clicks": "2.24",
            "maximum_clicks": "6.0",
            "active_days": "16.0",
            "unique_resources": "19.0",
        }

    def test_normal(self):
        """Verify that a valid normal student record passes validation."""
        clean = validate_inputs(self.values)
        self.assertEqual(clean["assessment_average"], 62.5)
        self.assertEqual(clean["code_module"], "DDD")
        self.assertEqual(clean["studied_credits"], 60.0)
        self.assertEqual(clean["active_days"], 16.0)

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
        disengaged["total_clicks"] = "5.0"
        disengaged["active_days"] = "2.0"
        disengaged["unique_resources"] = "3.0"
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


if __name__ == "__main__":
    unittest.main()
