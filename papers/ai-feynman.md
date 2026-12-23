---
id: ai-feynman
title: 'AI Feynman: A physics-inspired method for symbolic regression'
authors:
- Silviu-Marian Udrescu
- Max Tegmark
publication_year: 2020
venue: Science Advances
status: journal
paper_type: method
primary_category: priors
tags:
- symmetry
- dimensional-analysis
- recursion
llm_roles: []
arxiv: '1905.11481'
preprint_year: 2019
revised: '2020-04-15'
doi: 10.1126/sciadv.aay2631
paper_url: https://doi.org/10.1126/sciadv.aay2631
code_url: https://github.com/SJ001/AI-Feynman
dataset_url: null
---

# AI Feynman: A physics-inspired method for symbolic regression

## Overview

AI Feynman recursively simplifies the regression problem using physical and algebraic structure, including dimensional analysis, symmetry and separability tests.

## Evidence and interpretation

For gravitational force proportional to $m_1m_2/r^2$, restrict to $r>0$. A neural approximation can suggest separability; finite samples do not prove that the decomposition is exact.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

1. Symbolic regression faces the challenge of combinatorial explosion, as the number of symbolic strings grows exponentially with length, making traditional brute-force search infeasible for complex functions. For example, directly enumerating all possible expressions could take longer than the age of the universe, limiting the method's practicality.

2. Existing methods, such as genetic algorithms (e.g., Eureqa), while capable of directed search, struggle to effectively utilize simplifying properties common in physical equations (e.g., symmetry, separability). These methods typically rely on random mutation and selection, resulting in low search efficiency, especially in high-dimensional or complex functions where they are prone to local optima, leading to limited success rates.

3. Previous work lacked a systematic recursive decomposition strategy to transform complex problems into simpler subproblems. For example, traditional methods might directly process original variables, ignoring opportunities for dimensionality reduction through dimensional analysis or property detection, which increases search difficulty and reduces performance on physical benchmarks (e.g., public software could only solve 71% of Feynman equations).

### Illustrative example

For two point masses at positions $\mathbf r_1,\mathbf r_2$, the magnitude of the gravitational force is $Gm_1m_2/\|\mathbf r_1-\mathbf r_2\|^2$ at distinct positions. Simultaneous translation of the two positions leaves the difference unchanged. Dimensional reduction, tests for symmetry and multiplicative separability can suggest a smaller search over relative coordinates. An inverse transformation can then expose a polynomial in the separation.

### Workflow

![ai-feynman — AI-Feynman](../images/AI-Feynman.png)

*Source: [paper](https://doi.org/10.1126/sciadv.aay2631), Figure 1 (as numbered in the archived illustration).*

**Framework workflow description**:

1. Dimensional Analysis: Using physical unit matching principles, original variables are transformed into dimensionless variables, reducing problem dimensionality and simplifying subsequent search.
2. Polynomial Fitting: Attempts to fit data with low-order polynomials. If the error is below a threshold, it is solved directly, applicable to polynomial parts in many physical equations.
3. Neural Network Training and Property Detection: A neural network is trained as an interpolation function to detect properties such as symmetry (e.g., translation, scaling) and separability (additive or multiplicative). If found, new datasets are generated.
4. Recursive Decomposition: Problems with detected properties are decomposed into simpler subproblems, each of which is re-submitted to the complete algorithm flow for iterative solution.
5. Brute-Force Search and Transformations: On the simplified problem, brute-force search enumerates symbolic expressions, and additional transformations (e.g., logarithm, square) are applied to further aid solution.

### Method details

The core of the AI Feynman algorithm is a recursive multi-dimensional symbolic regression framework that combines neural network fitting with multiple physics-inspired heuristic techniques. The method flow includes several modules that sequentially attempt to exploit simplifying properties common in physical equations, such as units, low-order polynomials, compositionality, smoothness, symmetry, and separability.

1. Dimensional Analysis and Polynomial Fitting Module: First, the dimensional analysis module automates the handling of physical units by solving linear equations to transform variables into dimensionless forms, reducing the number of independent variables. For example, for the law of universal gravitation, it transforms 9 variables into 6 dimensionless variables. Next, the polynomial fitting module attempts to fit data with low-order polynomials (up to 4th degree) by solving linear equations to determine coefficients. If the root mean square error is below a threshold, it is solved directly. This applies to polynomial parts in many physical equations, such as the kinetic energy formula.

2. Neural Network Training and Property Detection Module: A six-layer fully connected neural network is trained as an interpolation function to evaluate function values at unsampled points. The network uses the softplus activation function and is trained on 100,000 data points to support subsequent property detection. Key detections include symmetry (e.g., translation, scaling) and separability (additive or multiplicative). For example, the algorithm tests whether a variable pair satisfies f(x1, x2) = f(x1+a, x2+a); if so, the two variables are replaced by their difference. For separability, a non-separability measure Δ_sep is computed; if below a threshold, the function is decomposed into two simpler subfunctions. These detections are based on neural network predictions, with thresholds set as multiples of the validation error to balance accuracy and robustness.

3. Recursive Decomposition and Brute-Force Search Module: When a simplifying property is detected, the algorithm generates new datasets (with fewer variables or after transformations) and recursively calls itself to solve the subproblems. For example, after discovering multiplicative separability, the problem is split into two single-variable functions processed separately. For the remaining part, a brute-force search module enumerates symbolic expressions, trying all valid strings in order of increasing length, using reverse Polish notation to avoid parentheses. The search uses three symbol subsets to balance expressiveness and complexity, and a description length criterion prevents overfitting. Additional transformations (e.g., logarithm, square) are applied to dependent and independent variables to further simplify expressions, such as squaring the distance formula to turn it into a polynomial. The entire process iterates until all subproblems are solved, and the final solution is combined and validated.

### Further details

The algorithm includes multiple tunable hyperparameters (e.g., error thresholds and neural network settings), which are optimized based on experiments and may affect performance on different datasets.

The authors created the Feynman Symbolic Regression Database (FSReD), containing datasets for 100 physical equations, providing a standard benchmark for symbolic regression research.

The method also performed well on 20 more complex "bonus" equations, demonstrating its generalization ability, but robustness to non-physical or noisy data was not explicitly discussed.

### Related work

It is related to genetic algorithms (e.g., Eureqa) and sparse regression methods and adds neural networks and a recursive decomposition strategy.

### Limitations and open questions

The algorithm relies on neural network fitting, which may detect incorrect properties in noisy data or high-dimensional complex functions, leading to recursive decomposition failure.

The brute-force search module can still be computationally expensive for very complex expressions, although decomposition alleviates this issue.

Future work could extend the method to handle equations involving derivatives, integrals, or broader function classes, and further optimize hyperparameter adaptation and noise robustness.

### Research directions

Track how a mistaken symmetry test propagates through recursive decomposition. A small branching search over plausible decompositions may be preferable to an irreversible split.
