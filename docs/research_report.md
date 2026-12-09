# NeuralScope: Technical Research Report

## Latent Audience Design in Neural Agents: Representational Selectivity, Causal Interventions and the Limits of Message-Based Oversight

**Author:** Irene Theodoropoulou, PhD  
**Version:** 0.1.0  
**Date:** December 2026  
**Research areas:** AI Safety, Emergent Communication, Sociolinguistics, Representational Interpretability, Multi-Agent Oversight

## 1. Abstract

NeuralScope investigates whether sociolinguistic principles can inform the computational interpretation and oversight of emergent communication between artificial agents. Drawing on audience design, common ground and interactional sociolinguistics, the project examines how recipient knowledge influences learned latent representations.

Across 50 neural sender–receiver pairs and 25 matched random seeds, audience-aware agents demonstrated systematic representational differentiation of recipient-relevant information. Fresh-seed replication confirmed positive colour and shape selectivity across all 20 replication seeds. Linear probing revealed substantial audience-dependent differences in feature decodability, while causal interventions on audience information reduced communication accuracy by 33.07 percentage points.

A subsequent monitoring experiment found that latent messages alone provided limited predictive information about receiver errors. Receiver uncertainty substantially outperformed more complex message-based monitoring approaches.

The findings establish a controlled computational framework for investigating context-dependent neural communication while identifying limitations of message-only oversight.

## 2. Research Questions

- RQ1: Do neural agents systematically adapt latent representations to recipient knowledge?
- RQ2: Does audience awareness improve communication robustness under channel noise?
- RQ3: Does recipient knowledge influence the linear decodability of transmitted information?
- RQ4: Does incorrect audience conditioning causally disrupt communication?
- RQ5: Does audience-dependent variation undermine cross-context monitoring?
- RQ6: Can recipient uncertainty improve error detection?

## 3. Theoretical Framework

The project operationalises three proposed sociolinguistically informed research constructs.

### Latent Audience Design (LAD)

Systematic adaptation of learned inter-agent representations to the informational state of a recipient.

### Audience-Conditioned Representational Selectivity (ACRS)

Increased representational differentiation of information relevant to a recipient's informational needs.

### Interactional Interpretability

An analytical approach that examines transmitted representations alongside recipient processing and interactional context.

These constructs are informed by audience design, pragmatic common ground, interactional sociolinguistics and conversation analysis. Their theoretical originality relative to existing emergent communication research requires further literature review.

## 4. Experimental Methodology

### 4.1 Communication Environment

The experimental environment comprises 16 objects generated from four colours and four shapes.

Three audience conditions are examined:

- Receiver knows colour.
- Receiver knows shape.
- Receiver knows neither feature.

The resulting experimental space contains 48 unique object–audience combinations.

### 4.2 Neural Architecture

Two neural sender–receiver architectures are compared:

- Audience-aware sender: receives information about both the object and recipient knowledge.
- Audience-blind sender: receives object information but cannot access recipient knowledge.

Both architectures transmit continuous two-dimensional latent messages through a communication channel.

The receiver combines the transmitted message with its existing knowledge to classify the target object.

### 4.3 Experimental Configuration

| Parameter | Value |
|---|---|
| Latent message dimensions | 2 |
| Hidden layer dimensions | 32 |
| Training steps | 500 |
| Learning rate | 0.01 |
| Optimiser | Adam |
| Training noise | 0.15 |
| Exploratory seeds | 42–46 |
| Replication seeds | 100–119 |
| Total trained agent pairs | 50 |
| Computational environment | Kaggle CPU |

### 4.4 Analytical Methods

- Communication accuracy evaluation
- Gaussian channel-noise manipulation
- Communication ablation
- Representational geometry analysis
- Euclidean distance measurement
- Linear probing
- Held-out object combinations for probe evaluation
- Causal audience-conditioning interventions
- Cross-context monitoring
- AUROC and average precision
- Paired statistical comparisons
- Fresh-seed replication

## 5. Experiment 01: Latent Audience Design

### 5.1 Communication Robustness

The replication experiment found that audience-aware agents achieved higher communication accuracy under high channel noise.

| Condition | Audience-aware | Audience-blind | Difference |
|---|---:|---:|---:|
| Clean channel | 98.02% | 97.81% | +0.21 pp |
| High noise | 69.23% | 64.31% | +4.93 pp |

The high-noise advantage was positive across all 20 replication seeds, with a 95% confidence interval of [4.08, 5.77] percentage points.

The clean-channel confidence interval included zero, providing no clear evidence of an audience-awareness advantage under ideal communication conditions.

### 5.2 Representational Selectivity

| Metric | Mean effect | 95% confidence interval | Positive seeds |
|---|---:|---|---:|
| Colour selectivity | 0.6169 | [0.5645, 0.6693] | 20/20 |
| Shape selectivity | 0.5718 | [0.5153, 0.6283] | 20/20 |

Audience-aware agents exhibited greater representational differentiation of features that recipients did not already possess.

Audience-blind agents exhibited no audience-dependent selectivity, consistent with their architecture.

### 5.3 Linear Decodability

| Metric | Mean advantage | 95% confidence interval |
|---|---:|---|
| Colour decodability | 46.88 pp | [40.27, 53.48] |
| Shape decodability | 45.94 pp | [37.98, 53.89] |

Both effects were positive across all 20 replication seeds.

These findings indicate that recipient-relevant information becomes more accessible to a linear classifier. They do not establish that redundant information is absent from the transmitted representation.

### 5.4 Causal Intervention

Incorrect audience information was supplied to the sender while keeping the target object and actual recipient knowledge unchanged.

This intervention reduced clean-channel communication accuracy by an average of 33.07 percentage points.

The 95% confidence interval was [31.12, 35.02] percentage points, with positive effects across all 20 replication seeds.

The audience-blind architecture exhibited no intervention effect, as expected by design.

These results demonstrate causal dependence on audience conditioning within the experimental system, rather than localisation of a specific neural circuit.

## 6. Experiment 02: Latent Register Robustness and Oversight

### 6.1 Message-Based Monitoring

The initial monitoring system attempted to predict receiver errors using transmitted latent messages alone.

| Architecture | Specialist AUROC | Transferred AUROC |
|---|---:|---:|
| Audience-aware | 0.5207 | 0.4469 |
| Audience-blind | 0.5032 | 0.4622 |

The specialist monitors performed approximately at chance level.

Consequently, the initial monitoring experiment did not satisfy the validity requirement for demonstrating meaningful cross-context degradation.

### 6.2 Receiver Uncertainty and Enhanced Monitoring

A subsequent exploratory analysis incorporated receiver uncertainty.

| Monitoring approach | Audience-aware AUROC | Audience-blind AUROC |
|---|---:|---:|
| Receiver uncertainty alone | 0.8012 | 0.7416 |
| Enhanced specialist monitor | 0.7466 | 0.6691 |
| Enhanced transferred monitor | 0.7233 | 0.6553 |

Receiver uncertainty alone outperformed the enhanced specialist monitor across all 20 seeds in both architectures.

For the audience-aware system, the mean AUROC advantage was 0.0546, with a 95% confidence interval of [0.0467, 0.0626].

The additional enhanced-monitor transfer penalty associated with audience awareness was 0.0095, with a confidence interval of [-0.0092, 0.0281].

Therefore, the experiment does not establish that audience awareness independently increases monitoring transfer penalties.

## 7. AI Safety Implications

The findings motivate several research directions:

- Context-sensitive interpretation of latent agent communication.
- Evaluation of recipient-conditioned representational variation.
- Communication monitoring under distribution shift.
- Causal evaluation of contextual dependencies.
- Comparative assessment of message-based and recipient-based oversight.
- Investigation of uncertainty as a lightweight monitoring signal.

The monitoring results suggest that interaction-level information may complement or outperform message-only analysis in certain controlled settings.

These findings concern task-error detection rather than deception, malicious intent, covert collusion or catastrophic risk directly.

## 8. Scientific Limitations

- The experiments use small neural networks rather than large language models.
- Recipient knowledge is explicitly supplied to the audience-aware architecture.
- The agents encounter all 16 objects during training.
- Repeated noise evaluations do not constitute independent semantic observations.
- Replication establishes robustness across initialisations, not across architectures or tasks.
- Linear decodability does not establish complete mechanistic understanding.
- Audience interventions create mismatched contextual configurations.
- The monitoring redesign requires independent replication.
- Receiver uncertainty monitoring assumes access to internal receiver probabilities.
- The proposed theoretical constructs require systematic comparison with existing literature.
- Independent execution of the archived notebook in a fresh computational environment remains pending.

## 9. Future Research

The subsequent NeuralScope research programme will investigate:

1. Generalisation to unseen object combinations.
2. Alternative communication architectures and channel constraints.
3. Context-conditioned monitoring robustness.
4. Latent indexicality.
5. Emergent neural sociolects.
6. Conversational repair mechanisms.
7. Extension to LLM-based multi-agent communication.

## 10. Conclusion

NeuralScope provides a controlled computational investigation of how recipient knowledge shapes emergent neural communication.

The results demonstrate robust audience-conditioned representational selectivity, context-dependent decodability, causal sensitivity to audience information and improved communication under high channel noise.

The monitoring experiments additionally reveal the importance of comparing complex interpretability approaches against simple uncertainty-based baselines.

By integrating sociolinguistic theory with computational experimentation, NeuralScope establishes an initial research framework for investigating context-sensitive inter-agent communication and its implications for AI oversight.

## 11. Reproducibility

The accompanying notebook, empirical results, figures, dependency information and experimental metadata are available in the NeuralScope repository.

Positive, null, and inconclusive findings are retained to support transparent scientific reporting.

## Research Status

Initial experiments completed. Fresh-seed replication completed for Experiment 01. Exploratory monitoring evaluation completed for Experiment 02. Further generalisation and independent validation remain necessary.

This report is an independent research working paper and has not undergone peer review.
