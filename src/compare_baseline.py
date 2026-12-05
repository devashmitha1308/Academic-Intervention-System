"""Step 4: Widened Independent Baseline and Subgroup Comparison.

Evaluates the fixed threshold rule, majority-class dummy baseline, Logistic Regression,
shallow Decision Tree, and the saved ANN pipeline on the exact same strictly student-isolated
validation and held-out test splits, plus per-module subgroup analysis.
"""

from pathlib import Path
import pickle

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.tree import DecisionTreeClassifier

ROOT = Path(__file__).resolve().parents[1]

TRAIN_PATH = ROOT / "data" / "processed" / "train.csv"
VALIDATION_PATH = ROOT / "data" / "processed" / "validation.csv"
TEST_PATH = ROOT / "data" / "processed" / "test.csv"

MODEL_PATH = ROOT / "models" / "ann_model.pkl"
ANN_VALIDATION_PATH = ROOT / "data" / "reports" / "step3_ann_validation_predictions.csv"
ANN_TEST_PATH = ROOT / "data" / "reports" / "step3_ann_test_predictions.csv"

REPORT_DIR = ROOT / "data" / "reports"
RESULTS_DIR = ROOT / "results"

BASELINE_THRESHOLD = 50.0
EXCLUDED_COLS = ["risk", "final_result", "id_student"]


def calculate_metrics(actual, predicted, split, model_name):
    """Compute binary classification metrics and error counts."""
    return {
        "Split": split,
        "Model": model_name,
        "Accuracy": accuracy_score(actual, predicted),
        "Precision": precision_score(actual, predicted, zero_division=0),
        "Recall": recall_score(actual, predicted, zero_division=0),
        "F1 Score": f1_score(actual, predicted, zero_division=0),
        "False Positives": int(((actual == 0) & (predicted == 1)).sum()),
        "False Negatives": int(((actual == 1) & (predicted == 0)).sum()),
    }


def load_and_validate(split_path, prediction_path, split_name):
    """Validate split data and saved ANN prediction alignment row by row."""
    split = pd.read_csv(split_path)
    ann = pd.read_csv(prediction_path)

    required_split_columns = {"risk", "assessment_average"}
    required_prediction_columns = {"actual_risk", "predicted_risk", "risk_probability"}

    if not required_split_columns.issubset(split.columns):
        raise ValueError(f"{split_name}: required columns are missing from split data.")

    if not required_prediction_columns.issubset(ann.columns):
        raise ValueError(f"{split_name}: required ANN prediction columns are missing.")

    if len(split) != len(ann):
        raise ValueError(f"{split_name}: split and ANN prediction row counts differ.")

    actual = split["risk"].reset_index(drop=True).astype(int)
    ann_actual = ann["actual_risk"].reset_index(drop=True).astype(int)

    if not actual.equals(ann_actual):
        raise ValueError(
            f"{split_name}: actual labels do not match row by row. "
            "Comparison stopped to prevent misleading results."
        )

    if split["assessment_average"].isna().any():
        raise ValueError(f"{split_name}: assessment_average contains missing values.")

    return split.reset_index(drop=True), ann.reset_index(drop=True)


def fit_independent_benchmarks(train_df):
    """Fit independent baseline models strictly on the training split preprocessor."""
    with MODEL_PATH.open("rb") as source:
        ann_pipeline = pickle.load(source)
    preprocessor = ann_pipeline.named_steps["preprocessor"]

    X_train = train_df.drop(columns=EXCLUDED_COLS, errors="ignore")
    y_train = train_df["risk"].astype(int)
    X_train_proc = preprocessor.transform(X_train)

    benchmarks = {
        "Majority Dummy": DummyClassifier(strategy="most_frequent"),
        "Decision Tree (d=4)": DecisionTreeClassifier(max_depth=4, random_state=42),
        "Logistic Regression": LogisticRegression(max_iter=1000, random_state=42),
    }
    for clf in benchmarks.values():
        clf.fit(X_train_proc, y_train)

    return preprocessor, benchmarks


def evaluate_subgroups(test_df, preds_by_model):
    """Evaluate baseline vs ML models across independent course modules on held-out test rows."""
    rows = []
    for module in sorted(test_df["code_module"].unique()):
        mask = test_df["code_module"] == module
        y_sub = test_df.loc[mask, "risk"].astype(int)
        for model_name, preds in preds_by_model.items():
            p_sub = preds[mask]
            rows.append({
                "Module": module,
                "Rows": int(mask.sum()),
                "AtRisk_Rate": round(float(y_sub.mean()), 4),
                "Model": model_name,
                "Accuracy": round(float(accuracy_score(y_sub, p_sub)), 4),
                "Recall": round(float(recall_score(y_sub, p_sub, zero_division=0)), 4),
                "F1_Score": round(float(f1_score(y_sub, p_sub, zero_division=0)), 4),
                "False_Negatives": int(((y_sub == 1) & (p_sub == 0)).sum()),
            })
    return pd.DataFrame(rows)


def main():
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    train = pd.read_csv(TRAIN_PATH)

    if "assessment_average" not in train.columns or "risk" not in train.columns:
        raise ValueError("Training data is missing required columns.")

    if train["assessment_average"].isna().any():
        raise ValueError("Training assessment averages contain missing values.")

    if set(train["risk"].dropna().unique()) != {0, 1}:
        raise ValueError("Expected risk labels 0 and 1 in training data.")

    preprocessor, benchmarks = fit_independent_benchmarks(train)

    print(f"Baseline rule: assessment_average <= {BASELINE_THRESHOLD}")
    print("Threshold was fixed before validation/test evaluation.")

    all_metrics = []
    extended_metrics = []
    comparison_rows = []
    paired_outputs = {}
    test_preds_for_subgroups = {}

    for split_name, split_path, ann_path in [
        ("validation", VALIDATION_PATH, ANN_VALIDATION_PATH),
        ("test", TEST_PATH, ANN_TEST_PATH),
    ]:
        split, ann = load_and_validate(split_path, ann_path, split_name)

        actual = split["risk"].astype(int)
        baseline_pred = (split["assessment_average"] <= BASELINE_THRESHOLD).astype(int)
        ann_pred = ann["predicted_risk"].astype(int)

        X_split_proc = preprocessor.transform(split.drop(columns=EXCLUDED_COLS, errors="ignore"))

        baseline_metrics = calculate_metrics(actual, baseline_pred, split_name, "Threshold Baseline")
        ann_metrics = calculate_metrics(actual, ann_pred, split_name, "ANN")

        all_metrics.extend([baseline_metrics, ann_metrics])
        extended_metrics.append(baseline_metrics)

        split_bench_preds = {"Threshold Baseline": baseline_pred.to_numpy()}
        for b_name, b_clf in benchmarks.items():
            b_pred = b_clf.predict(X_split_proc).astype(int)
            extended_metrics.append(calculate_metrics(actual, b_pred, split_name, b_name))
            split_bench_preds[b_name] = b_pred

        extended_metrics.append(ann_metrics)
        split_bench_preds["ANN"] = ann_pred.to_numpy()

        if split_name == "test":
            test_preds_for_subgroups = split_bench_preds

        comparison_rows.append({
            "Split": split_name,
            "Baseline Threshold": BASELINE_THRESHOLD,
            "Baseline Accuracy": baseline_metrics["Accuracy"],
            "ANN Accuracy": ann_metrics["Accuracy"],
            "Baseline Precision": baseline_metrics["Precision"],
            "ANN Precision": ann_metrics["Precision"],
            "Baseline Recall": baseline_metrics["Recall"],
            "ANN Recall": ann_metrics["Recall"],
            "Baseline F1 Score": baseline_metrics["F1 Score"],
            "ANN F1 Score": ann_metrics["F1 Score"],
            "Baseline False Positives": baseline_metrics["False Positives"],
            "ANN False Positives": ann_metrics["False Positives"],
            "Baseline False Negatives": baseline_metrics["False Negatives"],
            "ANN False Negatives": ann_metrics["False Negatives"],
        })

        paired = pd.DataFrame({
            "row_index": range(len(split)),
            "id_student": split["id_student"],
            "actual_risk": actual,
            "assessment_average": split["assessment_average"],
            "baseline_predicted_risk": baseline_pred,
            "logreg_predicted_risk": split_bench_preds["Logistic Regression"],
            "dtree_predicted_risk": split_bench_preds["Decision Tree (d=4)"],
            "ann_predicted_risk": ann_pred,
            "ann_risk_probability": ann["risk_probability"],
        })
        paired_outputs[split_name] = paired

        print(f"\n===== {split_name.upper()} =====")
        split_ext_df = pd.DataFrame([m for m in extended_metrics if m["Split"] == split_name])
        print(split_ext_df.round(4).to_string(index=False))
        print("\nBaseline confusion matrix:")
        print(confusion_matrix(actual, baseline_pred, labels=[0, 1]))

    pd.DataFrame(all_metrics).to_csv(REPORT_DIR / "step4_baseline_metrics.csv", index=False)
    pd.DataFrame(comparison_rows).to_csv(REPORT_DIR / "step4_comparison.csv", index=False)

    ext_df = pd.DataFrame(extended_metrics)
    ext_df.to_csv(REPORT_DIR / "step4_extended_model_comparison.csv", index=False)

    test_df = pd.read_csv(TEST_PATH)
    subgroup_df = evaluate_subgroups(
        test_df,
        {
            k: test_preds_for_subgroups[k]
            for k in ["Threshold Baseline", "Decision Tree (d=4)", "Logistic Regression", "ANN"]
        },
    )
    subgroup_df.to_csv(REPORT_DIR / "step4_module_subgroup_comparison.csv", index=False)

    paired_outputs["validation"].to_csv(
        REPORT_DIR / "step4_validation_paired_predictions.csv", index=False
    )
    paired_outputs["test"].to_csv(
        REPORT_DIR / "step4_test_paired_predictions.csv", index=False
    )

    # Plot widened comparison (F1 Score across 5 models on validation vs test)
    model_order = [
        "Majority Dummy",
        "Threshold Baseline",
        "Decision Tree (d=4)",
        "Logistic Regression",
        "ANN",
    ]
    pivot = ext_df.pivot(index="Model", columns="Split", values="F1 Score").reindex(model_order)
    ax = pivot[["validation", "test"]].plot(kind="bar", figsize=(9.5, 5.2), ylim=(0, 1.0))
    ax.set_title("Widened Model Comparison (F1 Score on Student-Isolated Splits)")
    ax.set_ylabel("F1 Score")
    ax.set_xlabel("Model")
    ax.legend(["Validation (4,857)", "Held-Out Test (4,894)"])
    ax.grid(axis="y", alpha=0.3)
    plt.xticks(rotation=15, ha="right")
    plt.tight_layout()
    plt.savefig(RESULTS_DIR / "step4_baseline_vs_ann.png", dpi=150)
    plt.close()

    print("\n===== TEST SUBGROUP SUMMARY (ANN vs THRESHOLD BASELINE) ===")
    ann_sub = subgroup_df[subgroup_df["Model"] == "ANN"][["Module", "Rows", "Accuracy", "F1_Score", "False_Negatives"]]
    base_sub = subgroup_df[subgroup_df["Model"] == "Threshold Baseline"][["Module", "Accuracy", "F1_Score", "False_Negatives"]]
    merged_sub = ann_sub.merge(base_sub, on="Module", suffixes=("_ANN", "_Baseline"))
    print(merged_sub.to_string(index=False))

    print("\nStep 4 widened comparison completed.")
    print("Reports saved in:", REPORT_DIR)
    print("Graph saved in:", RESULTS_DIR / "step4_baseline_vs_ann.png")


if __name__ == "__main__":
    main()
