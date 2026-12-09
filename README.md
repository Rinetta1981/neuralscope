# NeuralScope

### Sociolinguistic Interpretability of Multi-Agent AI Communication

**AI Safety · Emergent Communication · Representational Interpretability · Multi-Agent Oversight · Computational Sociolinguistics**

## Overview

NeuralScope is an independent computational AI safety research programme investigating how sociolinguistic theory can inform the interpretation, evaluation and oversight of machine-native communication between artificial agents.

The project examines whether neural agents develop systematic communicative variation according to recipient knowledge, interactional context and informational needs.

Rather than treating latent communication as context-independent, NeuralScope investigates how communicative context shapes the organisation, decodability and functional effectiveness of learned representations.

## Key Empirical Findings

The initial research phase comprises 50 trained neural sender–receiver pairs across 25 matched random seeds, including 20 fresh-seed replication runs per architecture.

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

## Experiment 01 — Latent Audience Design

**Status: Initial experiment completed; fresh-seed replication completed.**

Audience-aware neural agents learned to differentiate information more strongly when recipients did not already possess it.

The findings provide converging behavioural, representational, decodability and causal evidence of recipient-conditioned latent communication within a controlled neural communication game.

![Communication robustness](notebooks/NeuralScope_v0.1_COMPLETE/neuralscope_exp01_results.png)

### Learned Latent Representations

The same object can acquire different numerical representations depending on recipient knowledge.

![Latent audience design](notebooks/NeuralScope_v0.1_COMPLETE/neuralscope_exp01_latent_map.png)

## Experiment 02 — Latent Register Robustness and Oversight

**Status: Exploratory evaluation completed; independent validation pending.**

The project investigates whether monitoring systems trained in one communicative context generalise to another.

| Monitoring approach | Audience-aware AUROC | Audience-blind AUROC |
|---|---:|---:|
| Message-only specialist | 0.5207 | 0.5032 |
| Message-only transferred | 0.4469 | 0.4622 |
| Receiver uncertainty alone | 0.8012 | 0.7416 |
| Enhanced specialist | 0.7466 | 0.6691 |
| Enhanced transferred | 0.7233 | 0.6553 |

Receiver uncertainty alone consistently outperformed the more complex enhanced specialist monitor.

The experiments did not establish that audience awareness independently increases monitoring transfer penalties.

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
| 01. Latent Audience Design | Audience Design and Common Ground | Replicated |
| 02. Latent Register Robustness | Register Theory and Distribution Shift | Exploratory evaluation completed |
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

## Repository Resources

- [Technical Research Report](docs/research_report.md)
- [Experimental Notebook](notebooks/NeuralScope_v0.1_COMPLETE/NeuralScope_01_02.ipynb)
- [Experimental Results and Figures](notebooks/NeuralScope_v0.1_COMPLETE/)
- [Replication Statistics](notebooks/NeuralScope_v0.1_COMPLETE/neuralscope_exp01_statistics.csv)
- [Final Monitoring Statistics](notebooks/NeuralScope_v0.1_COMPLETE/neuralscope_final_statistics.csv)
- [Experimental Metadata](notebooks/NeuralScope_v0.1_COMPLETE/neuralscope_metadata.json)
- [Computational Dependencies](requirements.txt)

## AI Safety Relevance

NeuralScope investigates foundational questions relevant to:

- Interpretability of inter-agent communication
- Context-sensitive AI oversight
- Emergent communication protocols
- Distribution shift in monitoring systems
- Multi-agent alignment
- Recipient-dependent information accessibility
- Communication robustness
- Lightweight uncertainty-based monitoring

The current experiments investigate task-error detection rather than malicious intent, deception or covert collusion.

## Reproducibility

The initial experiments were conducted using PyTorch in a CPU-based Kaggle environment.

Experimental code, numerical results, figures, random seeds, statistical analyses and environmental metadata are available in this repository.

The archived notebook contains the executed experimental code. Notebook cleanup, portability improvements and independent fresh-environment execution remain pending.

## Scientific Limitations

The current experiments use lightweight neural agents rather than LLMs. Recipient knowledge is explicitly supplied to audience-aware senders, and all 16 objects are encountered during agent training.

Replication establishes robustness across training initialisations rather than generalisation across architectures or tasks.

The monitoring redesign remains exploratory and requires independent replication.

## Research Principles

- Empirical evidence before theoretical claims
- Controlled experimentation
- Causal validation
- Transparent reporting of null results
- Reproducibility
- Avoidance of unsupported anthropomorphic interpretations

## Related Research

- [VOXGATE](https://github.com/Rinetta1981/voxgate)
- [Indexical Circuits](https://github.com/Rinetta1981/indexical-circuits)
- [Register Feature Family](https://github.com/Rinetta1981/register-feature-family)
- [Provenance Alignment](https://github.com/Rinetta1981/provenance-alignment)
- [Sociolinguistic Invariance](https://github.com/Rinetta1981/sociolinguistic-invariance)

## Author

**Irene Theodoropoulou, PhD**

Sociolinguistics | AI Safety | Alignment | Representational Interpretability

[Research Portfolio](https://sites.google.com/view/irenes-webs/home) · [Google Scholar](https://scholar.google.com/citations?user=Vxsw1hAAAAAJ&hl=en) · [LinkedIn](https://www.linkedin.com/in/irene-theodoropoulou-a12aa611/)

## License

MIT

## Version

v0.1.0 — Initial research phase, December 2026.

Independent research. Not yet peer-reviewed.
