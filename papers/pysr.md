---
id: pysr
title: Interpretable Machine Learning for Science with PySR and SymbolicRegression.jl
authors:
- Miles Cranmer
publication_year: null
venue: arXiv
status: preprint
paper_type: software
primary_category: search
tags:
- genetic-programming
- software
llm_roles: []
arxiv: '2305.01582'
preprint_year: 2023
revised: '2023-05-05'
doi: null
paper_url: https://arxiv.org/abs/2305.01582
code_url: https://github.com/astroautomata/PySR
dataset_url: null
source_url: https://github.com/MilesCranmer/pysr_paper
---

# Interpretable Machine Learning for Science with PySR and SymbolicRegression.jl

## Overview

PySR exposes the SymbolicRegression.jl search engine through Python. See the [Python package](https://github.com/astroautomata/PySR), [Julia engine](https://github.com/astroautomata/SymbolicRegression.jl) and [paper materials](https://github.com/MilesCranmer/pysr_paper). The paper describes asynchronous population evolution, simplification and numerical optimization and introduces EmpiricalBench.

## Evidence and interpretation

Distinguish the software from the paper materials. For reproducibility, record both package versions, parallelism, operator constraints, the loss and the rule for choosing a model from the frontier.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

1. Scientific symbolic regression faces multiple challenges, including handling equations with unknown real constants, which makes the search space infinite, while many existing algorithms, such as those based on discrete symbols, struggle to optimize these constants effectively. Furthermore, scientific data often contains noise and heteroscedastic structures, requiring algorithms to be robust. Equations also need to balance accuracy and simplicity to provide scientific insight, not just predictive precision.

2. Existing work has limitations. For example, early tools like Eureqa have become closed-source, limiting their use in the scientific community. Other algorithms may lack the ability to handle non-differentiable expressions, custom operators, or high-dimensional data. Many methods perform well on synthetic datasets but do not fully consider the practical needs of scientific applications, such as integrating constraint handling or interfacing with deep learning tools.

3. Specifically, existing symbolic regression methods have limitations in adapting to the unique operators of different scientific domains, managing high-dimensional data, and ensuring open-source accessibility. PySR aims to directly address these challenges through its flexible design and efficient implementation, making symbolic regression more practical for a wide range of scientific discovery scenarios.

### Illustrative example

PySR alternates evolution, simplification and constant optimization. For example, when discovering physical laws, equations often contain unknown real constants like the gravitational constant, which traditional symbolic regression methods may struggle to optimize. After the evolution step, PySR periodically simplifies equations to avoid redundancy and then explicitly optimizes the constants within the equations using optimization algorithms like BFGS. This improves the ability to discover accurate equations containing real constants. This integrated optimization step allows PySR to more effectively recover historical empirical equations like Kepler's third law from noisy data, rather than merely searching a discrete symbolic space.

### Workflow

![pysr — pySR_inner_loop](../images/pySR_inner_loop.png)

![pysr — pySR_outer_loop](../images/pySR_outer_loop.png)

*Source: [paper](https://arxiv.org/abs/2305.01582), Figures 3 and 4 (as numbered in the archived illustration).*

1. Initialize Multiple Populations: Create multiple independent populations of expressions, each containing randomly generated simple expressions, to increase search diversity and avoid premature convergence.
2. Parallel Evolution Loop: Each population independently undergoes an evolve-simplify-optimize cycle, including mutation and crossover via tournament selection, periodic simplification of expressions to reduce redundancy, and optimization of constants to improve accuracy.
3. Migration and Integration: After a certain number of evolution rounds, migration occurs between populations, exchanging the best expressions to promote global search and integrate discoveries from different populations.
4. Output Best Expressions: Finally, the best expressions at various complexities from all populations are collected and presented to the user as candidate interpretable symbolic models.

### Method details

The core method of PySR is a multi-population evolutionary algorithm designed for scientific symbolic regression, with a focus on its evolve-simplify-optimize cycle and efficient implementation.

1. Algorithm Foundation and Modifications: PySR is based on a classic evolutionary algorithm, using tournament selection for individual selection, and introduces three key modifications. First, it employs age-regularized evolution, replacing the oldest individuals in the population rather than the least fit, to prevent premature convergence. Second, it integrates simulated annealing, controlling the acceptance probability of mutations via a temperature parameter, increasing diversity at high temperatures and focusing on the fittest individuals at low temperatures. Finally, it uses an adaptive parsimony penalty, dynamically adjusting the complexity penalty based on the frequency and recency of expressions in the population, encouraging a balanced exploration from simple to complex expressions.

2. Evolve-Simplify-Optimize Cycle: This is the core process of PySR, targeting the common problem of unknown real constants in scientific data. The evolution step involves multiple mutation and crossover operations, generating new expressions via tournament selection. The simplification step periodically applies algebraic equivalence rules to simplify expressions, reducing redundancy in the search space while allowing necessary intermediate states. The optimization step uses algorithms like BFGS to explicitly optimize the constants within expressions, improving the ability to discover equations containing real constants. This cyclic design balances search flexibility and constant optimization efficiency.

3. Software Implementation and Additional Features: The backend of PySR is written in pure Julia as SymbolicRegression.jl, leveraging just-in-time compilation for high performance, such as fusing operators into SIMD kernels to accelerate expression evaluation. The frontend provides a Python API for ease of use. Additional features include denoising preprocessing and weighted loss for handling noisy data, support for custom loss functions and operators, feature selection preprocessing, and hard constraints (e.g., on expression size, depth, and operator-specific limits). These features allow PySR to adapt to various scientific data scenarios, from high-dimensional tabular data to non-tabular data like sequences and graphs.

### Further details

PySR introduces the EmpiricalBench benchmark for quantifying the applicability of symbolic regression algorithms in science, which helps standardize evaluation.

The software supports interfaces with deep learning packages, allowing the use of aggregation operators on non-tabular data, expanding its application scope.

The paper emphasizes the importance of open-source availability and ease of use, which promotes adoption and collaboration within the scientific community.

### Related work

PySR is related to earlier symbolic regression tools like Eureqa and Bacon but extends them through open-source availability and modern implementation. It also builds upon work on genetic algorithms in symbolic regression, such as Koza's contributions, and integrates recent advances like age-regularized evolution.

### Limitations and open questions

PySR may still be subject to the inherent limitations of evolutionary algorithms, such as the risk of search space explosion, especially in high-dimensional data. Future work could further optimize parallelization strategies, enhance support for dynamical systems and integral expressions, and expand benchmarking to cover more scientific domains.

### Research directions

Compare the same operator and loss settings across Python and Julia entry points. Record worker counts and migration parameters when measuring runtime and reproducibility.
