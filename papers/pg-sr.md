---
id: pg-sr
title: 'Prior-Guided Symbolic Regression: Towards Scientific Consistency in Equation Discovery'
authors:
- Jing Xiao
- Xinhai Chen
- Jiaming Peng
- Qinglin Wang
- Menghan Jia
- Zhiquan Lai
- Guangping Yu
- Dongsheng Li
- Tiejun Li
- Jie Liu
publication_year: null
venue: arXiv
status: preprint
paper_type: method
primary_category: priors
tags:
- executable-priors
- constraints
llm_roles:
- prior
- generator
arxiv: '2602.13021'
preprint_year: 2026
revised: '2026-02-16'
doi: null
paper_url: https://arxiv.org/abs/2602.13021
code_url: null
dataset_url: null
---

# Prior-Guided Symbolic Regression: Towards Scientific Consistency in Equation Discovery

## Overview

PG-SR turns proposed domain knowledge into executable checks during warm-up, evolution and refinement. Human review of the priors matters because a wrong constraint may remove the target.

## Evidence and interpretation

Appendix A assumes a compact input domain, bounded outputs and hypotheses, and bounded Lipschitz loss. Restricting a fixed class cannot increase its empirical Rademacher complexity. This does not promise strict improvement, protect against invalid priors or establish the truth of a selected law. Singular expressions require domain restrictions.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

1. **The Fundamental Challenge of the Spurious Equation Trap:** Existing symbolic regression methods often fall into the spurious equation trap, producing equations that fit observed data well but are inconsistent with fundamental scientific principles. This arises because the optimization objective is dominated by empirical risk minimization, lacking explicit constraints to encourage consistency with the supplied prior. Consequently, in scenarios with noisy data or data scarcity, spurious equations are more readily accepted, potentially increasing error under out-of-distribution conditions. As shown in Figure 1, a scientifically consistent candidate might be incorrectly rejected due to higher error from noise, while a structurally flawed spurious equation is accepted for perfectly fitting noisy data.

2. **Limitations of Existing Methods:** Search-based methods (e.g., GPlearn, PySR, DSR) can impose constraints through operator design and complexity heuristics, still allowing empirical risk minimization to dominate the search process. Transformer-based methods (e.g., NeSymReS, E2E, PhyE2E) rely on pre-training on synthetic data to induce an inductive bias towards scientific consistency as a constraint, but these constraints are tied to the training distribution and may be unreliable under distribution shift. LLM-based methods (e.g., LASR, LLM-SR, DrSR) use LLMs as agents to impose scientific consistency constraints, but the guidance is prompt-based and remains implicit, making them susceptible to hallucinations and leading to spurious equations. When empirical risk minimization dominates discovery, spurious equations can appear in early stages, be reused as context, and propagate these hallucinations across generations.

Constraining the class to $H_C=\{f\in H:C(f)=1\}$ may reduce the class complexity. Preserving the target requires that it pass the constraints.

### Illustrative example

For *E. coli*, growth inhibition at extreme pH might motivate an executable check. A domain expert should inspect the strain and range over which it is valid. Prior-annealed constraint evaluation (PACE) can tolerate a violation early and tighten the criterion later. A false prior can still bias the final population.

### Workflow

![pg-sr — Prior-Guided-SR](../images/Prior-Guided-SR.png)

*Source: [paper](https://arxiv.org/abs/2602.13021), Figure 2 (as numbered in the archived illustration).*

1. **Data-Driven Warm-Up Phase:** Analyzes dataset characteristics through statistical and structural analysis, guiding the LLM to generate equation skeletons aligned with system behavior. Parameters are optimized using L-BFGS-B. These candidates, regardless of whether they satisfy prior constraints, are retained to initialize the experience pool for subsequent evolution.
2. **Prior-Guided Evolution Phase:** Iteratively evolves equations in parallel islands. A two-level sampling strategy selects skeleton examples and insights from the experience pool. These, combined with the problem description, form LLM prompts to generate new candidates. After parameter optimization, candidates are scored using the prior constraint checker and the PACE mechanism. The experience pool is updated to sustain evolution.
3. **Residual-Enhanced Refinement Phase:** Periodically refines the best candidate from each island. This involves residual vector analysis and reference candidate retrieval to construct LLM prompts for improving the equation structure. A reflection mechanism is triggered, summarizing successful or failed experiences as insights, which are stored in the insight pool to guide subsequent evolution.
4. **Prior Constraint Checker Construction:** Employs an LLM-assisted workflow. Domain knowledge is extracted from the problem description. A human expert, combined with statistical patterns from data analysis, validates candidate priors. The LLM then translates the validated priors into executable constraint programs, so that the proposed checks can be applied to candidates.

### Method details

The core of the PG-SR method is a three-stage pipeline (Warm-Up, Evolution, Refinement), integrated with a prior constraint checker and a prior-annealed constraint evaluation mechanism to encourage consistency with the supplied prior.

1. **Prior Constraint Checker and PACE Mechanism:** To mitigate the spurious equation trap, the paper introduces a prior constraint checker V, which explicitly encodes domain priors as executable constraint programs. Since directly constructing these constraints is challenging, an LLM-assisted workflow is employed: first, domain knowledge is extracted from the problem description; then, a human expert, combined with statistical patterns from data analysis, filters candidate priors; finally, the LLM translates the validated priors into executable programs. For example, when modeling *E. coli* growth kinetics, the constraints follow biological principles rather than the ground-truth equation. Concurrently, a prior-annealed constraint evaluation mechanism is proposed. It implements a weight term w(·) via a contraction-shift transformation, allowing candidate equations to temporarily violate constraints early on, with enforcement gradually tightening as evolution progresses. Specifically, for a constraint-violating candidate, the score is transformed using ϕ(t) = (B^t - 1)/(B - 1), σ(t) = [1 - η·ϕ(t)]+, δ(t) = α·ϕ(t), where t is the ratio of the current number of sampled candidates to the total number of candidates. This balances exploration and exploitation, preventing premature restriction of the search space.

2. **Data-Driven Warm-Up Phase:** This phase analyzes the dataset through statistical and structural analysis (e.g., sampling points, variable ranges, correlations, non-linear contributions) to extract key data features. These features guide the LLM to generate equation skeletons aligned with system behavior. Skeletons are optimized using L-BFGS-B to minimize MSE. All candidates, regardless of whether they satisfy prior constraints, are retained. If no skeleton satisfies the constraints, a repair procedure is triggered. Finally, candidates are cyclically assigned to islands to ensure uniform distribution, providing a diverse initial pool for the evolution phase. This addresses the issue of poor initialization affecting subsequent generation in traditional methods.

3. **Prior-Guided Evolution Phase:** Equations are iteratively evolved in parallel islands. A two-level sampling strategy selects skeleton examples and insights from the experience pool. First, an island is randomly selected. Then, a cluster is sampled based on PACE scores via a softmax distribution. Within a cluster, skeletons are sampled based on length preference (if the cluster contains valid skeletons, sampling is restricted to them). The prompt combines the problem description, example skeletons from the equation pool, and insights from the insight pool to guide the LLM in generating better candidates. After parsing the generated equation, parameters are optimized using L-BFGS-B to minimize MSE. A random retry mechanism verifies prior constraints (failure triggers re-initialization and optimization up to 10 times). Candidates are scored using SMSE and added to the experience pool. Evolution continues until the maximum number of iterations is reached. This ensures continuous evolution towards scientific consistency and numerical accuracy.

4. **Residual-Enhanced Refinement and Reflection Mechanism:** The best candidate from each island is periodically refined. This involves residual vector analysis (using NMSE, bias, skewness, kurtosis, SHAP values, and decision-tree-based high-error region analysis) to identify deficient variables and feature subspaces. To provide structural guidance, reference candidates whose error profiles align with the current residuals are retrieved from the experience pool (measured by cosine similarity). For each top reference candidate, the system retrieves relevant information from the insight pool to construct an LLM prompt (if a refinement history exists, it includes the original equation, the improved equation, and a natural language explanation of the structural modification; otherwise, only the original equation is provided). A reflection mechanism is triggered after each refinement: successful experiences are summarized when performance improves; otherwise, failure cases are analyzed. The resulting insights are added to the insight pool to guide skeleton evolution within the same island. Successful experiences can be retrieved by other islands in subsequent refinements based on residual vector similarity. This enhances the robustness and interpretability of the equations.

### Further details

The paper evaluates multiple domain datasets (e.g., biology, materials science, chemistry, physics) and provides detailed ablation studies and sensitivity analyses, showing PG-SR's robustness to prior quality and LLM backbone models.

The method section mentions using logically partitioned islands to manage candidate equations for maintaining diversity, drawing on the island model from genetic programming, which helps prevent premature convergence.

The appendix provides detailed examples of prior constraints, the mathematical derivation of the PACE mechanism, and prompt templates, enhancing the reproducibility and transparency of the method.

### Related work

The paper categorizes existing symbolic regression methods into search-based (e.g., GPlearn, PySR, DSR), Transformer-based (e.g., NeSymReS, E2E, PhyE2E), and LLM-based (e.g., LASR, LLM-SR, DrSR) types, pointing out their limitations in incorporating prior knowledge, which provides the background for the innovation of PG-SR.

### Limitations and open questions

Limitations of PG-SR include its reliance on human experts for prior validation, which can increase practical application costs. The construction process for prior constraints is still partially automated and may be affected by LLM hallucinations. Future work could explore more automated prior extraction methods, extend the framework to higher-dimensional or more complex systems, and investigate dynamically adjusting PACE parameters to suit different problems.

### Research directions

How sensitive is annealing to a partially incorrect prior? Inject a known error into one constraint and record when the target disappears from the population.
