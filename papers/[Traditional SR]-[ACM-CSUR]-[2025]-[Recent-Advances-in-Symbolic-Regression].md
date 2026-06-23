# [Traditional SR] - [ACM CSUR] - [2025] - [Recent Advances in Symbolic Regression]

*Paper download link: [https://doi.org/10.1145/3735634](https://doi.org/10.1145/3735634)*

*Code open-source status: [Survey paper, no unified official code](https://github.com/)*

## One-sentence Summary
> This paper systematically reviews recent advances in symbolic regression, starting from problem definition, benchmark datasets, and evaluation metrics. It categorizes existing methods into three main classes: deterministic methods, GP-based methods, and NN-based methods, and further summarizes advanced methods, application scenarios, software tools, and future research directions.

## One-sentence Summary of Contributions
> The main contribution of the article is constructing a relatively complete framework for symbolic regression methods: it not only organizes commonly used datasets and evaluation systems but also systematically reviews three major categories of mainstream methods along with their representative works, technical characteristics, applicable scenarios, and limitations.

## An Example Illustrating the Innovation of this Paper
> The innovation of this paper is reflected in its systematic classification framework for symbolic regression methods. For example, instead of following traditional chronological or technical detail classifications, the authors categorize methods into three major classes based on the core mechanism of expression search and generation: deterministic methods, genetic programming (GP)-based methods, and neural network (NN)-based methods. This classification highlights the fundamental differences between paradigms: deterministic methods rely on rules and enumeration for systematic search, GP methods utilize stochastic symbolic search and evolutionary mechanisms, while NN methods integrate structure learning with gradient-based parameter optimization. This classification not only clearly reflects the evolution of technical routes (from rule-driven to data-driven) but also provides readers with a structured perspective for understanding the applicable scenarios and limitations of various methods. For instance, when discussing GP methods, the survey further subdivides innovations in core elements such as chromosome representation, enhanced evolution, and fitness evaluation, as well as strategies utilizing additional information like semantic-driven and knowledge-driven approaches. This multi-level organization helps readers quickly grasp the key advances and challenges in the GP field.

## Framework Diagram
> ![framework](../images/recent_advances_in_SR.png)

**Framework Workflow Description**:

1. **Background Section**: Introduces the problem definition of SR, benchmark datasets, and evaluation metrics, establishing a unified context for subsequent method discussions.

2. **Methods Section**: Divides SR methods into three major categories: deterministic methods, GP-based methods, and NN-based methods, and systematically reviews representative algorithms, technical characteristics, applicable scenarios, and limitations for each category.

3. **Method Deepening Section**: Further subdivides sub-directions under the three major categories, e.g., brute-force search, mathematical programming, FFX under deterministic methods; chromosome representation, semantic-based approaches, knowledge-driven approaches under GP-based methods; DRL, Transformers, Equation Learners, Neuro-GP integration under NN-based methods.

4. **Extension Section**: Summarizes advanced methods, typical application scenarios, and commonly used software tools, forming a relatively complete SR method and practice map.

5. **Future Directions Section**: Finally outlines potential development directions for SR in high-dimensionality, interpretability, computational efficiency, parallelization, and integration with modern AI.

## Challenges Addressed and Limitations of Existing Work
> The authors point out that although SR has developed rapidly in recent years, the existing literature is relatively scattered, lacking a comprehensive survey that simultaneously covers "problem definition—benchmark—evaluation metrics—method classification—tools—applications—future directions." Existing surveys often lean towards a specific perspective, such as focusing only on physical applications, discussing only GP, or concentrating on certain specific technical routes, thus making it difficult for readers to establish a holistic SR knowledge framework.

## Key Organization of SR Methods Section
> The core content of this paper is the systematic review of SR methods. The authors categorize SR methods into three major classes: **deterministic methods, GP-based methods, NN-based methods**. The core of this classification lies not in chronological order, but in the different mechanisms of expression search and generation.

> **1. Deterministic Methods**
> These methods emphasize systematic search based on rules, enumeration, or mathematical programming. Their advantages are stable processes, clear constraints, and ease of analysis; their disadvantages are high computational complexity and susceptibility to search space explosion. The authors further divide deterministic methods into three categories:
> - **Brute-force Search**: Exhaustively or near-exhaustively searches the expression space for the optimal model. Representative ideas include Priority Grammar Enumeration, brute-force enumeration of sub-expressions in AI Feynman, and systematic search based on fixed-length expressions and grammar constraints. These methods are logically straightforward but their cost increases rapidly in high-dimensional and complex expression scenarios.
> - **Mathematical Programming**: Utilizes mathematical programming frameworks like mixed-integer programming and MINLP to formulate expression search as an explicit optimization problem. Its advantages are formal rigor and ease of incorporating explicit constraints; its disadvantages are high solution cost and limited scalability.
> - **Fast Function Extraction (FFX)**: Represents a class of deterministic methods emphasizing efficiency and scalability, often combining elastic-net regression, sparse optimization, and feature construction, aiming for a balance between speed, parsimony, and fitting ability.
> Overall, the strengths of deterministic methods lie in globality, stability, and mathematical interpretability; their weaknesses are high computational cost in high dimensions and strong dependence on problem structure.

> **2. GP-based Methods**
> This is the classic main line of SR. The core idea is to treat expressions as evolvable individuals and perform heuristic search in the expression space through selection, crossover, mutation, and fitness evaluation. The authors point out that research on GP-based methods mainly focuses on three aspects:
> - **Basic Elements Innovation**: Improvements to the fundamental components of GP, including chromosome representation, genetic operators, and fitness evaluation. The paper discusses four types of chromosome representation: tree-based, linear, graph-based, and grammar-based, analyzing their differences in expressiveness, redundancy control, and suitability for complex tasks.
> - **Information-driven Strategies**: Utilizing additional information to aid the search. Representative directions include semantic-based approaches and knowledge-driven approaches. The former uses semantic information to maintain population diversity, improve crossover/mutation, or search directly in the semantic space; the latter uses prior knowledge, physical constraints, monotonicity, symmetry, transfer learning, and surrogate models to improve search efficiency and solution quality.
> - **Emerging Research Directions**: Includes interpretability improvement and parallel and distributed GP. The former focuses on making expressions generated by GP more parsimonious and dimensionally consistent, enhancing understandability via feature importance and visualization; the latter focuses on improving GP's usability in large-scale problems through GPUs, parallelization, and distributed frameworks.
> Overall, GP-based methods have strong expressiveness, wide applicability, and naturally good interpretability, but are prone to overfitting, sensitive to hyperparameters, and limited by search space and computational complexity in high-dimensional problems.

> **3. NN-based Methods**
> This is a rapidly growing route in SR in recent years. Unlike deterministic and GP-based methods, these methods do not primarily rely on explicit rule search or evolutionary operators. Instead, they use neural networks to learn the expression generation process, structural preferences, or parameter optimization mechanisms. The paper mainly categorizes NN-based methods into several types:
> - **Deep Reinforcement Learning (DRL)**: Treats expression generation as a sequential decision process. The state typically represents the current partial expression or data representation, actions correspond to sampling operators, variables, or tokens, and the reward is composed of fitting error or other objectives. Representative works include DSR, uDSR, and grammar-guided SR. The advantage of these methods is the ability to learn search strategies; the disadvantages are sensitivity to reward design, and challenges in handling free parameters and training stability.
> - **Transformers**: Models expressions as token sequences, using encoder-decoder or pre-trained generative models for expression generation. The paper notes that these methods often combine beam search, BFGS constant optimization, Monte Carlo search, or structural priors to improve generation quality. Compared to RL-based methods, Transformer-based methods have advantages in large-scale pre-training and inference efficiency, but expression validity, structural constraints, and generalization still require additional design.
> - **Equation Learners (EQL)**: Embeds symbolic operations like addition, subtraction, multiplication, division, sin, cos into neural network activation functions or module structures, allowing the network to directly read out analytical expressions after training. Related extensions mentioned include EQL÷, OccamNet, MathONet, DeepSymNet, eEQL. The advantage of these methods is that the training process is differentiable and easily combined with gradient optimization, but the expression space is typically limited by the network structure and predefined operator set.
> - **Neuro-GP Integration / Other NN Models**: Additionally, the article mentions hybrid methods combining neural networks with GP, such as using neural models for initialization, guiding the search, or joint optimization with evolutionary algorithms. It also discusses the potential of other neural network models in SR.
> Overall, NN-based methods are more flexible and easier to integrate with modern AI frameworks, offering advantages in high-dimensional modeling, pre-training, and complex pattern representation. However, they still face significant challenges in maintaining expression interpretability, stable recovery, structural validity, and extrapolation ability.

## Most Impressive Point
> The most noteworthy aspect of this paper is that it does not simply list method names but clearly articulates the developmental logic of SR methods: from rule-based search in deterministic methods, to evolutionary search in GP-based methods, and then to expression generation using learnable models in NN-based methods. This reflects the gradual expansion of the SR field from heuristic search towards modern data-driven methods.

## Is it Groundbreaking?
> The contribution of this paper primarily lies in its survey organization and method lineage review, rather than proposing new SR algorithms. It is more of a "field map" type survey, providing readers with a relatively complete reference for systematically understanding the current SR method framework.

## Is it a Hot Topic?
> The paper itself is a survey, but the SR direction it discusses has been continuously heating up in recent years, especially against the backdrop of interpretable AI, scientific discovery, and neural-symbolic methods. The paper also illustrates this trend through figures showing publication volume and citation trends.

## Other Points to Add (Optional)
> 1. The paper categorizes benchmark datasets into types such as classic, physical, implicit, ODE, synthetic/real-world, listing their applicability and limitations.
> 2. The paper groups evaluation metrics into three major categories: accuracy, interpretability, and cost, rather than just fitting error.
> 3. The article also summarizes advanced methods, application scenarios, and software tools, making it suitable both as an introductory survey and as a method map reference.

## Connections to Other Papers (Optional)
> - Compared to **Interpretable Scientific Discovery with Symbolic Regression: A Review**, this paper has broader coverage, leaning more towards an "SR panorama."
> - Different from **Interpretability in Symbolic Regression: A Benchmark of Explanatory Methods Using the Feynman Data Set**, which focuses more on interpretability benchmarks, this paper is more of a method lineage survey.
> - If one later wants to write specifically about LLM for SR, physics-informed SR, or concept-library directions, this paper can serve as a general background reference for outlining the basic structure of the entire SR field.

## Remaining Limitations (Future Work)
> 1. As a 2025 survey, it has limited coverage of subsequently more active directions like LLM-based SR and agent-based equation discovery.
> 2. Although the classification is clear, the technical detail expansion for certain specific algorithms is still limited, making it more suitable as a panoramic reference rather than a substitute for per-paper intensive reading.
> 3. It focuses more on "how to systematically understand existing SR methods" rather than proposing a new unified theoretical framework.
