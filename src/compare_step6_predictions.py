"""Compare the SC03 reference CSV with the normal-case app download."""

import argparse
import csv
from math import isclose, isfinite
from pathlib import Path

try:
    from src.product_predict import FEATURES, CATEGORICAL_FEATURES, INTEGER_FEATURES, ROOT
except ImportError:
    from product_predict import FEATURES, CATEGORICAL_FEATURES, INTEGER_FEATURES, ROOT

REPORT_DIR = ROOT / "data" / "reports"


def read_prediction(path):
    """Read and validate a single-row prediction CSV file."""
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        if not reader.fieldnames:
            raise ValueError(f"{path.name}: file is empty or missing CSV header.")
        rows = list(reader)

    if len(rows) != 1:
        raise ValueError(f"{path.name}: expected exactly one prediction row.")

    row = rows[0]
    if None in row:
        raise ValueError(f"{path.name}: malformed CSV row with extra columns.")

    for field in [*FEATURES, "predicted_class", "label", "risk_probability"]:
        val = row.get(field)
        if val is None or str(val).strip() == "":
            raise ValueError(f"{path.name}: missing value for {field}.")

    for name in FEATURES:
        if name not in CATEGORICAL_FEATURES:
            num = float(row[name])
            if not isfinite(num):
                raise ValueError(f"{path.name}: non-finite number for {name}.")
            if name in INTEGER_FEATURES and not num.is_integer():
                raise ValueError(f"{path.name}: fractional value invalid for integer field {name}.")

    prob = float(row["risk_probability"])
    if not (isfinite(prob) and 0.0 <= prob <= 1.0):
        raise ValueError(f"{path.name}: invalid risk_probability value.")

    return row


def compare_prediction_files(reference_path, app_path):
    """Compare two single-row prediction CSVs and return list of differing fields."""
    reference = read_prediction(reference_path)
    app = read_prediction(app_path)
    differences = []

    for name in FEATURES:
        if name in CATEGORICAL_FEATURES:
            if reference[name].strip() != app[name].strip():
                differences.append(name)
        else:
            if not isclose(
                float(reference[name]),
                float(app[name]),
                rel_tol=1e-9,
                abs_tol=1e-9,
            ):
                differences.append(name)

    for name in ("predicted_class", "label"):
        if reference[name].strip() != app[name].strip():
            differences.append(name)

    if not isclose(
        float(reference["risk_probability"]),
        float(app["risk_probability"]),
        rel_tol=1e-4,
        abs_tol=1e-4,
    ):
        differences.append("risk_probability")

    return differences, app


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "reference",
        type=Path,
        nargs="?",
        default=REPORT_DIR / "step5_ui_reference_prediction.csv",
    )
    parser.add_argument(
        "app_download",
        type=Path,
        nargs="?",
        default=REPORT_DIR / "step6_ui_prediction.csv",
    )
    args = parser.parse_args()

    try:
        differences, app = compare_prediction_files(args.reference, args.app_download)
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(1, f"FAIL: {error}\n")

    if differences:
        parser.exit(1, f"FAIL: Different values in {', '.join(differences)}.\n")

    print("PASS: All twenty inputs, the predicted class, risk probability, and the label match.")
    print(f"Class {app['predicted_class']} - {app['label']} (prob={app['risk_probability']})")


if __name__ == "__main__":
    main()
