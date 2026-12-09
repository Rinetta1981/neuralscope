"""Compare original and independently reproduced results."""

from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

ORIGINAL = (
    ROOT / "notebooks" / "NeuralScope_v0.1_COMPLETE"
)

REPRODUCED = ROOT / "neuralscope_outputs"

# Allow small floating-point differences.
ATOL = 1e-6
RTOL = 1e-5


def compare_results():
    """Compare archived and regenerated CSV files."""

    records = []

    original_files = sorted(ORIGINAL.glob("*.csv"))

    if len(original_files) != 14:
        raise RuntimeError(
            "Expected 14 original CSV files."
        )

    for original_path in original_files:

        reproduced_path = (
            REPRODUCED / original_path.name
        )

        record = {
            "file": original_path.name,
            "status": "PASS",
            "details": ""
        }

        try:

            original = pd.read_csv(original_path)
            reproduced = pd.read_csv(reproduced_path)

            # Compare dimensions, columns and values.
            pd.testing.assert_frame_equal(
                original,
                reproduced,
                check_dtype=False,
                check_exact=False,
                atol=ATOL,
                rtol=RTOL
            )

            record["rows"] = len(original)
            record["columns"] = len(original.columns)

        except (AssertionError, FileNotFoundError) as error:

            record["status"] = "FAIL"
            record["details"] = str(error)

        records.append(record)

        print(
            record["status"],
            original_path.name
        )

    report = pd.DataFrame(records)

    report.to_csv(
        REPRODUCED / "reproducibility_report.csv",
        index=False
    )

    passed = (report["status"] == "PASS").sum()

    print("\nFiles compared:", len(report))
    print("Files passed:", passed)
    print("Files failed:", len(report) - passed)

    if passed != len(report):
        raise SystemExit(
            "Numerical discrepancies detected."
        )

    print("Numerical reproducibility checks passed.")


if __name__ == "__main__":
    compare_results()
