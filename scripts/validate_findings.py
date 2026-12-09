"""Validate the reproduction of NeuralScope's principal findings.

Strict numerical agreement is assessed separately.
These checks evaluate the stability of scientific
findings across computational environments.
"""

from pathlib import Path
import math
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]

ORIGINAL = (
    ROOT / "notebooks" / "NeuralScope_v0.1_COMPLETE"
)

REPRODUCED = ROOT / "neuralscope_outputs"


# Practical regression tolerances.
GEOMETRY_TOLERANCE = 0.02
ACCURACY_TOLERANCE = 1.0
AUROC_TOLERANCE = 0.02

EXPECTED_SEEDS = 20


CHECKS = [
    (
        "neuralscope_exp01_statistics.csv",
        "color_selectivity",
        "mean_difference",
        GEOMETRY_TOLERANCE,
        True
    ),
    (
        "neuralscope_exp01_statistics.csv",
        "shape_selectivity",
        "mean_difference",
        GEOMETRY_TOLERANCE,
        True
    ),
    (
        "neuralscope_exp01_statistics.csv",
        "high_noise_accuracy",
        "mean_difference",
        ACCURACY_TOLERANCE,
        True
    ),
    (
        "neuralscope_exp01_statistics.csv",
        "intervention_drop_pp",
        "mean_difference",
        ACCURACY_TOLERANCE,
        True
    ),
    (
        "neuralscope_validation.csv",
        "color_advantage_pp",
        "mean",
        ACCURACY_TOLERANCE,
        True
    ),
    (
        "neuralscope_validation.csv",
        "shape_advantage_pp",
        "mean",
        ACCURACY_TOLERANCE,
        True
    ),
    (
        "neuralscope_final_statistics.csv",
        "aware_confidence_advantage",
        "mean",
        AUROC_TOLERANCE,
        True
    ),
    (
        "neuralscope_final_statistics.csv",
        "blind_confidence_advantage",
        "mean",
        AUROC_TOLERANCE,
        True
    ),
    (
        "neuralscope_exp01_statistics.csv",
        "clean_accuracy",
        "mean_difference",
        ACCURACY_TOLERANCE,
        False
    ),
    (
        "neuralscope_final_statistics.csv",
        "enhanced_additional_aware_penalty",
        "mean",
        AUROC_TOLERANCE,
        False
    )
]


def validate_findings():
    """Compare archived and regenerated scientific effects."""

    records = []

    for filename, metric, column, tolerance, positive in CHECKS:

        original = pd.read_csv(
            ORIGINAL / filename
        ).set_index("metric", verify_integrity=True)

        reproduced = pd.read_csv(
            REPRODUCED / filename
        ).set_index("metric", verify_integrity=True)

        old = float(original.loc[metric, column])
        new = float(reproduced.loc[metric, column])

        lower = float(
            reproduced.loc[metric, "CI_lower"]
        )

        upper = float(
            reproduced.loc[metric, "CI_upper"]
        )

        seeds = int(
            reproduced.loc[metric, "positive_seeds"]
        )

        total = int(
            reproduced.loc[metric, "total_seeds"]
        )

        difference = abs(new - old)

        finite = all(
            math.isfinite(value)
            for value in [old, new, lower, upper]
        )

        valid_interval = lower <= new <= upper

        effect_stable = difference <= tolerance

        if positive:
            conclusion_stable = (
                lower > 0
                and seeds == EXPECTED_SEEDS
            )
        else:
            # Previously inconclusive findings.
            conclusion_stable = lower <= 0 <= upper

        passed = (
            finite
            and valid_interval
            and effect_stable
            and conclusion_stable
            and total == EXPECTED_SEEDS
        )

        status = "PASS" if passed else "FAIL"

        records.append({
            "metric": metric,
            "original": old,
            "reproduced": new,
            "absolute_difference": difference,
            "tolerance": tolerance,
            "CI_lower": lower,
            "CI_upper": upper,
            "positive_seeds": seeds,
            "total_seeds": total,
            "status": status
        })

        print(
            f"{status:4s} | {metric:35s} | "
            f"original={old:.6f} | "
            f"reproduced={new:.6f} | "
            f"difference={difference:.6f}"
        )

    report = pd.DataFrame(records)

    report.to_csv(
        REPRODUCED / "scientific_validation.csv",
        index=False
    )

    passed_count = (report["status"] == "PASS").sum()

    print("\nScientific checks:", len(report))
    print("Passed:", passed_count)
    print("Failed:", len(report) - passed_count)

    if passed_count != len(report):
        raise SystemExit(
            "Scientific regression checks failed."
        )

    print("Scientific regression checks passed.")


if __name__ == "__main__":
    validate_findings()
