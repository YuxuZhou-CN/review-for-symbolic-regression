# [LLM Improves Search Algorithms] - [arXiv] - [2026] - [LLM-Meta-SR: In-Context Learning for Evolving Selection Operators in Symbolic Regression]

*Paper download link: [https://doi.org/10.48550/arXiv.2505.18602](https://doi.org/10.48550/arXiv.2505.18602)*

*Code open-source: [https://anonymous.4open.science/r/LLM-Meta-SR/README.md](https://anonymous.4open.science/r/LLM-Meta-SR/README.md)*

## One-Sentence Summary
> This paper proposes the LLM-Meta-SR framework, which leverages large language models to automatically design selection operators for symbolic regression evolutionary algorithms through in-context learning, addressing the lack of semantic guidance and code bloat in existing methods.

## One-Sentence Summary of the Innovation
> This study achieves the first LLM-based automated design of selection operators, enabling the evolved operators to surpass nine expert-designed baseline methods through semantic-aware evolution, bloat control, and domain knowledge embedding.

## An Example Illustrating the Innovation
> The innovation of this paper lies in applying an LLM-driven meta-evolution framework specifically to the automated design of selection operators for symbolic regression. For example, traditional symbolic regression algorithms like genetic programming rely on expert-designed selection operators (e.g., tournament selection, lexicographic selection). These operators typically optimize only a subset of desirable properties (such as diversity or bloat control) and lack the ability to leverage fine-grained semantic behavior of the algorithm on specific datasets. The LLM-Meta-SR framework, through its semantic-aware evolution mechanism, analyzes the performance vector of each candidate selection operator across multiple meta-training datasets during the meta-evolution process, calculates complementarity scores, and selects parent operators with complementary behaviors for crossover. This allows the LLM to integrate the strengths of different operators on specific datasets, generating a unified operator that performs well on a broader range of tasks. Experiments show that the evolved selection operators not only surpass various manually designed baselines but can also be integrated into the advanced Transformer-assisted symbolic regression algorithm RAG-SR, achieving state-of-the-art performance on 116 regression datasets, demonstrating the potential of automated design to exceed expert levels.

## Framework Diagram
> ![framework](../images/LLM-meta-SR.png)

**Framework Workflow Description**:

1. Population Initialization: Prompt the LLM to generate an initial population of selection operator code, where each individual represents a complete selection strategy.
2. Synthetic Evaluation: Verify the syntactic correctness, runtime efficiency, and basic functionality of the operator code in a cheap synthetic test environment, filtering out invalid individuals to avoid wasting computational resources.
3. Operator Evaluation: For each selection operator that passes the filter, run an inner symbolic regression loop on multiple meta-training datasets, and aggregate the performance on the evaluation set to calculate a fitness value.
4. Survival Selection: Merge the current population with the parent population from the previous generation, and apply a multi-objective survival selection strategy to control code bloat and maintain population size.
5. Operator Generation: Select complementary parent operators based on a semantic-aware selection strategy, and generate a new generation of candidate operators through LLM-driven crossover and mutation operations.

## Challenges and Limitations of Existing Work
> 1) Existing LLM-driven algorithm design methods fail to fully utilize semantic information. Traditional methods like FunSearch, EoH, and ReEvo typically only provide the average performance of an algorithm across all training instances, ignoring fine-grained behavioral differences. When multiple algorithms perform similarly at the instance level, the information they provide is redundant, hindering the LLM from inferring effective patterns and generating improved variants. The lack of semantic awareness can lead to ineffective exchanges of code components, impeding evolutionary learning progress.
>
> 2) LLMs exhibit a complexity bias during optimization, leading to code bloat. Similar to code bloat in genetic programming, LLMs tend to generate overly long or complex code, accumulating redundant or non-functional logic. This not only harms the interpretability of the generated code and wastes a significant number of computational tokens but can also cause performance stagnation, ultimately limiting the evolutionary effect. Existing methods lack effective bloat control mechanisms to mitigate this issue.
>
> 3) The design of selection operators in the field of symbolic regression has long relied on expert manual effort, which has limitations. Although a rich set of selection operators exists (e.g., tournament selection, lexicographic selection and their variants, simplicity-based methods), they are all handcrafted and typically optimize only a subset of desirable properties (such as diversity maintenance, interpretability, or bloat control). There is a lack of a unified operator that can simultaneously consider diversity, interpretability, dynamic selection pressure, complementarity, and vectorization efficiency. Designing such a unified operator requires extensive domain expertise and trial-and-error, and the absence of automated design methods hinders the efficiency of algorithm research and development.

## Key Points of the Method Section
> The core of the method in this paper is an LLM-driven meta-evolution framework for the automated design of selection operators in symbolic regression. This framework consists of two nested loops: an outer meta-evolution loop optimizes the selection operator, and an inner symbolic regression loop evaluates the performance of each candidate operator. The method enhances the basic framework through the following three key innovations.
>
> 1) Semantic-Aware Evolution Mechanism: To address the insufficient utilization of semantic information in existing methods, this paper proposes a semantic-aware selection strategy. In the meta-evolution scenario, each selection operator Oi is associated with a score vector si = [si,1, ..., si,T] after evaluation on T datasets. The algorithm first randomly selects the first parent operator Oa, and then selects the second parent Ob based on a complementarity score. The complementarity score is calculated by measuring the difference in performance between Oa and other operators in the population on each dataset, aiming to select operators with complementary behaviors for crossover. This allows the LLM to integrate different strengths, generating operators that perform well on a broader range of tasks. This fine-grained semantic utilization surpasses traditional methods that rely solely on average performance.
>
> 2) Bloat Control Strategy: To address the complexity bias in LLM code generation, this paper introduces a multi-objective survival selection mechanism to control code bloat. During the survival selection phase, after merging the current population with the parent population from the previous generation, a multi-objective selection based on fitness and code complexity is applied to maintain population size. The specific strategy is not detailed in the provided text, but referencing similar methods in genetic programming (e.g., Pareto tournament selection), it may involve prioritizing individuals with simpler code when fitness is equal, or using multi-objective optimization to balance performance and complexity. This helps improve the interpretability of the generated code and prevents the evolutionary process from stagnating due to excessive code complexity.
>
> 3) Domain Knowledge Embedding and Prompt Engineering: To guide the LLM in generating more effective and contextually relevant selection operators, this paper defines the ideal properties of a selection operator based on domain knowledge (e.g., diversity, interpretability, dynamic selection pressure, complementarity, and vectorization efficiency) and embeds these properties into the prompts. For example, the input to the selection operator includes a list of individuals (containing a list of squared errors, a list of predicted values, and a list of nodes). These inputs provide the necessary information to satisfy the ideal properties: squared errors and predicted values allow the operator to consider semantics for maintaining diversity and complementarity; nodes support complexity control; and the evolutionary state (ratio of current generation to total generations) supports dynamic selection pressure. Through carefully designed prompts, the LLM can analyze historical designs and evaluation results during in-context learning, generating higher-quality operator code.

## Most Impressive Point
> The most impressive point is that this framework can automatically design selection operators that surpass nine expert-designed baselines through LLM-driven meta-evolution. Furthermore, the evolved operator can be integrated into an advanced symbolic regression algorithm, achieving state-of-the-art performance on 116 datasets. This demonstrates the immense potential and practical effectiveness of automated algorithm design in the field of symbolic regression.

## Inspiration for Us
> This work inspires us that large language models can not only be used to generate solutions but can also automate the design of core algorithm components, such as selection operators, through a meta-learning framework. This provides a new perspective for automating algorithm design, especially in complex optimization tasks that require combining domain knowledge and fine-grained semantic information.

## Ease of Idea Generation
> The idea is moderately difficult. While the concept of using LLMs for algorithm design has been explored, applying it specifically to the automated design of selection operators for symbolic regression, and introducing innovations like semantic awareness and bloat control, requires deep domain insight and engineering implementation.

## Novelty
> The work has high novelty. This is the first time an LLM-driven meta-evolution framework has been specifically applied to the automated design of selection operators for symbolic regression, systematically addressing key challenges such as insufficient utilization of semantic information and code bloat. It represents a clear methodological innovation.

## Relevance to Current Hot Topics
> It belongs to a current hot topic. Research combining large language models and symbolic regression is receiving widespread attention, and automated algorithm design is a frontier direction within this area. This paper follows this trend and makes a substantial contribution.

## Other Points to Add (Optional)
> 1) The paper provides detailed experimental settings, including evaluations on symbolic regression benchmarks, showing that the evolved selection operators outperform various baseline methods. Ablation studies are also conducted to verify the effectiveness of key components.
>
> 2) The framework includes a synthetic evaluation step for cheaply detecting syntax errors and runtime efficiency of operator code. This improves the computational efficiency of the evolutionary process by avoiding the waste of resources on evaluating invalid operators on real tasks.
>
> 3) The authors integrated the evolved selection operator into RAG-SR (an advanced Transformer-assisted symbolic regression algorithm), demonstrating its compatibility with existing systems and potential for improvement, enhancing the practical value of the method.

## Connections to Other Papers (Optional)
> This paper is related to LLM-driven algorithm design works (e.g., FunSearch, EoH, ReEvo), which laid the foundation for algorithm evolution but did not specifically target symbolic regression selection operators. It is also closely related to research on selection operators in symbolic regression (e.g., tournament selection, lexicographic selection, and their variants), which are manually designed baselines.

## Remaining Limitations (Future Work)
> The paper does not extensively discuss limitations and future work in the provided sections, but based on the content, it can be inferred that potential limitations include high computational cost (due to the need to run inner symbolic regression loops for evaluation) and potential dependence on the performance and prompt design of the specific LLM. Future work may involve extending the automated design to other algorithm components, further optimizing the semantic-aware and bloat control strategies, or applying the framework to a wider range of optimization tasks.
