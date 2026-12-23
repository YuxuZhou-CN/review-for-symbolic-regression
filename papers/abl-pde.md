---
id: abl-pde
title: Discovering Symbolic Partial Differential Equation by Abductive Learning
authors:
- En-Hao Gao
- Cunjing Ge
- Yuan Jiang
- Zhi-Hua Zhou
publication_year: 2025
venue: NeurIPS
status: conference
paper_type: method
primary_category: structured
tags:
- partial-differential-equations
- abductive-learning
llm_roles: []
arxiv: null
preprint_year: null
revised: null
doi: null
paper_url: https://proceedings.neurips.cc/paper_files/paper/2025/hash/52ec5b595a8cf66afee8cfae352b3c5c-Abstract-Conference.html
code_url: https://github.com/AbductiveLearning/ABL-PDE
dataset_url: https://github.com/AbductiveLearning/ABL-PDE/tree/main/data
---

# Discovering Symbolic Partial Differential Equation by Abductive Learning

## Overview

ABL-PDE uses abductive reasoning and logical knowledge to construct candidate PDE terms while accounting for noisy measurements. The target is a differential operator rather than a static predictor.

## Evidence and interpretation

A selected subset of terms may depend on sampling density and the derivative estimator. Distinguish a result about a selection criterion from a guarantee of recovering the full PDE.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

1. The balancing challenge of candidate library construction: PDE discovery requires a trade-off between expressiveness and compactness. Existing methods either use simple libraries limiting expressiveness (e.g., predefined polynomial libraries of SINDy, PDE-FIND), making it difficult to handle complex structures like fractions; or emphasize expressiveness using redundant libraries (e.g., methods based on evolutionary algorithms), generating many invalid terms, leading to hypothesis space explosion and optimization difficulties.

2. Noise sensitivity in evaluating expression values: When estimating derivatives or integrals based on discrete measurements, insufficient data or noise impacts accuracy. Existing methods employ techniques like ensemble learning and weak formulations but rarely utilize discovered physical information to enhance the differentiator's capability, limiting noise robustness.

3. Inherent limitations of synchronous and asynchronous methods: Synchronous methods (e.g., DL-PDE++) rely on predefined libraries, ensuring term uniqueness but potentially lacking expressiveness and struggling to distinguish noise from small-coefficient terms. Asynchronous methods (e.g., evolutionary algorithm-based) support flexible representation but have high computational cost, many redundant terms, and insufficient theoretical guarantees (although evolutionary algorithms have seen theoretical progress recently). ABL-PDE addresses these shortcomings through the FOL knowledge base and consistency optimization.

### Illustrative example

In a two-dimensional incompressible flow, $\partial_x u+\partial_y v=0$ lets a rule replace $\partial_y v$ by $-\partial_x u$. Doing so removes a redundant candidate for a Navier–Stokes model. It is not justified in a general compressible flow. Keep this modeling assumption separate from the syntactic ordering rules used during enumeration.

### Workflow

![abl-pde — ABL-PDE](../images/ABL-PDE.png)

*Source: [paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/52ec5b595a8cf66afee8cfae352b3c5c-Abstract-Conference.html), Figure 2 (as numbered in the archived illustration).*

1. Neural Network Pre-training: Use initial data to train a neural network to fit the physical field, computing derivatives via automatic differentiation. No physical information is available at this stage.
2. Abductive Expansion of Candidate Library: Based on the current number of operators as observations, generate canonical form expression terms through abductive reasoning of the first-order logic knowledge base, progressively expanding the hypothesis space.
3. Term Value Conversion and Monotone Subset Selection: Convert symbolic terms into numerical values, run the MSS algorithm for a quick coarse selection followed by fine search, find the minimum residual term set under a given marginal threshold, and identify terms with non-zero coefficients.
4. Finite Element Training and Joint Optimization: Based on Galerkin projection, project the physical residual onto the FEM basis function space, jointly optimize neural network parameters and coefficient vectors to maximize the consistency measure.
5. Iterative Convergence: Repeat MSS and FEMTrain until the discovered equation stabilizes and coefficients converge, forming a bidirectional enhancement loop between the knowledge base and the learning module.

### Method details

The ABL-PDE method integrates neural network learning and logical reasoning modules within the abductive learning framework, achieving bidirectional enhancement through consistency optimization. The core process includes three parts: knowledge base construction, monotone subset selection, and finite element training.

1. Logical Knowledge Base Design and Canonical Form Term Generation: The knowledge base is implemented as an abductive logic program (P, A, IC). The background knowledge P is based on canonical form rules from Definition 2, recursively generating terms like `⟨cfterm⟩::=⟨div⟩|⟨mul⟩|⟨add⟩`, reducing redundancy under these syntactic rules (e.g., `∂t(u×v)` expanded as a linear combination of `∂tu×v + u×∂tv`). The abducible predicates A are designed simply. Integrity constraints IC include general constraints (C1-C3) and domain constraints (C4-C6). For example, C1 enforces a unique addition order, and C6 uses the continuity equation to eliminate redundant terms (e.g., replacing `vy` with `-ux` in Navier-Stokes). The representation result concerns the paper’s expression language and rewriting rules, not arbitrary functions.

2. Monotone Subset Selection Algorithm and Marginal Control: The MSS algorithm selects candidate terms in two stages. The first stage uses the POSS algorithm for a coarse selection of a sub-library under an initial sparsity level. The second stage uses binary search to find the minimum term set size satisfying a marginal threshold. The margin is defined as the relative difference between the subset residual and the full library residual. The k-level marginal measure assesses the adequacy of a k-term model. For fixed $F$ and $1\le k_1<k_2\le |F|$, the non-increasing property $\mathrm{LevelMargin}_F(k_1)\ge\mathrm{LevelMargin}_F(k_2)$ (Theorem 2) supports adaptive term number control. This process transforms the combinatorial subset selection problem into an efficient approximate solution.

3. Finite Element Training and Consistency Optimization Integration: The consistency measure combines the physical residual `Res` and the data fitting error `MSE`. FEMTrain goes beyond pointwise configuration, using Galerkin projection to project the residual onto the FEM basis function space, constructing the mass matrix `M`. The objective function is `∥M(∂tNNθ - Σξi·f(i))∥²`, enhancing training stability and hyperparameter robustness. The overall optimization alternates between MSS and FEMTrain until the equation stabilizes, forming a closed loop where the knowledge base guides term generation, the neural network provides derivative estimates, and consistency optimization bridges the two.

### Further details

The experimental design is comprehensive, covering 1D PDEs, PDE systems, and 2D systems, with noise levels from 0-10%, using public datasets. The code is open-source, promoting reproducibility. The appendix includes detailed theoretical proofs, algorithm details, and constraint examples, enhancing method transparency.

### Related work

Compared to synchronous methods (e.g., SINDy, PDE-FIND, DL-PDE++) and asynchronous methods (e.g., evolutionary algorithm-based), ABL-PDE absorbs the sparse regression efficiency of the former and the representational flexibility of the latter, surpassing their limitations through the knowledge base and consistency optimization. Weak SINDy uses weak formulations to improve noise robustness; ABL-PDE further introduces physical information feedback to enhance the differentiator.

### Limitations and open questions

The computational cost of the method is still relatively high, especially the binary search in MSS and the iterative FEMTrain, which can be time-consuming. The knowledge base design relies on domain experts to define constraints (e.g., C4-C6), and the degree of automation could be improved. Experiments are limited to classical PDEs; future work could extend to higher-dimensional, more complex systems. Theoretical analysis focuses on expressiveness and marginal properties; practical convergence guarantees require further investigation.

### Research directions

Can a provisional PDE improve derivative estimates without reinforcing an incorrect term? Hold out independent measurements before feeding the inferred equation back into training.
