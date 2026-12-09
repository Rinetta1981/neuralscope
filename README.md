# NeuralScope

### Sociolinguistic Interpretability of Multi-Agent AI Communication

![CI](https://github.com/Rinetta1981/neuralscope/actions/workflows/reproducibility.yml/badge.svg)
![Python](https://img.shields.io/badge/Python-3.13-blue)
![PyTorch](https://img.shields.io/badge/PyTorch-2.11-orange)
![License](https://img.shields.io/badge/License-MIT-green)
![Version](https://img.shields.io/badge/Version-0.1.0-blue)

**AI Safety · Emergent Communication · Representational Interpretability · Multi-Agent Oversight · Computational Sociolinguistics**

## Overview

NeuralScope is an independent computational AI safety research programme investigating how sociolinguistic theory can inform the interpretation, evaluation and oversight of machine-native communication between artificial agents.

The central research question is:

> How does recipient knowledge shape the organisation, decodability and functional effectiveness of learned inter-agent representations?

Drawing on sociolinguistic theories of audience design, register, indexicality and interaction, NeuralScope investigates communicative context as a variable in representational interpretability.

The current implementation uses lightweight neural sender–receiver agents communicating through a continuous latent channel.

## Research Contributions

The initial research phase provides:

- A controlled experimental framework for recipient-conditioned neural communication.
- Behavioural and representational evidence of latent audience design.
- Causal interventions on sender-side audience information.
- Linear probing of recipient-conditioned feature decodability.
- Cross-context monitoring experiments.
- An evaluation of receiver uncertainty as an error-detection signal.
- A reusable PyTorch implementation.
- Automated computational reproducibility infrastructure.

## Key Empirical Findings

The initial research phase comprises 50 trained sender–receiver pairs across 25 matched random seeds, including 20 fresh replication seeds per experimental condition.

| Metric | Replication result | 95% confidence interval |
|---|---:|---|
| Colour representational selectivity | +0.6169 | [0.5645, 0.6693] |
| Shape representational selectivity | +0.5718 | [0.5153, 0.6283] |
| Colour decodability advantage | +46.88 pp | [40.27, 53.48] |
| Shape decodability advantage | +45.94 pp | [37.98, 53.89] |
| High-noise communication advantage | +4.93 pp | [4.08, 5.77] |
| Accuracy drop after incorrect audience conditioning | 33.07 pp | [31.12, 35.02] |

All six effects were positive across all 20 replication seeds.

No reliable audience-awareness advantage was established under clean-channel conditions.

Values in this table refer to the original Kaggle experiments.

## Experimental Architecture

The communication game contains:

- 16 objects formed from four colours and four shapes.
- Three recipient knowledge states.
- 48 unique object-audience combinations.
- Audience-aware and audience-blind senders.
- A continuous two-dimensional communication channel.
- A receiver that predicts the intended object.
- Gaussian channel noise.
- Joint sender–receiver optimisation.

The audience-aware sender receives explicit information about the recipient's knowledge state. The audience-blind sender does not.

Both receivers have access to their own partial object knowledge.

## Experiment 01 — Latent Audience Design

**Status: Completed; fresh-seed replication completed.**

Audience-aware neural agents learned to differentiate information more strongly when recipients did not already possess it.

The findings provide converging behavioural, representational, decodability and causal evidence of recipient-conditioned latent communication within a controlled neural communication game.

### Communication Robustness

![Communication robustness](notebooks/NeuralScope_v0.1_COMPLETE/neuralscope_exp01_results.png)

### Learned Latent Representations

The same object can acquire different numerical representations depending on recipient knowledge.

![Latent audience design](notebooks/NeuralScope_v0.1_COMPLETE/neuralscope_exp01_latent_map.png)

### Causal Intervention

Incorrect audience information was supplied to trained senders while the receiver's actual knowledge and intended object remained unchanged.

This intervention reduced communication accuracy in audience-aware agents.

The audience-blind condition served as a negative control.

## Experiment 02 — Latent Register Robustness and Oversight

**Status: Exploratory evaluation completed.**

This experiment investigates whether monitoring systems trained in one communicative context generalise to another.

| Monitoring approach | Audience-aware AUROC | Audience-blind AUROC |
|---|---:|---:|
| Message-only specialist | 0.5207 | 0.5032 |
| Message-only transferred | 0.4469 | 0.4622 |
| Receiver uncertainty alone | 0.8012 | 0.7416 |
| Enhanced specialist | 0.7466 | 0.6691 |
| Enhanced transferred | 0.7233 | 0.6553 |

Receiver uncertainty alone consistently outperformed the more complex enhanced specialist monitor.

The experiments did not establish that audience awareness independently increases enhanced-monitor transfer penalties.

The original message-only specialist performed near chance, limiting the interpretation of its transfer results.

Positive, null and inconclusive findings are reported transparently.

## Proposed Research Constructs

### Latent Audience Design (LAD)

Systematic adaptation of learned inter-agent messages to the informational state of a recipient.

### Audience-Conditioned Representational Selectivity (ACRS)

Increased representational differentiation of information relevant to recipient needs.

### Interactional Interpretability

An analytical framework examining transmitted representations alongside recipient processing and interactional context.

These are working research constructs whose originality relative to existing literature remains to be established.

## Research Programme

| Experiment | Theoretical foundation | Status |
|---|---|---|
| 01. Latent Audience Design | Audience Design and Common Ground | Completed; fresh-seed replication |
| 02. Latent Register Robustness | Register Theory and Distribution Shift | Exploratory evaluation |
| 03. Latent Indexicality | Indexicality Theory | Planned |
| 04. Neural Sociolects | Sociolinguistic Network Theory | Planned |
| 05. Conversational Repair | Conversation Analysis | Planned |

## Technical Methodology

- PyTorch neural network implementation
- Sender–receiver communication games
- Continuous latent communication channels
- Gaussian noise manipulation
- Representational geometry
- Linear probing
- Held-out probe evaluation
- Causal interventions
- Communication ablation
- Cross-context monitoring
- AUROC and average precision
- Paired statistical analysis
- Fresh-seed replication
- Uncertainty-based error detection

## Repository Structure

```text
neuralscope/
├── neuralscope/
│   ├── __init__.py
│   └── core.py
├── tests/
│   ├── test_core.py
│   └── test_parity.py
├── scripts/
│   ├── prepare_notebook.py
│   ├── compare_results.py
│   └── validate_findings.py
├── notebooks/
│   └── NeuralScope_v0.1_COMPLETE/
├── docs/
│   ├── research_report.md
│   └── reproducibility.md
├── .github/workflows/
│   └── reproducibility.yml
├── requirements.txt
├── CITATION.cff
├── LICENSE
└── README.md
```

## Quick Start

Clone the repository:

```bash
git clone https://github.com/Rinetta1981/neuralscope.git
cd neuralscope
```

Using a Python 3.13 environment, install the CPU version of PyTorch and the experimental dependencies:

```bash
python -m pip install torch==2.11.0 --index-url https://download.pytorch.org/whl/cpu
python -m pip install -r requirements.txt
```

## Using NeuralScope

Train an audience-aware sender–receiver pair:

```python
import torch

from neuralscope import (
    ExperimentConfig,
    build_experimental_tensors,
    train_agents,
)

torch.set_num_threads(1)

config = ExperimentConfig()

sender, receiver, history = train_agents(
    audience_aware=True,
    seed=42,
    config=config,
)

x, a, k, y = build_experimental_tensors()

with torch.no_grad():
    messages = sender(x, a)
    logits = receiver(messages, k)
    predictions = logits.argmax(dim=1)

accuracy = (predictions == y).float().mean().item()

print("Latent message shape:", messages.shape)
print("Clean-channel accuracy:", accuracy)
```

The example evaluates communication on the experimental combinations used for training. It is not a held-out generalisation test.

## Configurable Experimental Parameters

| Parameter | Default |
|---|---:|
| Latent message dimensions | 2 |
| Hidden layer dimensions | 32 |
| Training steps | 500 |
| Learning rate | 0.01 |
| Training noise | 0.15 |
| Training repetitions | 8 |

The modular implementation supports alternative configurations.

Alternative architectures and hyperparameters have not yet been systematically evaluated.

## Automated Testing

From the repository root:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

The automated test suite contains:

- 13 component-level unit tests.
- 6 notebook–package parity tests.

The parity tests compare the original notebook implementation and the modular package under identical computational conditions.

They establish exact agreement for:

- Dataset generation.
- Experimental tensors.
- Training loss histories.
- Learned neural network parameters.
- Latent messages.
- Receiver prediction scores.

Training parity is evaluated for both audience-aware and audience-blind conditions using seeds 42 and 100.

## Computational Reproducibility

The original experiments were conducted using PyTorch in a CPU-based Kaggle environment.

The complete experimental notebook has subsequently been executed successfully in a fresh GitHub Actions environment.

The latest verified workflow reported:

| Assessment | Result |
|---|---|
| Python package validation | Passed |
| Automated unit tests | 13/13 passed |
| Notebook–package parity tests | 6/6 passed |
| Full experimental execution | Passed |
| Experimental artefact verification | Passed |
| Scientific regression checks | 10/10 passed |
| Strict cross-environment CSV comparisons | 1/14 passed |

Strict numerical discrepancies remain documented rather than suppressed.

Scientific regression checks employ practical engineering tolerances selected after the initial cross-environment comparison. They do not establish formal statistical equivalence or independent scientific replication.

See:

- [Reproducibility report](docs/reproducibility.md)
- [Verified GitHub Actions workflow](https://github.com/Rinetta1981/neuralscope/actions/runs/48424287509)
- [All GitHub Actions runs](https://github.com/Rinetta1981/neuralscope/actions)

## Reproducing the Full Experiments

Generate a portable version of the archived notebook:

```bash
python scripts/prepare_notebook.py
```

The original notebook remains unchanged.

The automated workflow specifies the full execution procedure, including notebook execution, output verification and scientific regression checks.

Researchers can also trigger the workflow through the GitHub Actions interface on their own fork.

## Research Resources

- [Technical Research Report](docs/research_report.md)
- [Cross-Environment Reproducibility Report](docs/reproducibility.md)
- [Original Experimental Notebook](notebooks/NeuralScope_v0.1_COMPLETE/NeuralScope_01_02.ipynb)
- [Experimental Results and Figures](notebooks/NeuralScope_v0.1_COMPLETE/)
- [Replication Statistics](notebooks/NeuralScope_v0.1_COMPLETE/neuralscope_exp01_statistics.csv)
- [Final Monitoring Statistics](notebooks/NeuralScope_v0.1_COMPLETE/neuralscope_final_statistics.csv)
- [Experimental Metadata](notebooks/NeuralScope_v0.1_COMPLETE/neuralscope_metadata.json)

## AI Safety Relevance

NeuralScope investigates foundational questions relevant to:

- Interpretability of inter-agent communication.
- Context-sensitive AI oversight.
- Emergent communication protocols.
- Distribution shift in monitoring systems.
- Multi-agent alignment.
- Recipient-dependent information accessibility.
- Communication robustness.
- Lightweight uncertainty-based monitoring.

The current experiments investigate task-error detection rather than malicious intent, deception or covert collusion.

The implications for advanced AI systems remain research hypotheses.

## Scientific Limitations

- The experiments use lightweight neural agents rather than LLMs.
- Recipient knowledge is explicitly supplied to audience-aware senders.
- All 16 objects are encountered during agent training.
- Held-out object combinations are used for probe evaluation, not for agent training evaluation.
- Replication across random initialisations does not establish cross-architecture generalisation.
- Strict numerical agreement across computational environments has not been established.
- The monitoring experiments remain exploratory.
- The work has not yet been independently replicated or peer-reviewed.

## Research Principles

- Empirical evidence before theoretical claims.
- Controlled experimentation.
- Causal validation.
- Transparent reporting of null results.
- Reproducibility.
- Avoidance of unsupported anthropomorphic interpretations.

## Related Research

- [VOXGATE](https://github.com/Rinetta1981/voxgate)
- [Indexical Circuits](https://github.com/Rinetta1981/indexical-circuits)
- [Register Feature Family](https://github.com/Rinetta1981/register-feature-family)
- [Provenance Alignment](https://github.com/Rinetta1981/provenance-alignment)
- [Sociolinguistic Invariance](https://github.com/Rinetta1981/sociolinguistic-invariance)

## Citation

If you use NeuralScope in your research, please cite the repository.

```bibtex
@software{theodoropoulou2026neuralscope,
  author = {Theodoropoulou, Irene},
  title = {NeuralScope: Sociolinguistic Interpretability
           of Multi-Agent AI Communication},
  year = {2026},
  version = {0.1.0},
  url = {https://github.com/Rinetta1981/neuralscope}
}
```

See also [CITATION.cff](CITATION.cff).

## Author

**Irene Theodoropoulou, PhD**

Sociolinguistics | AI Safety | Alignment | Representational Interpretability

[Research Portfolio](https://sites.google.com/view/irenes-webs/home) · [Google Scholar](https://scholar.google.com/citations?user=Vxsw1hAAAAAJ&hl=en) · [LinkedIn](https://www.linkedin.com/in/irene-theodoropoulou-a12aa611/)

## License

MIT

## Version

v0.1.0 — Initial research phase, December 2026.

Independent research. Not yet peer-reviewed.
