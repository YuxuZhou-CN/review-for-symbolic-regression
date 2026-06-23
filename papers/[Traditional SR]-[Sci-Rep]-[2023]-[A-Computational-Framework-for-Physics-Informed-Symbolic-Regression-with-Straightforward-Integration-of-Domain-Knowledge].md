# [Traditional SR]-[Sci. Rep.]-[2023]-[A Computational Framework for Physics-Informed Symbolic Regression with Straightforward Integration of Domain Knowledge]

*Paper download link: [https://doi.org/10.1038/s41598-023-28328-2](https://doi.org/10.1038/s41598-023-28328-2)*

*Code open source: [https://github.com/LironSimon/SciMED](https://github.com/LironSimon/SciMED)*

## One-sentence Summary
> This paper proposes a computational framework called SciMED for physics-informed symbolic regression, which integrates domain knowledge directly into a genetic algorithm-driven feature selection, automated machine learning, and two-stage symbolic regression pipeline through a scientist-in-the-loop (SITL) approach to discover meaningful symbolic expressions from physical data.

## One-sentence Summary of Innovation
> The innovation of SciMED lies in providing a framework for the straightforward integration of specific domain knowledge, allowing scientists to guide the search process through multiple input points, thereby utilizing prior knowledge more effectively than existing methods and improving robustness under noisy data and search efficiency.

## An Example Illustrating the Innovation
> The innovation of SciMED is reflected in its method of directly integrating domain knowledge. For example, in a settling sphere experiment, scientists can group features based on physical intuition (e.g., different temperature measurements representing the same physical property) and test multiple hypotheses through the a-priori feature selection component without increasing the search space of symbolic regression. Specifically, users can partition the dataset into feature groups, each containing features that contribute essentially the same information (e.g., core temperature, boundary temperature, average temperature). SciMED uses a genetic algorithm to select the most informative feature from each group, achieved by optimizing a balance function between model accuracy and minimizing the number of features. This approach allows scientists to flexibly incorporate specific knowledge, such as the construction of dimensionless numbers or physical constraints, directly guiding the search process, thus avoiding failures that might occur with methods like AI Feynman that rely on generic simplifying properties (e.g., separability), especially when dealing with implicit physical mechanisms or noisy data.

## Framework Diagram
> ![framework](../images/Sci-MED.png)

**Framework Workflow Description**:

1. A-priori Feature Selection: Users group features based on domain knowledge or hypotheses. SciMED uses a genetic algorithm to select one feature from each group, optimizing the balance between model accuracy and the number of features to reduce the search space and test different hypotheses.
2. Automated Machine Learning Extrapolation: Utilizes the TPOT AutoML library to train machine learning models for black-box prediction, generating synthetic data to uniformly cover the input space, assigning fitness scores to the feature selection component, and providing physical insights.
3. Genetic Algorithm Symbolic Regression: Based on an extended version of the gplearn library, uses S-expression to represent chromosomes, searching for symbolic expressions through genetic operations (selection, crossover, mutation), prioritizing short and accurate equations.
4. Las Vegas Search Symbolic Regression: A more stable but computationally expensive alternative method. If the genetic algorithm results do not meet accuracy or stability criteria, this component is initiated for a more thorough search.
5. Scientist-in-the-Loop Integration: Throughout the pipeline, users can insert physical knowledge or hypotheses at five input points, such as feature grouping, constraints, or thresholds, to directly guide the search direction.

## Challenges and Limitations of Existing Work
> 1) Traditional symbolic regression methods struggle to effectively integrate domain knowledge: Existing methods like genetic algorithms or sparse regression can approximate the NP-hard symbolic regression problem but typically do not consider valuable domain knowledge provided by scientists to guide the regression effort. This leads to inefficient search, especially in physics domains where models must adhere to first principles and specific theoretical considerations. For example, while the AI Feynman system performs well on the Feynman dataset by leveraging simplifying properties (e.g., separability), its assumptions may fail when these properties are not met, such as when dealing with implicit physical mechanisms (e.g., nonlinear drag fluid motion).
>
> 2) Limitations of physics-informed symbolic regression systems: Existing physics-informed methods, such as structure-related search space reduction (e.g., monotonicity constraints) or physical law reduction (e.g., conservation principles), often apply generic rules and lack flexibility. AI Feynman's automatic dimensional analysis does not allow for the construction of specific dimensionless numbers, thereby negating valuable domain knowledge integration. Furthermore, these systems are sensitive to noise, making them difficult to implement in real-world measurements, e.g., AI Feynman is highly sensitive to small amounts of noise.
>
> 3) Performance gap in benchmarks: The SRBench benchmark shows that physics-oriented symbolic regression frameworks (e.g., strongly typed GP) perform poorly on average on non-physical datasets because they are designed for physical constraints but are at a disadvantage in general tasks. Meanwhile, general frameworks like GP-GOMEA, while capable of producing simple and accurate equations, do not consider domain knowledge or physical requirements, limiting their application in complex physical scenarios.

## Key Points of the Method Section
> 1) A-priori Feature Selection Component: This component allows users to group features based on domain knowledge, with each group representing different representations of the same physical property (e.g., variants of temperature measurements). SciMED implements selection using a genetic algorithm, where chromosomes are defined by feature subsets, each gene corresponding to a feature group, ensuring only one feature is selected per group. The fitness function balances model performance (e.g., mean squared error) and the reduction in the number of features, regulated by a weight ω_fs. Genetic operations include tournament selection (with elitism), single-point crossover, and probability-based mutation based on feature group size. This allows users to test multiple hypotheses without increasing the search space for symbolic regression. As shown in Figure 2, the dataset is divided into nine groups, ultimately outputting nine features for subsequent regression.
>
> 2) Automated Machine Learning Extrapolation Component: This component utilizes the TPOT AutoML library to train machine learning models for black-box prediction, aiming to generate synthetic data to uniformly cover the input space, addressing the challenge of insufficient coverage in experimental data. If feature selection is applied, it also assigns fitness scores to chromosomes. The process includes using k-fold methods to prevent overfitting and calculating the Pareto front integral of multiple metrics (e.g., MAE, MSE) as the model performance score. Users provide thresholds ζ_mean and ζ_std to evaluate the model's extrapolation ability and stability; if met, τ synthetic data points are sampled, based on distance parameters r and κ to ensure data richness without introducing untrustworthy values. Additionally, this component provides physical insights into feature groups, helping scientists understand the data before obtaining symbolic expressions.
>
> 3) Genetic Algorithm Symbolic Regression Component: This component is based on an extended version of the gplearn library, using S-expression to represent chromosomes, mixing variables, constants, and functions. Initialization uses the Full method, where all S-expression trees have leaf nodes at the maximum distance from the root in the first generation. Genetic operations include selection (combining tournament and Genitor), crossover, and mutation to search for symbolic expressions. The system prioritizes short and accurate equations through fitness scoring and constraints. If the results do not meet accuracy or stability criteria, the more computationally expensive Las Vegas search component is initiated as an alternative. The entire framework allows users to integrate knowledge at five input points, such as feature grouping or physical constraints, directly guiding the search and improving robustness under noisy data.

## Most Impressive Point
> SciMED, through the scientist-in-the-loop approach, provides input points for directly integrating domain knowledge across multiple components, allowing scientists to flexibly guide the search based on task-specific knowledge rather than relying on generic physical rules. This significantly enhances the framework's adaptability and practicality in real-world physical data.

## Inspiration for Us
> SciMED demonstrates how to systematically embed domain knowledge into the symbolic regression pipeline. This inspires us that when developing similar frameworks, we should consider modular design, allowing users to inject prior information at different stages, thereby balancing automation with expert guidance to handle complex, noisy physical data.

## Ease of Idea Generation
> Moderate difficulty. The idea of combining the scientist-in-the-loop method with existing symbolic regression techniques has a certain novelty, but implementation details such as feature grouping and genetic algorithm integration require deep domain knowledge and engineering optimization.

## Degree of Pioneering
> Moderately pioneering. It proposes a framework for the straightforward integration of specific domain knowledge, distinguishing it from the generic methods of existing physics-informed symbolic regression systems, but it is not a revolutionary breakthrough within the field of symbolic regression.

## Relevance to Current Hot Topics
> Belongs to a hot topic. Physics-informed machine learning and symbolic regression are current research hotspots. SciMED combines these two directions, responding to the need for integrating prior knowledge in scientific discovery.

## Other Points to Add (Optional)
> 1) SciMED is an open-source Python library available on GitHub, facilitating community use and extension.
> 2) The framework was tested on a settling sphere experiment, including cases with/without aerodynamic nonlinear drag and high noise, demonstrating its robustness and the ability of knowledge integration to enhance performance.
> 3) Comparisons with AI Feynman and GP-GOMEA show that SciMED performs better on these tasks, even without knowledge integration, discovering physically meaningful symbolic expressions.

## Connections to Other Papers (Optional)
> This paper compares with AI Feynman (a state-of-the-art symbolic regression system in physics) and GP-GOMEA (a general symbolic regression framework), while also referencing other methods from the SRBench benchmark, such as Operon and strongly typed GP, to highlight SciMED's advantages in knowledge integration and processing physical data.

## Remaining Limitations (Future Work)
> Limitations of SciMED include dependence on genetic algorithm parameters, which may affect result stability, and the high computational cost of the Las Vegas search component. Future work could extend to more physics domains, optimize algorithm efficiency, and explore integration with other machine learning techniques (e.g., deep learning) to further improve performance on complex datasets.
