# [Traditional SR]-[arXiv]-[2023]-[Interpretable Machine Learning for Science with PySR and SymbolicRegression.jl]

*Paper download link: [https://doi.org/10.48550/arXiv.2305.01582](https://doi.org/10.48550/arXiv.2305.01582)*

*Is the code open source: [https://github.com/MilesCranmer/pysr_paper](https://github.com/MilesCranmer/pysr_paper/)*

## One-sentence Summary
> PySR is an open-source symbolic regression library that employs a multi-population evolutionary algorithm and an evolve-simplify-optimize cycle, aiming to provide interpretable symbolic models for scientific discovery.

## One-sentence Summary of Novel Contributions
> PySR addresses practical challenges in scientific symbolic regression, such as handling unknown real constants, noisy data, and custom operators, by integrating simulated annealing, an adaptive parsimony penalty, and an efficient Julia backend.

## Example Illustrating the Novelty
> A key innovation of PySR is its evolve-simplify-optimize cycle, which is particularly effective when dealing with unknown real constants in scientific data. For example, when discovering physical laws, equations often contain unknown real constants like the gravitational constant, which traditional symbolic regression methods may struggle to optimize. After the evolution step, PySR periodically simplifies equations to avoid redundancy and then explicitly optimizes the constants within the equations using optimization algorithms like BFGS. This significantly improves the ability to discover accurate equations containing real constants. This integrated optimization step allows PySR to more effectively recover historical empirical equations like Kepler's third law from noisy data, rather than merely searching a discrete symbolic space.

## Framework Diagram
> ![inner_loop](../images/pySR_inner_loop.png)
> ![outer_loop](../images/pySR_outer_loop.png)

**Framework Workflow Description**:

1. Initialize Multiple Populations: Create multiple independent populations of expressions, each containing randomly generated simple expressions, to increase search diversity and avoid premature convergence.
2. Parallel Evolution Loop: Each population independently undergoes an evolve-simplify-optimize cycle, including mutation and crossover via tournament selection, periodic simplification of expressions to reduce redundancy, and optimization of constants to improve accuracy.
3. Migration and Integration: After a certain number of evolution rounds, migration occurs between populations, exchanging the best expressions to promote global search and integrate discoveries from different populations.
4. Output Best Expressions: Finally, the best expressions at various complexities from all populations are collected and presented to the user as candidate interpretable symbolic models.

## Challenges Addressed and Limitations of Existing Work
> 1) Scientific symbolic regression faces multiple challenges, including handling equations with unknown real constants, which makes the search space infinite, while many existing algorithms, such as those based on discrete symbols, struggle to optimize these constants effectively. Furthermore, scientific data often contains noise and heteroscedastic structures, requiring algorithms to be robust. Equations also need to balance accuracy and simplicity to provide scientific insight, not just predictive precision.
>
> 2) Existing work has limitations. For example, early tools like Eureqa have become closed-source, limiting their use in the scientific community. Other algorithms may lack the ability to handle non-differentiable expressions, custom operators, or high-dimensional data. Many methods perform well on synthetic datasets but do not fully consider the practical needs of scientific applications, such as integrating constraint handling or interfacing with deep learning tools.
>
> 3) Specifically, existing symbolic regression methods have limitations in adapting to the unique operators of different scientific domains, managing high-dimensional data, and ensuring open-source accessibility. PySR aims to directly address these challenges through its flexible design and efficient implementation, making symbolic regression more practical for a wide range of scientific discovery scenarios.

## Key Points from the Method Section
> The core method of PySR is a multi-population evolutionary algorithm designed for scientific symbolic regression, with a focus on its evolve-simplify-optimize cycle and efficient implementation.
>
> 1) Algorithm Foundation and Modifications: PySR is based on a classic evolutionary algorithm, using tournament selection for individual selection, and introduces three key modifications. First, it employs age-regularized evolution, replacing the oldest individuals in the population rather than the least fit, to prevent premature convergence. Second, it integrates simulated annealing, controlling the acceptance probability of mutations via a temperature parameter, increasing diversity at high temperatures and focusing on the fittest individuals at low temperatures. Finally, it uses an adaptive parsimony penalty, dynamically adjusting the complexity penalty based on the frequency and recency of expressions in the population, encouraging a balanced exploration from simple to complex expressions.
>
> 2) Evolve-Simplify-Optimize Cycle: This is the core process of PySR, targeting the common problem of unknown real constants in scientific data. The evolution step involves multiple mutation and crossover operations, generating new expressions via tournament selection. The simplification step periodically applies algebraic equivalence rules to simplify expressions, reducing redundancy in the search space while allowing necessary intermediate states. The optimization step uses algorithms like BFGS to explicitly optimize the constants within expressions, significantly improving the ability to discover equations containing real constants. This cyclic design balances search flexibility and constant optimization efficiency.
>
> 3) Software Implementation and Additional Features: The backend of PySR is written in pure Julia as SymbolicRegression.jl, leveraging just-in-time compilation for high performance, such as fusing operators into SIMD kernels to accelerate expression evaluation. The frontend provides a Python API for ease of use. Additional features include denoising preprocessing and weighted loss for handling noisy data, support for custom loss functions and operators, feature selection preprocessing, and hard constraints (e.g., on expression size, depth, and operator-specific limits). These features allow PySR to adapt to various scientific data scenarios, from high-dimensional tabular data to non-tabular data like sequences and graphs.

## Most Impressive Aspect
> PySR combines an efficient Julia backend with a flexible evolutionary algorithm, achieving operator fusion and high performance for custom functions through just-in-time compilation. This provides a significant speed advantage when processing large-scale scientific data while maintaining user-friendliness.

## Inspiration for Us
> PySR demonstrates how to combine traditional evolutionary algorithms with modern optimization techniques (such as simulated annealing and constant optimization) to solve practical problems in scientific symbolic regression. This inspires us to prioritize practicality, open-source availability, and cross-domain adaptability when designing machine learning tools.

## Ease of Idea Conception
> The idea is of medium difficulty, based on classic concepts of evolutionary algorithms and symbolic regression. However, the innovation through integrating multiple modifications (such as age regularization, simulated annealing, and an optimization cycle) to target scientific needs requires a deep understanding of algorithms and practical application challenges.

## Novelty
> It possesses high novelty, particularly in the evolve-simplify-optimize cycle and the adaptive parsimony penalty. These modifications directly address the unique requirements of scientific symbolic regression, rather than simply improving existing methods.

## Hot Topic Status
> It belongs to a hot topic area. Symbolic regression and interpretable machine learning are gaining increasing attention in scientific discovery. As an open-source tool, PySR aligns with the current demand for transparent and practical AI tools.

## Other Points to Add (Optional)
> PySR introduces the EmpiricalBench benchmark for quantifying the applicability of symbolic regression algorithms in science, which helps standardize evaluation.
>
> The software supports interfaces with deep learning packages, allowing the use of aggregation operators on non-tabular data, expanding its application scope.
>
> The paper emphasizes the importance of open-source availability and ease of use, which promotes adoption and collaboration within the scientific community.

## Connections to Other Papers (Optional)
> PySR is related to earlier symbolic regression tools like Eureqa and Bacon but extends them through open-source availability and modern implementation. It also builds upon work on genetic algorithms in symbolic regression, such as Koza's contributions, and integrates recent advances like age-regularized evolution.

## Remaining Limitations (Future Work)
> PySR may still be subject to the inherent limitations of evolutionary algorithms, such as the risk of search space explosion, especially in high-dimensional data. Future work could further optimize parallelization strategies, enhance support for dynamical systems and integral expressions, and expand benchmarking to cover more scientific domains.
