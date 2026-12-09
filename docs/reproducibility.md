# NeuralScope: Cross-Environment Reproducibility

## Overview

NeuralScope v0.1.0 was initially developed and evaluated in a CPU-based Kaggle environment. The experimental notebook was subsequently executed in a fresh GitHub Actions environment to assess computational reproducibility.

The original experimental artefacts have been preserved without modification.

## Reproducibility Assessment

Three levels of reproducibility were investigated:

1. Execution reproducibility.
2. Strict numerical agreement.
3. Reproduction of principal scientific findings.

## Computational Environments

| Dependency | Kaggle | GitHub Actions |
|---|---|---|
| Python | 3.13.18 | 3.13.18 |
| PyTorch | 2.11.0+cpu | 2.11.0+cpu |
| NumPy | 2.1.3 | 2.1.3 |
| Pandas | 2.3.3 | 2.3.3 |
| Scikit-learn | 1.6.1 | 1.6.1 |
| SciPy | 1.16.3 | 1.16.3 |
| GCC | 13.3.0 | 15.2.0 |

## Execution Reproducibility

The complete experimental notebook executed successfully in GitHub Actions.

The automated pipeline verified:

- Dependency installation.
- Notebook preparation and portability.
- Notebook structure and Python syntax.
- Full experimental execution.
- Research artefact generation.
- Preservation of the original experimental files.

## Strict Numerical Comparison

Fourteen original CSV files were compared against independently regenerated CSV files using the following numerical tolerances:

- Absolute tolerance: 1e-6.
- Relative tolerance: 1e-5.

One CSV file passed the strict comparison, while thirteen exhibited numerical discrepancies.

The audience-dependent probe selectivity file passed.

Strict numerical agreement across computational environments was therefore not established.

## Reproduction of Scientific Findings

| Metric | Original Kaggle | Reproduced GitHub |
|---|---:|---:|
| Colour selectivity | 0.6169 | 0.6177 |
| Shape selectivity | 0.5718 | 0.5721 |
| Clean-channel accuracy advantage (pp) | 0.2083 | 0.2083 |
| High-noise accuracy advantage (pp) | 4.9251 | 4.9455 |
| Causal intervention accuracy drop (pp) | 33.0729 | 33.0208 |
| Colour decodability advantage (pp) | 46.8750 | 46.8750 |
| Shape decodability advantage (pp) | 45.9375 | 45.9375 |
| Audience-aware uncertainty AUROC | 0.8012 | 0.8015 |

All six principal positive effects associated with latent audience design remained positive across all twenty replication seeds.

The absence of a demonstrated clean-channel accuracy advantage was also reproduced.

## Reproduced Confidence Intervals

| Metric | GitHub 95% confidence interval |
|---|---|
| Colour selectivity | [0.5656, 0.6697] |
| Shape selectivity | [0.5159, 0.6283] |
| High-noise advantage (pp) | [4.0970, 5.7939] |
| Causal intervention accuracy drop (pp) | [30.9579, 35.0837] |
| Colour decodability advantage (pp) | [40.2658, 53.4842] |
| Shape decodability advantage (pp) | [37.9818, 53.8932] |

## Monitoring Robustness

Receiver uncertainty continued to outperform the enhanced specialist monitoring system.

The additional enhanced-monitor transfer penalty associated with audience awareness remained inconclusive.

For the original message-only monitor, the confidence interval for the additional audience-aware transfer penalty was sensitive to the computational environment. It marginally included zero in Kaggle but marginally excluded zero in GitHub Actions.

Given the near-chance performance of the original specialist monitor, this does not establish a reliable audience-specific oversight vulnerability.

## Interpretation

The computational environments exhibited small numerical variations, potentially associated with differences in floating-point operations, compiler configurations or underlying hardware.

The precise source of these discrepancies has not been isolated.

Nevertheless, the principal findings concerning recipient-conditioned representational selectivity, linear decodability, communication robustness and causal audience dependence were reproduced.

## Limitations

This assessment reproduces the same experimental methodology across computational environments. It is not an independent replication across different neural architectures, tasks or research teams.

Strict numerical equivalence has not been established.

The monitoring experiments remain exploratory.

## Reproducibility Status

- Execution reproducibility: established.
- Strict numerical agreement: not established.
- Reproduction of principal scientific findings: established across the two tested environments.
- Cross-architecture generalisation: pending.

## Evidence

- [GitHub Actions reproducibility workflow](https://github.com/Rinetta1981/neuralscope/actions/runs/48407243079)
- [Original experimental artefacts](../notebooks/NeuralScope_v0.1_COMPLETE/)
- [Numerical comparison script](../scripts/compare_results.py)

The original experimental results and failed numerical checks are retained to support transparent scientific reporting.
