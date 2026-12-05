"""Widen independent verification across diverse test/validation records and boundary scenarios.

Compares:
1. Direct scikit-learn pipeline inference (loaded directly from models/ann_model.pkl),
2. Application inference via product_predict.predict_one with UI-style string formatting & CSV export round-trip,
3. Saved Step 3 out-of-sample predictions on matching split rows (where applicable).

Saves full evidence table to data/reports/step8_independent_comparison.csv.
"""

from io import StringIO
import math
from pathlib import Path
import pickle

import pandas as pd

try:
    from src.product_predict import (
        CATEGORICAL_FEATURES,
        FEATURES,
        INTEGER_FEATURES,
        MODEL_PATH,
        ROOT,
        load_model,
        predict_one,
    )
except ImportError:
    from product_predict import (
        CATEGORICAL_FEATURES,
        FEATURES,
        INTEGER_FEATURES,
        MODEL_PATH,
        ROOT,
        load_model,
        predict_one,
    )

PROCESSED_DIR = ROOT / "data" / "processed"
REPORT_DIR = ROOT / "data" / "reports"


def format_as_ui_inputs(row_dict):
    """Format raw dataframe record identically to app.py st.text_input strings."""
    formatted = {}
    for name in FEATURES:
        val = row_dict[name]
        if name in INTEGER_FEATURES:
            formatted[name] = str(int(float(val)))
        else:
            formatted[name] = str(val)
    return formatted


def select_diverse_cases():
    """Select 14 independent evaluation scenarios covering all 7 modules, risk classes, and boundaries."""
    val_df = pd.read_csv(PROCESSED_DIR / "validation.csv")
    test_df = pd.read_csv(PROCESSED_DIR / "test.csv")
    step3_val = pd.read_csv(REPORT_DIR / "step3_ann_validation_predictions.csv")
    step3_test = pd.read_csv(REPORT_DIR / "step3_ann_test_predictions.csv")

    cases = []

    # 1. Validation row 0 reference case (STU-6516)
    cases.append(("val_row0_reference", "validation", 0, val_df.iloc[0], step3_val.iloc[0]))

    # 2. First clearly high-risk validation case
    hi_val_idx = int(step3_val[step3_val["predicted_risk"] == 1].index[0])
    cases.append(("val_high_risk", "validation", hi_val_idx, val_df.iloc[hi_val_idx], step3_val.iloc[hi_val_idx]))

    # 3-9. Held-out unseen test rows spanning every module AAA through GGG
    for module in sorted(test_df["code_module"].unique()):
        mod_indices = test_df[test_df["code_module"] == module].index
        chosen_idx = int(mod_indices[0])
        cases.append((
            f"test_module_{module}",
            "test",
            chosen_idx,
            test_df.iloc[chosen_idx],
            step3_test.iloc[chosen_idx],
        ))

    # 10. Held-out test record with zero early engagement (total_clicks == 0)
    zero_vle_idx = int(test_df[test_df["total_clicks"] == 0].index[0])
    cases.append(("test_zero_engagement", "test", zero_vle_idx, test_df.iloc[zero_vle_idx], step3_test.iloc[zero_vle_idx]))

    # 11. Held-out test record with zero submitted assessments (assessment_count == 0)
    zero_ass_idx = int(test_df[test_df["assessment_count"] == 0].index[0])
    cases.append(("test_zero_assessments", "test", zero_ass_idx, test_df.iloc[zero_ass_idx], step3_test.iloc[zero_ass_idx]))

    # 12. High-performing held-out test student (assessment_average >= 90)
    top_idx = int(test_df[test_df["assessment_average"] >= 90].index[0])
    cases.append(("test_high_performer", "test", top_idx, test_df.iloc[top_idx], step3_test.iloc[top_idx]))

    # 13. Boundary stress test: all 4 assessment score fields set to 0.0%
    b0 = val_df.iloc[0].copy()
    for col in ("assessment_average", "assessment_max", "assessment_min", "assessment_weighted_average"):
        b0[col] = 0.0
    cases.append(("boundary_all_scores_0", "synthetic_boundary", -1, b0, None))

    # 14. Boundary stress test: assessment_average set to 100.0%
    b100 = val_df.iloc[0].copy()
    b100["assessment_average"] = 100.0
    cases.append(("boundary_avg_score_100", "synthetic_boundary", -1, b100, None))

    return cases


def main():
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    with MODEL_PATH.open("rb") as source:
        direct_pipeline = pickle.load(source)
    app_model = load_model()

    cases = select_diverse_cases()
    audit_rows = []
    mismatches = []

    for case_id, source_split, row_idx, row_series, saved_pred in cases:
        raw_inputs = {name: row_series[name] for name in FEATURES}

        # Path 1: Independent direct sklearn pipeline prediction
        frame = pd.DataFrame([[raw_inputs[name] for name in FEATURES]], columns=FEATURES)
        direct_class = int(direct_pipeline.predict(frame)[0])
        direct_prob = round(float(direct_pipeline.predict_proba(frame)[0][1]), 4)

        # Path 2: Application string-formatted validation + predict_one + CSV download round-trip
        ui_strings = format_as_ui_inputs(raw_inputs)
        app_result = predict_one(app_model, ui_strings)
        csv_text = pd.DataFrame([app_result]).to_csv(index=False)
        parsed_back = pd.read_csv(StringIO(csv_text)).iloc[0]

        csv_class = int(parsed_back["predicted_class"])
        csv_prob = round(float(parsed_back["risk_probability"]), 4)

        class_match = direct_class == csv_class
        prob_match = math.isclose(direct_prob, csv_prob, rel_tol=1e-4, abs_tol=1e-4)

        saved_match = True
        saved_class_val = ""
        if saved_pred is not None:
            saved_class_val = int(saved_pred["predicted_risk"])
            saved_prob_val = round(float(saved_pred["risk_probability"]), 4)
            saved_match = (direct_class == saved_class_val) and math.isclose(
                direct_prob, saved_prob_val, rel_tol=1e-4, abs_tol=1e-4
            )

        inputs_match = True
        for feat in FEATURES:
            if feat in CATEGORICAL_FEATURES:
                if str(raw_inputs[feat]).strip() != str(parsed_back[feat]).strip():
                    inputs_match = False
            else:
                if not math.isclose(float(raw_inputs[feat]), float(parsed_back[feat]), rel_tol=1e-9, abs_tol=1e-9):
                    inputs_match = False

        status = "PASS" if (class_match and prob_match and saved_match and inputs_match) else "FAIL"
        if status != "PASS":
            mismatches.append(case_id)

        audit_rows.append({
            "case_id": case_id,
            "source_split": source_split,
            "row_index": row_idx,
            "id_student": int(row_series["id_student"]),
            "code_module": raw_inputs["code_module"],
            "assessment_average": round(float(raw_inputs["assessment_average"]), 2),
            "total_clicks": int(float(raw_inputs["total_clicks"])),
            "direct_pipeline_class": direct_class,
            "app_csv_class": csv_class,
            "saved_step3_class": saved_class_val,
            "direct_pipeline_prob": direct_prob,
            "app_csv_prob": csv_prob,
            "status": status,
        })

    out_path = REPORT_DIR / "step8_independent_comparison.csv"
    audit_df = pd.DataFrame(audit_rows)
    audit_df.to_csv(out_path, index=False)

    print(f"Independent Multi-Case Comparison ({len(audit_df)} scenarios):")
    print(audit_df[["case_id", "code_module", "assessment_average", "direct_pipeline_class", "app_csv_class", "direct_pipeline_prob", "app_csv_prob", "status"]].to_string(index=False))
    print(f"\nSaved to: {out_path}")

    if mismatches:
        raise AssertionError(f"Mismatches detected in: {mismatches}")
    print(f"PASS: All {len(audit_df)} independent scenarios matched 100% across direct pipeline, app CSV export, and saved predictions.")


if __name__ == "__main__":
    main()
