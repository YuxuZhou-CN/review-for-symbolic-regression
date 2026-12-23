---
id: strusr
title: 'StruSR: Structure-Aware Symbolic Regression with Physics-Informed Taylor Guidance'
authors:
- Yunpeng Gong
- Sihan Lan
- Can Yang
- Kunpeng Xu
- Min Jiang
publication_year: null
venue: arXiv
status: preprint
paper_type: method
primary_category: structured
tags:
- partial-differential-equations
- taylor-expansion
llm_roles: []
arxiv: '2510.06635'
preprint_year: 2025
revised: null
doi: null
paper_url: https://arxiv.org/abs/2510.06635
code_url: null
dataset_url: null
---

# StruSR: Structure-Aware Symbolic Regression with Physics-Informed Taylor Guidance

## Overview

StruSR uses local Taylor information from a fitted physics-informed neural network to guide expression evolution for PDEs. Subtree masking estimates contributions to structural and physical criteria.

## Evidence and interpretation

Derivative errors in the surrogate can bias the search. Compare the symbolic law against held-out physical observations, not only against the network that supplied the guidance.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

1. Traditional symbolic regression methods lack structure-awareness: Existing genetic programming-based symbolic regression methods (e.g., Eureqa, GPTree) primarily focus on data fitting accuracy, often neglecting whether the generated expressions align with the underlying physical structure. In PDE discovery tasks, expressions must satisfy physical constraints and exhibit meaningful derivative behavior, but traditional methods lack mechanisms to incorporate such structural priors, potentially leading to physically unreasonable or overly complex expressions.

2. Existing methods combining neural networks fail to effectively utilize structural information: Although recent works attempt to integrate gradient optimization with neural guidance (e.g., RAG-SR, NetGP), they remain within a "structure-blind" search paradigm and fail to effectively incorporate physical constraints. Meanwhile, methods like PINNs can embed physical consistency, but their output is a non-symbolic black-box approximation, unable to directly provide interpretable symbolic expressions or reusable structural information.

3. Limitations of structure-guided methods: Representative methods like TaylorGP extract local structural properties via Taylor expansions to guide symbolic regression, but they lack dynamic attribution mechanisms and global consistency modeling capabilities, and are not applicable to PDE settings based solely on equation constraints. These methods cannot extract globally consistent structural priors from numerical solvers like PINNs, limiting their application in modeling complex physical systems.

### Illustrative example

For a two-dimensional Poisson problem, a PINN can supply local Taylor coefficients at several anchors. Mask a sine subtree and compare changes in both the coefficient mismatch and PDE residual. An improvement in one need not improve the other. High-order coefficients can be unstable, so repeat the comparison across anchors and check the boundary conditions independently.

### Workflow

![strusr — StruSR](../images/StruSR.png)

*Source: [paper](https://arxiv.org/abs/2510.06635), Figure 1 (as numbered in the archived illustration).*

1. PINN Training and Taylor Expansion Extraction: First, a physics-informed neural network is trained to approximate the solution of the PDE. Then, local Taylor expansion coefficients of this PINN are extracted at multiple anchor points. These coefficients serve as structural priors to guide the subsequent symbolic search.
2. Population Initialization and Loss Calculation: A random population of symbolic expressions is initialized. For each candidate expression, the physical residual loss and the Taylor structural loss are calculated separately and combined into a hybrid fitness function to evaluate overall performance.
3. Subtree Sensitivity Evaluation: For each subtree within an expression, variants are constructed via mask operations. The changes in structural loss and physical residual before and after masking are calculated, yielding a dual sensitivity score for each subtree that quantifies its contribution to structural and physical consistency.
4. Sensitivity-Guided Genetic Operations: In the crossover operation, a probability distribution is constructed based on the sensitivity scores, preferentially selecting low-sensitivity subtrees for exchange to protect critical structures. In the mutation operation, subtrees are similarly sampled from this distribution and randomly replaced with subtrees from the symbol library, balancing exploration and exploitation.
5. Population Update and Iteration: Parent individuals are selected based on the hybrid fitness function. Crossover and mutation operations generate offspring, updating the population. This process is repeated until termination conditions are met, and the symbolic expression with the best fitness is output.

### Method details

1. PINN-Driven Structural Prior Extraction: The core innovation of StruSR lies in using a trained physics-informed neural network as a structural information extractor, rather than a direct solver. By minimizing the differential operator residual over the entire domain, the PINN embeds physical consistency into the learned parameter space. Although the analytical solution is hidden within the black-box network, its local structure is accessible via automatic differentiation. Specifically, at a selected reference point x0, the K-th order Taylor expansion (default K=5) of the PINN model is extracted, in the form T(u)(x;x0)=Σ_{k=0}^K [u^{(k)}(x0)/k!] (x-x0)^k. These expansion coefficients encode the derivative behavior of the target differential equation in the local region, collectively providing a structurally consistent and physically grounded reference for guiding symbolic expression discovery.

2. Dual-Sensitivity Attribution and Hybrid Fitness Function: To evaluate the quality of candidate symbolic expressions, StruSR introduces two key loss functions: the physical residual loss L_phys and the structural loss L_Taylor. L_phys quantifies the mean squared residual of the expression when substituted into the target differential operator N[·] over all collocation points; L_Taylor measures the squared difference between the expression's Taylor coefficients and those of the PINN expansion. These are combined via the hybrid fitness function F(f)=L_phys(f)+λ·L_Taylor(f) to jointly optimize physical consistency and structural alignment. More importantly, through the mask attribution mechanism, for each subtree s_j, a structural sensitivity Δ_struct_j and a residual sensitivity Δ_res_j are calculated, reflecting the change in structural loss and physical residual, respectively, after masking that subtree. The weighted sum Δ_total_j = β·Δ_res_j + (1-β)·Δ_struct_j provides a comprehensive importance score for the subtree, where β controls the trade-off between residual accuracy and structural fidelity.

3. Sensitivity-Guided Genetic Programming Operations: Based on the subtree sensitivity scores, StruSR implements fine-grained evolutionary control. In the crossover operation, a softmax distribution based on Δ_total_j is used to assign selection probabilities to subtrees in each parent, preferentially selecting low-sensitivity subtrees for exchange. This reduces the risk of disrupting critical structures while maintaining exploration. In the mutation operation, subtrees are similarly sampled from this distribution and replaced with a random subtree from the symbol library with probability p_mut, ensuring that mutations primarily occur in non-critical parts, thereby protecting structurally important components. This strategy shifts the search guidance from the expression level to the structure level, improving convergence speed and the interpretability of generated expressions. The entire process iterates through population updates, ultimately outputting a symbolic expression that excels in both physical and structural dimensions.

### Further details

The experimental section provides a comprehensive evaluation on eight PDE benchmarks, including one-dimensional, two-dimensional, and three-dimensional problems, covering various types such as advection, diffusion, Poisson, heat conduction, and wave equations, enhancing the generality of the results.

The paper provides detailed algorithm pseudocode and a framework schematic diagram, making the method flow clearer and more reproducible.

In the structural matching analysis, the closeness of the discovered symbolic expressions to the true analytical solutions in form is demonstrated, intuitively showcasing the method's advantage in improving interpretability.

### Related work

Related to TaylorGP, but StruSR uses PINNs rather than raw data to extract Taylor expansions and introduces a dynamic attribution mechanism. It belongs to the same category of neural-guided symbolic regression methods as RAG-SR and NetGP, but StruSR emphasizes structural priors rather than mere search efficiency. Unlike methods like PISN that embed symbolic branches, StruSR maintains an independent symbolic search process.

### Limitations and open questions

The method relies on the training quality of the PINN; if the PINN fails to adequately capture the physical structure, the extracted Taylor priors may mislead the symbolic search. The computational cost is relatively high, requiring simultaneous training of the PINN and performing symbolic evolution. Currently, it primarily handles PDEs with known differential operator forms; future work could extend to operator-unknown or more complex physical systems. The hyperparameters in the attribution mechanism (e.g., β) require tuning, and future research could explore adaptive strategies.

### Research directions

Compare sensitivity-guided subtree protection with random protection. Does the preference for locally accurate derivatives survive changes to the surrogate and the collocation grid?
