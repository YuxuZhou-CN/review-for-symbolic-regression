---
id: prior-guided-gp
title: Symbolic regression driven by training data and prior knowledge
authors:
- Jiří Kubalík
- Erik Derner
- Robert Babuška
publication_year: 2020
venue: GECCO
status: conference
paper_type: method
primary_category: priors
tags:
- prior-knowledge
- multi-objective-optimization
llm_roles: []
arxiv: '2004.11947'
preprint_year: 2020
revised: null
doi: 10.1145/3377930.3390152
paper_url: https://doi.org/10.1145/3377930.3390152
code_url: null
dataset_url: null
---

# Symbolic regression driven by training data and prior knowledge

## Overview

The authors guide genetic programming with both training observations and prior knowledge. The motivation is to reject functions that fit sparse samples but violate expected behavior elsewhere.

## Evidence and interpretation

For positive resistances, $R=R_1R_2/(R_1+R_2)$ is symmetric and below either component. Tests on sampled pairs can expose violations but do not certify these properties everywhere.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

1. Limitations of Traditional SR: Standard symbolic regression methods rely solely on the prediction error of training data to drive the search. When data samples do not adequately cover the input space (e.g., sparse distribution or missing regions), the error signal fails to provide sufficient guidance. This leads to errors in steady-state characteristics, local behavior, etc., such as generating expressions that violate physical symmetry or monotonicity.

2. Shortcomings of Existing Methods Incorporating Prior Knowledge: A few existing works attempt to introduce prior knowledge, such as Counterexample-Driven Symbolic Regression, which uses Satisfiability Modulo Theory (SMT) solvers to verify if a model satisfies formal constraints. However, this method has significant drawbacks: the query computation cost of SMT solvers is extremely high; it only supports a limited set of functions (e.g., addition, subtraction, multiplication, division), with incomplete or computationally expensive support for transcendental functions (e.g., sine, logarithm); and handling nonlinear inequalities over real numbers is an undecidable problem, relying on δ-decidability, which requires the user to provide a suitable δ precision parameter and may lead to false positives or false negatives.

3. Challenges of Multi-objective Optimization and Coefficient Estimation: When incorporating prior knowledge, balancing the two objectives of data fitting and constraint satisfaction is necessary. Traditional SNGP uses least squares to estimate model coefficients, but this only optimizes the training error, ignoring the constraint objective, potentially biasing coefficients towards overfitting the data and thus weakening overall performance. Furthermore, how to effectively manage the constraint sample set to continuously guide the search and avoid population stagnation is also an open problem.

### Illustrative example

Taking the resistor parallel problem (resistance2) as an example, traditional symbolic regression uses only 10 noisy data points for training. Due to data sparsity and uneven distribution, it is prone to overfitting or producing models that violate physical properties (e.g., asymmetry). The proposed method introduces three additional prior constraints: symmetry of the model with respect to the two parameters, the output being half the resistance value when the two resistors are equal, and the output not exceeding either input resistance value. The algorithm converts these constraints into discrete constraint sample points and simultaneously minimizes training error and constraint violation during optimization. Experiments show that the new method successfully found 16 acceptable models in 50 independent runs (compared to 0 for the traditional method). The median deviation of its output from the true parallel resistor formula is as low as 1.6e-4, with an extremely low constraint violation degree (1.1e-6), demonstrating that introducing prior knowledge effectively guides the search direction and compensates for data insufficiency.

### Workflow

![prior-guided-gp — SNGP](../images/SNGP.png)

*Source: [paper](https://doi.org/10.1145/3377930.3390152), Figure 1 (as numbered in the archived illustration).*

1. Initialize Model Population: Randomly generate M independent models. Each model is represented by a base SNGP population containing linearly combined nonlinear features, and its coefficients are calculated (initially using least squares or local search). Subsequently, two objective values (training error Ct and constraint violation degree Cc) are evaluated on the training dataset D and the constraint dataset C.
2. Iterative Evolution and Offspring Generation: In each generation, parent models are selected from the current population via tournament selection (based on NSGA-II's crowded-comparison operator), copied as offspring, and subjected to a predetermined number of optimization iterations. Each iteration involves mutating the feature structure, recalculating coefficients, evaluating the two objectives, and accepting the update only if the new variant is not dominated by the parent or the current offspring.
3. Population Merging and Update: All generated offspring models are merged with the current population. NSGA-II's replacement strategy is applied, prioritizing non-dominated solutions and favoring solutions with higher diversity within the same front to form the new generation population. The constraint dataset C can be periodically updated (e.g., every 2 generations) by randomly sampling and adding new samples to change model rankings and promote exploration.
4. Output Final Model Set: After reaching the maximum number of generations, all non-dominated solutions from the final population are extracted as the output. These solutions represent Pareto-optimal trade-offs between training data fitting and constraint satisfaction, rather than a single extreme model.

### Method details

The core of the proposed method is a multi-objective symbolic regression framework based on Single-Node Genetic Programming (SNGP), aiming to simultaneously optimize the training data fitting error (Ct) and the formal constraint violation degree (Cc). The method flow and modules are elaborated from three key aspects below.

1. Base SNGP and Population Structure: The method builds upon an SNGP variant that evolves linearly combined nonlinear feature models (f(x) = β₀ + Σβᵢφᵢ(x)). Each model is represented by a base SNGP population, where nodes are connected sequentially from left to right. Function nodes are selected from a user-defined set of elementary functions F. Features φᵢ(x) are constructed by genetic programming operations, and coefficients βᵢ are estimated via regression techniques (e.g., least squares). Model complexity is limited by the maximum number of features nf and the maximum depth δ of the feature trees.

2. Multi-objective Optimization Algorithm Design: The algorithm is extended to a multi-model population containing M independent base SNGP populations (each representing one model). It adopts the NSGA-II framework, using the dominance principle and the crowded-comparison operator for selection and replacement. The process includes: initializing a random model population and evaluating the two objectives; in each generation, selecting parents via tournament selection, generating offspring, and performing multiple optimization iterations (mutation, coefficient recalculation, evaluation); accepting the update only if the new variant is not dominated by the parent or the current offspring; finally, merging populations, prioritizing non-dominated solutions and high-diversity solutions. The algorithm outputs all non-dominated solutions from the final population as the Pareto front trade-off models.

3. Key Enhancement Modules: Two important improvements are introduced for the multi-objective requirements. First, a local search method for coefficient estimation: To simultaneously optimize Ct and Cc, a local search is proposed to adjust coefficients β, rather than using only least squares. This method randomly initializes coefficients and iteratively updates them by adding normally distributed perturbations, accepting the new coefficients only if the resulting model dominates the current version, thereby seeking a better balance on both objectives. Second, constraint dataset management: Formal constraints (e.g., monotonicity, symmetry, steady-state values) are converted into a discrete set of constraint samples C, initially randomly and uniformly sampled from the input space. During optimization, C can be periodically updated (e.g., every 2 generations) by randomly adding new samples to change model rankings, promoting exploration and preventing stagnation. Although the sampling strategy is simple, experiments demonstrate its effectiveness.

### Further details

1. The experimental design covers problems of varying complexity: from simple resistor parallel circuits (using only arithmetic operators) to more difficult magnetic force systems and pressure dynamics (using functions like square, cube, sine, hyperbolic tangent), demonstrating the generality of the method.

2. Detailed parameter settings are provided, such as population size, number of features, depth, number of generations, etc., facilitating reproducibility and comparison. It also emphasizes the need to adjust configurations (e.g., function set and complexity parameters) for different problems.

3. Performance evaluation is comprehensive: it reports not only success rates but also medians of training error, deviation from the reference model, and constraint violation degree. Statistical tests (Wilcoxon rank-sum test) are used to verify significance, enhancing the credibility of the results.

### Related work

This paper explicitly cites Counterexample-Driven Symbolic Regression as a related method and points out its limitations based on SMT solvers. Simultaneously, the method builds upon an SNGP variant, citing its successful applications in reinforcement learning and robotics. Furthermore, it uses the NSGA-II multi-objective optimization algorithm as its core framework.

### Limitations and open questions

The limitations of this paper include: the constraint dataset management uses simple random sampling; future work could investigate more intelligent sampling strategies (e.g., adaptive sampling based on model uncertainty or constraint violation hotspots) to further improve efficiency. The method currently mainly handles static constraints and does not involve dynamic or time-varying prior knowledge. The scale of experimental problems is relatively small; scalability to higher dimensions or more complex constraints needs verification. Although effective, the local search for coefficients may increase computational cost; future work could explore more efficient optimization methods. The authors suggest in the conclusion that future work includes improving constraint sample generation, expanding constraint types, and applying the method to more domain problems.

### Research directions

Plot violations and prediction error as separate objectives. Which constraints should be hard requirements, and which should allow slack for uncertainty in domain knowledge?
