# [Large Language Models for External Tool Use] - [ICLR] - [2026] - [MATHMO: Automated Mathematical Modeling through Adaptive Search]

*Paper download link: [https://openreview.net/forum?id=t2fZ2GOwAT](https://openreview.net/forum?id=t2fZ2GOwAT)*

*Is the code open-source: [Not yet publicly available](https://github.com/tennisonliu/MATHMO)*

## One-sentence Summary
> MATHMO is a method for automated mathematical modeling through adaptive search. It employs a bi-level search strategy, combining large language models for framework exploration, model generation, and subjective preference evaluation to discover the Pareto-efficient model frontier.

## One-sentence Summary of the Innovation
> This paper formalizes automated mathematical modeling as a sequential decision-making problem under uncertainty for the first time and proposes a bi-level adaptive search framework integrated with large language models, capable of simultaneously handling multi-objective trade-offs and subjective model preferences.

## An Example Illustrating the Innovation
> The innovation of MATHMO lies in its ability to automatically explore different mathematical frameworks, rather than merely optimizing models within a specific framework. For example, for an optimization problem, traditional methods might presuppose the use of integer programming or metaheuristics, but MATHMO can explore both frameworks simultaneously, even considering other frameworks like deep learning or statistical models. It selects a framework (e.g., integer programming vs. metaheuristics) via an upper-level search, and refines models and algorithms within the chosen framework (e.g., adjusting constraints or parameters) via a lower-level search. Large language models are used to generate framework descriptions and model code, act as surrogate models to predict performance, and evaluate subjective qualities (e.g., interpretability). This allows the system to discover fundamental trade-offs offered by different frameworks, such as integer programming providing exact solutions but at high computational cost, while metaheuristics offer approximate solutions but with greater flexibility. Ultimately, it outputs a Pareto frontier, allowing users to select models based on objective metrics and subjective preferences.

## Framework Diagram
> ![framework](../images/MATHMO.png)

**Framework Workflow Description**:

1.  Upper-level Framework Selection: Based on historical performance, a candidate mathematical framework is selected for exploration using a Pareto Upper Confidence Bound strategy, balancing the exploration of new frameworks and the exploitation of known effective ones.
2.  Lower-level Candidate Generation: Within the selected framework, a diverse set of model-algorithm pairs is generated via sampling using a large language model, serving as candidates for local exploration.
3.  Surrogate Evaluation: A large language model is used as a surrogate model to predict the objective performance metrics of each candidate model-algorithm pair at a low cost.
4.  Subjective Evaluation Integration: A large language model acts as a subjective evaluation surrogate model to predict the subjective quality (e.g., interpretability) of the model, incorporating it into the overall assessment.
5.  Selection and Execution: Based on the predicted objective and subjective metrics, the estimated hypervolume for each candidate is calculated, and the optimal model-algorithm pair is selected for actual evaluation.

## Challenges Addressed and Limitations of Existing Work
> 1) Limitations of Existing Work: Traditional automated machine learning methods (e.g., AutoML) typically presuppose a well-defined search space (e.g., hyperparameters or neural network architectures). However, mathematical modeling involves more complex, open-ended decisions, including selecting the mathematical framework, specific model formulation, and computational algorithm. Existing research using large language models to generate mathematical formulas often assumes a known modeling framework (e.g., statistical or optimization models), which limits the exploration of fundamental trade-offs offered by different frameworks. For instance, integer programming and metaheuristics may offer vastly different performance-interpretability trade-offs, but methods with a presupposed framework cannot systematically compare these options.
>
> 2) Core Challenges: Mathematical modeling faces inherent uncertainty because the optimal framework or model specification is often unknown, requiring iterative exploration. Simultaneously, modeling involves conflicting multi-objective goals (e.g., accuracy vs. interpretability), and different frameworks may occupy different regions of the Pareto frontier. Therefore, exploration must occur across frameworks, not just local optimization. Furthermore, subjective qualities (e.g., model aesthetics or domain alignment) are difficult to quantify with objective metrics but are crucial for model utility. Existing methods lack effective mechanisms to incorporate these into automated workflows.
>
> 3) Search Efficiency Problem: The search space for mathematical modeling is vast and heterogeneous, encompassing multiple levels like frameworks, models, and algorithms. Flat search strategies are prone to inefficiency. A structured approach is needed to decompose complexity by leveraging the hierarchical nature of the modeling process, improving exploration efficiency while balancing exploration and exploitation.

## Key Points of the Method Section
> The core method of MATHMO is a bi-level adaptive search framework designed to automate key decisions in mathematical modeling. This method formalizes the modeling process as a sequential decision-making problem and utilizes large language models as core search operators to navigate the open-ended search space.
>
> 1) Bi-level Search Structure: MATHMO employs a search strategy that separates the upper and lower levels. The upper-level search is responsible for selecting a mathematical framework (e.g., integer programming, deep learning, or dynamical systems), using a Pareto Upper Confidence Bound strategy based on historical performance to balance exploring new frameworks and exploiting known effective ones. The lower-level search performs local exploration within the selected framework, generating and optimizing specific model-algorithm pairs. This structure mirrors the cognitive workflow of human modelers, allowing for more effective exploration of fundamental trade-offs offered by different frameworks, as feedback is more transferable within a framework.
>
> 2) Large Language Models as Search Operators: Because the mathematical modeling space is vast and defining a domain-specific language a priori is difficult, MATHMO leverages large language models in two key roles. First, as a generative sampler, the large language model samples framework descriptions and executable code for models and algorithms based on the problem description and context. Second, as a surrogate model, the large language model predicts the objective performance metrics of candidate model-algorithm pairs and acts as a subjective evaluation surrogate model to estimate subjective qualities (e.g., interpretability), thereby incorporating subjective preferences into the search process.
>
> 3) Specific Implementation Workflow: At the upper level, the system initializes by generating candidate frameworks using a large language model and calculates an optimistic performance estimate for each framework using Pareto Upper Confidence Bound to select the next framework for exploration. At the lower level, after a framework is selected, the large language model samples a set of candidate model-algorithm pairs. Then, the large language model surrogate predicts their objective performance, combined with predictions from the subjective evaluation surrogate. Selection is based on maximizing the estimated hypervolume, ensuring candidates can dominate a larger portion of the objective space. After evaluation, the results update the history, and the process iterates. The entire workflow is implemented via prompt engineering, integrating the problem description, framework context, and historical examples.

## Most Impressive Point
> The most impressive point is how MATHMO seamlessly integrates large language models into every critical stage of automated mathematical modeling—from generating frameworks and model code, to acting as surrogate models for performance prediction, to evaluating subjective quality. This versatile utilization enables the system to handle open-ended search spaces that are difficult to define with traditional methods, while effectively balancing multi-objective trade-offs and incorporating human preferences.

## Inspiration for Us
> The inspiration for us is that decomposing complex problems into hierarchical search structures (e.g., bi-level frameworks) can improve exploration efficiency, especially in heterogeneous search spaces. Furthermore, the dual role of large language models as flexible generators and evaluators provides a new paradigm for designing automated systems, allowing them to handle more open-ended and subjective tasks.

## Is the Idea Easy to Conceive?
> The idea is relatively difficult to conceive, as it requires formalizing automated mathematical modeling as a sequential decision-making problem and innovatively combining bi-level search with the multiple roles of large language models, going beyond the presupposed search spaces of traditional automated machine learning.

## Is it Pioneering?
> It is pioneering, as it is the first systematic attempt to address the problem of automated mathematical modeling, not only generating model formulas but also automatically exploring different mathematical frameworks and integrating subjective evaluation, filling a gap in existing research.

## Is it a Hot Topic?
> It is a hot topic, as it combines cutting-edge fields like automated machine learning, large language model applications, and multi-objective optimization, aligning with the current interest in AI-driven scientific discovery and automated modeling.

## Other Points to Add (Optional)
> 1) The paper mentions four real-world tasks (two predictive, two prescriptive) to validate MATHMO's effectiveness, but the main text does not provide specific details; reference to the appendix or future work may be necessary.
> 2) The method relies on prompt engineering for large language models; specific prompt templates are in the appendix, which is crucial for reproduction and adaptation.
> 3) The implementation details of the subjective evaluation surrogate model (MOSE) are sparse; how subjective quality is quantified (e.g., via natural language feedback) may require further elaboration.

## Connections to Other Papers (Optional)
> This paper is related to automated machine learning (AutoML) but extends its scope; it is closely related to research on using large language models for mathematical formula generation but removes the assumption of a presupposed framework; it also draws upon multi-objective optimization and Bayesian optimization techniques.

## Remaining Limitations (Future Work)
> Limitations include: the use of large language models may introduce bias or uncertainty, affecting search reliability; the method has high computational cost, relying on large language model inference; quantifying subjective evaluation remains challenging and may depend on specific prompts or datasets. Future work could explore more efficient search strategies, reduce reliance on large language models, or extend the method to a wider range of modeling domains.
