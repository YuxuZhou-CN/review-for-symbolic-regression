---
id: pse
title: Discovering physical laws with parallel symbolic enumeration
authors:
- Kai Ruan
- Yilong Xu
- Ze-Feng Gao
- Yang Liu
- Yike Guo
- Ji-Rong Wen
- Hao Sun
publication_year: 2025
venue: Nature Computational Science
status: journal
paper_type: method
primary_category: search
tags:
- enumeration
- parallel-computing
llm_roles: []
arxiv: '2407.04405'
preprint_year: 2024
revised: '2025-09-11'
doi: 10.1038/s43588-025-00904-8
paper_url: https://doi.org/10.1038/s43588-025-00904-8
code_url: https://github.com/intell-sci-comput/PSE
dataset_url: null
---

# Discovering physical laws with parallel symbolic enumeration

## Overview

Parallel symbolic enumeration evaluates many candidates in parallel using symbolic network layers. The practical search space still depends on the base inputs, operators and depth.

## Evidence and interpretation

The journal's reported improvement of up to 99% in recovery accuracy is an extremal comparison, not a universal recovery rate. The duplicate-removal mask in Figure 1e filters redundant subexpressions before the final layer, not all equivalent functions. Runtime comparisons also depend on hardware, batching and memory.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

1. Computational Efficiency Bottleneck: Symbolic regression can involve a vast and complex search space. Existing methods (e.g., genetic programming, sparse regression, deep learning, and Monte Carlo tree search) typically evaluate each candidate expression independently, leading to redundant computation of common subtrees and significant computational waste. For example, traditional methods cannot reuse intermediate results when evaluating expressions containing the same subtree, making the evaluation process inefficient and limiting the ability to handle high-dimensional and complex problems.

2. Method Dependence and Limitations: Existing work often relies on specific optimization strategies or assumptions, making them prone to local optima or spurious results. Genetic programming is sensitive to hyperparameters and computationally expensive; sparse regression methods depend on a predefined library of candidate functions, making it difficult to express complex mathematical formulas and failing to maintain sparsity when the library is too large; deep learning methods are based on empirical weight pruning, sensitive to user-defined thresholds, and may fail to produce concise equations under noisy and scarce data; Monte Carlo tree search maps each node to a unique expression, limiting the ability to quickly recover accurate symbolic representations.

3. Lack of Parallelism and Reuse Mechanisms: Although some works consider caching evaluated expressions to avoid recomputation, they do not reuse these results as subtree values for evaluating deeper expressions. Consequently, most methods either rely on metaheuristic search strategies, narrow the search space based on specific assumptions, or combine pre-trained models to discover relatively complex expressions, making the algorithms prone to local optima. Therefore, improving the efficiency of candidate expression evaluation is crucial for designing new algorithms that rely less on specific optimization methods within an explicit enumeration budget.

### Illustrative example

For dimensionless inputs, $\sin(x_1+x_2)$ and $\exp(x_1+x_2)$ can share the same vector of sums. A symbolic layer computes the sum once and forwards it to two operators. The number of stored intermediate vectors can still grow quickly with depth.

### Workflow

![pse — discover_phy_law_parallel_SR](../images/discover_phy_law_parallel_SR.png)

*Source: [paper](https://doi.org/10.1038/s43588-025-00904-8), Figure 1 (as numbered in the archived illustration).*

1. Token Generation: A token generator (e.g., genetic programming or Monte Carlo tree search) generates a set of promising base expressions (tokens) from the initial set of variables and operators, serving as input to PSRN. The goal is to explore the expression space and generate complex sub-expression candidates.
2. Parallel Expression Evaluation: The generated token set is fed into PSRN. PSRN performs large-scale parallel forward computation on the GPU through stacked symbolic layers, automatically identifying and reusing common subtree values to efficiently evaluate millions to hundreds of millions of candidate expressions. The goal is to efficiently compute the error for all possible combinations.
3. Optimal Expression Selection: Based on the computed mean squared error, the expression with the minimum error or the top-k best expressions are selected from the PSRN output, and their coefficients are fine-tuned using the least squares method. The goal is to identify the symbolic expression that best fits the data.
4. Reward Calculation and Feedback: A reward is calculated based on the accuracy and complexity of the selected expressions and fed back to the token generator to update its generation strategy. The goal is to guide the search towards better expressions, forming an iterative improvement loop.
5. Pareto Front Update: Newly discovered expressions are compared with the existing Pareto front, the set of non-dominated solutions is updated, and the final results are reported. The goal is to maintain a set of optimal expressions that balance accuracy and simplicity.

### Method details

1. Core Component: Parallel Symbolic Regression Network (PSRN)
PSRN is the core search engine of the PSE model, designed to efficiently evaluate candidate expressions through parallel computation and common subtree reuse. It consists of multiple stacked symbolic layers, each containing three types of mathematical operators: unary operators (e.g., sin, exp), binary square operators (non-commutative operators like subtraction and division), and binary trigonometric operators (commutative operators or low-memory variants of non-commutative operators like addition and multiplication). The symbolic layer transforms the computation results of shallow expression trees into deeper results. From the perspective of avoiding redundant computation, these results are reused by higher-level expression trees; from the perspective of parallel computation, the symbolic layer leverages the GPU to compute common subtree values in parallel, improving overall speed. The input to PSRN is a set of base expressions (e.g., original variables, constants, or complex tokens generated by the token generator), and the output is the values of all generated candidate expressions, used to compute the mean squared error and select the optimal expression.

2. Workflow and Innovative Mechanism
The workflow of PSRN includes four steps: forward propagation, loss calculation, optimal position selection, and recursive symbolic derivation. In forward propagation, input data and the base expression set are fed into PSRN. The symbolic layer quickly computes a large number of different subtree values layer by layer based on the specified operator categories. The key innovation lies in common subtree identification: shared subtrees in expression trees (e.g., x1 + x2 in sin(x1 + x2) and exp(x1 + x2)) are automatically captured, their values are computed only once and reused for all related expressions, avoiding redundant computation. Additionally, PSRN designs a Duplicate Removal Mask (DR Mask) to mask symbolically equivalent subtree expressions in the output tensor of the symbolic layer, reducing GPU memory usage. After loss calculation, the symbolic form of the optimal expression is recursively derived using pre-generated offset tensors, and coefficients are fine-tuned using the least squares method.

3. Iterative Framework Integrating Token Generator
To discover more complex and deeply nested expressions, PSRN is integrated with a token generator (e.g., genetic programming, Monte Carlo tree search, or random generation) to form an iterative search loop. In each iteration, the token generator first generates a set of promising base expressions (tokens) from the initial operator set and variables. PSRN then uses these tokens as input for large-scale parallel enumeration, evaluating millions of candidate expressions and identifying the top-k best-fitting expressions. A reward is calculated based on the accuracy and complexity of these expressions and fed back to the token generator to update its generation strategy. This synergy allows PSE to progressively build and optimize complex equations that a single PSRN run cannot achieve. In the experimental configuration, PSRN uses a 5-input or 6-input setup, with an operator set including basic arithmetic and functions, adapted to different problem complexities and GPU memory constraints.

### Further details

1. Experimental Validation: The paper tested on over 200 synthetic and experimental problem sets, showing that PSE improves recovery accuracy by up to 99% and reduces runtime by an order of magnitude compared to comparison baselines, demonstrating its broad applicability and efficiency.

2. Ablation Study: The paper compared different token generator strategies (genetic programming, Monte Carlo tree search, and random generation), finding that the genetic programming-based generator is the most effective, providing configuration references for practical applications.

3. Memory Optimization: Through the design of the Duplicate Removal Mask (DR Mask) and semi-commutative operator sets (e.g., SemiSub and SemiDiv), PSRN reduces GPU memory usage while maintaining expressiveness, enabling it to handle larger-scale symbolic regression tasks.

### Related work

This paper is related to existing symbolic regression methods such as genetic programming, sparse regression, deep learning, and Monte Carlo tree search, pointing out their shortcomings in computational efficiency and redundant computation. PSE improves upon these methods through parallelism and reuse mechanisms.

### Limitations and open questions

The paper does not explicitly discuss limitations, but based on the method description, potential shortcomings may include: PSRN's dependence on GPU memory may limit its application in resource-constrained environments; the choice of operator set and input slots needs adjustment based on the problem, potentially increasing tuning complexity; the performance of the token generator may be affected by hyperparameters. Future work could explore more efficient token generation strategies, extend to higher-dimensional problems, or incorporate domain knowledge to further enhance discovery capabilities.

### Research directions

Measure peak memory, throughput and distinct expressions evaluated as depth grows. Separate gains from parallel hardware and from sharing repeated subexpressions.
