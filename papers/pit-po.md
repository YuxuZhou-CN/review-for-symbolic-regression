---
id: pit-po
title: LLM-Based Scientific Equation Discovery via Physics-Informed Token-Regularized Policy Optimization
authors:
- Boxiao Wang
- Kai Li
- Tianyi Liu
- Chen Li
- Junzhe Wang
- Yifan Zhang
- Jian Cheng
publication_year: 2026
venue: KDD
status: conference
paper_type: method
primary_category: search
tags:
- reinforcement-learning
- physics-informed
llm_roles:
- generator
arxiv: '2602.10576'
preprint_year: 2026
revised: '2026-11-26'
doi: 10.1145/3770855.3818869
paper_url: https://doi.org/10.1145/3770855.3818869
code_url: https://github.com/CAS-CLab/PiT-PO
dataset_url: null
---

# LLM-Based Scientific Equation Discovery via Physics-Informed Token-Regularized Policy Optimization

## Overview

PiT-PO updates an equation-generating policy using global feedback and token-level penalties informed by physics. A penalty on a token is not a symbolic proof about all expressions containing it.

## Evidence and interpretation

Theorem 3.1 in the manuscript assumes finite true support of size at most $M$, with $A\leq |a_j|\leq B$ on that support. Its sufficient exclusion test compares a fitted coefficient with a bound incorporating internal and external interference. A small coefficient alone does not satisfy the theorem.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

1. Static Generation Limitations of Existing LLM-based Symbolic Regression Methods: The paper points out that current methods like LLM-SR and LaSR primarily treat large language models as static generators, relying on prompt-level verbal guidance to direct evolutionary search. This "frozen" paradigm ignores the opportunity to adapt and enhance the generation capability of the LLM itself based on evaluation signals, preventing the model from internalizing feedback and adjusting generation strategies for specific problems. This leads to inefficient search and difficulty in dynamically integrating domain knowledge.

2. Lack of Physical Relevance and Scientific Validity: Existing methods typically operate in a physics-agnostic manner, prioritizing syntactic correctness over physical validity. Without strict constraints, LLMs often generate equations that numerically fit data but violate fundamental physical principles, making them prone to overfitting and unusable in practice. For example, in turbulence modeling, this can produce non-physical stress predictions or violate boundary conditions.

3. Coarse-Grained Rewards and Redundant Structure Issues: Reinforcement learning-based methods like GRPO assign a uniform scalar reward to the entire generated sequence. This coarse-grained treatment treats effective terms and redundant terms indiscriminately. This limits the model's ability to distinguish mathematically redundant structures, leading to search spaces containing unnecessarily complex terms and hindering the goal of discovering concise, interpretable equations. The paper addresses this limitation by introducing fine-grained token-level regularization.

### Illustrative example

For periodic hill flow, compare a predicted Reynolds stress with the simulation reference and check near-wall behavior separately. A realizability test concerns positive **semidefiniteness** of the full velocity covariance, not strict positivity of every eigenvalue of its anisotropic part. Boundary behavior, asymptotic scaling and energy balance supply different checks. A reward evaluated on sampled points is not a certificate throughout the flow.

### Workflow

![pit-po — PiT-PO](../images/PiT-PO.png)

*Source: [paper](https://arxiv.org/abs/2602.10576), Figure 1 (as numbered in the archived illustration).*

1. Island-based Exploration: Uses a multi-island topology to maintain independent experience buffers. Each island constructs prompts based on context rules and samples a set of equations. Dual-constraint evaluation generates rewards and token penalties, thereby maintaining search diversity and preventing premature convergence.
2. LLM Evolution during Search: Aggregates trajectory data from all islands, performs policy optimization using the PiT-PO update mechanism, reduces the probability of generating mathematically redundant tokens and physically inconsistent structures by minimizing a loss function, and uses low-rank adaptation to ensure computational efficiency.
3. Hierarchical Selection and Population Management: Applies a survival-of-the-fittest mechanism to update local buffers, retaining only high-performance candidate equations, while periodically resetting underperforming islands and injecting high-fitness seeds to escape local optima and maintain population quality.
4. Closed-Loop Reinforcement Cycle: The three stages above form a mutually reinforcing cycle. Island exploration maintains diversity, policy updates consolidate discoveries into model weights, progressively transforming the large language model into a domain-specialized scientific discovery engine.

### Method details

1. Dual-Constraint Learning Signal System: The core of the PiT-PO framework is a reward system driven by physical and theoretical constraints. Physical constraints are divided into two levels: general-level constraints (e.g., dimensional homogeneity and differentiability) test selected physical requirements; domain-specific constraints (e.g., realizability, boundary condition consistency, asymptotic scaling, and energy consistency in turbulence modeling) inject expert knowledge as inductive biases. Theoretical constraints are based on the support exclusion theorem, which gives a conditional test for excluding terms (i.e., terms not in the true support set) by analyzing fitted coefficient magnitudes and converts them into token-level penalties. This suppresses redundant structures by penalizing terms with smaller coefficients, formulated as a logarithmic-scale penalty to impose stronger penalties on smaller coefficients. The dual constraints jointly guide the search towards scientifically valid and structurally concise equations.

2. Token-Aware Policy Update Mechanism: PiT-PO improves the coarse-grained advantage estimation of standard GRPO, achieving fine-grained learning from sequence-level scoring to token-level credit assignment. The global reward combines fitting accuracy (using normalized log mean squared error), complexity penalty (based on abstract syntax tree node count), and gated physics penalty (activating physical constraints only after a candidate equation reaches a baseline fitting accuracy threshold to allow early free exploration). Token-aware advantage synthesizes the global reward with token-level penalties, where the global part normalizes group statistics to reinforce multi-objective criteria, and the local part specifically penalizes redundant tokens. This creates a dual-pressure optimization landscape: the global reward guides the policy towards physically consistent and accurate equations, while the local penalty discourages selected terms. The outcome depends on coefficient scaling and correlations among terms.

3. Overall Training Procedure and Algorithm Implementation: The framework orchestrates a closed-loop evolutionary reinforcement learning cycle comprising three stages: island-based exploration uses a multi-island topology to maintain independent buffers, enforcing search diversity; LLM evolution during search aggregates trajectory data, performs policy optimization using PiT-PO updates, and ensures computational efficiency via low-rank adaptation; hierarchical selection applies a survival-of-the-fittest mechanism to update the population and reset underperforming islands. Algorithm 1 details this procedure, including prompt construction, dual-constraint evaluation, and policy update steps. This cycle establishes a mutually reinforcing mechanism where exploration maintains diversity, policy updates consolidate discoveries into model weights, progressively transforming the large language model into a domain-specialized scientific discovery engine, effectively addressing the limitations of static generation and physics agnosticism.

### Further details

Tables 1 and 2 cover the LLM-SR suite and LLM-SRBench, respectively. Table 2 uses Llama-3.1-8B-Instruct. Compare symbolic accuracy, thresholded accuracy and NMSE column by column rather than combining them into a single ranking.

The paper also validates the robustness of the framework on resource-constrained small models, such as using a quantized Llama-8B, indicating its feasibility for practical deployment.

The appendix provides detailed proofs of the support exclusion theorem and additional experimental analyses, enhancing the theoretical rigor and empirical reliability of the method.

### Related work

The paper is directly related to LLM-based symbolic regression methods like LLM-SR and LaSR, which use large language models as static generators. Simultaneously, it draws on the GRPO reinforcement learning algorithm but improves it with a token-aware mechanism. Furthermore, it compares with genetic programming methods like PySR and neural network methods like uDSR, highlighting the advantages of adaptive generation.

### Limitations and open questions

Limitations of the paper include potentially high computational cost, as in-search fine-tuning requires additional training iterations; the support exclusion theorem relies on assumptions about coefficient bounds, which may be difficult to estimate precisely in practice; the framework primarily focuses on physical constraints, and future work could extend to specific constraints in other domains like biology or chemistry. Future work may include further optimizing computational efficiency, exploring the integration of broader theoretical constraints, and applying the method to more real-world scientific discovery problems.

### Research directions

Compare adapting the language model with keeping it fixed and reranking proposals using the same physical constraints. Count update time as well as sampling cost.
