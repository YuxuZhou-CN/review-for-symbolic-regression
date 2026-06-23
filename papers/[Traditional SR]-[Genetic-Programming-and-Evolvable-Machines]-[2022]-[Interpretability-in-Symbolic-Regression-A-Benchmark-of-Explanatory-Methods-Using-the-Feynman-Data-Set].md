# [Traditional SR] - [Genetic Programming and Evolvable Machines] - [2022] - [Interpretability in Symbolic Regression: A Benchmark of Explanatory Methods Using the Feynman Data Set]

*Paper download link: [https://doi.org/10.1007/s10710-022-09435-x](https://doi.org/10.1007/s10710-022-09435-x)*

*Is the code open source: [https://github.com/gAldeia/iirsBenchmark](https://github.com/gAldeia/iirsBenchmark)*

## One-sentence Summary
> This paper re-examines symbolic regression from the perspective of interpretability evaluation, constructs a benchmark based on the Feynman dataset, and uses a unified framework to compare the explanation quality and robustness of different regression models and explanatory methods.

## One-sentence Summary of the Core Contribution
> The core innovation of this paper is not proposing a new symbolic regression algorithm, but rather proposing a unified explanation benchmark: it places two symbolic regression methods alongside various white-box/black-box regression models and multiple local/global explainers within the same experimental framework, using systematic metrics to evaluate the quality, stability, and robustness of explanations.

## An Example Illustrating the Innovation
> In the past, many works claimed that "symbolic regression is more interpretable," but this was often measured only by expression length. This paper further questions: if different models can all be paired with explanatory methods, where exactly does the "interpretability" of SR lie? Thus, the authors uniformly compare various models and explainers on 100 Feynman benchmark problems with known ground-truth physical equations, transforming "which is more interpretable" from an intuitive judgment into a quantifiable analytical question.

## Framework Diagram
> ![framework](../images/benchmark-4-explanatory-feyman-data-set.png)

**Framework Workflow Description**:

1. **Benchmark Data Construction**: The authors select known physical equations from the Feynman benchmark to generate synthetic data. Because the true generating functions are known, they provide a ground-truth reference for explanation evaluation.

2. **Model Training Phase**: Two types of symbolic regression methods and various white-box, gray-box, and black-box regression models are trained on the same batch of data, forming a unified comparison set.

3. **Explanation Generation Phase**: Different explanatory methods are applied to each trained model to generate local or global feature-importance explanations.

4. **Explanation Quality Evaluation Phase**: Metrics such as stability, infidelity, Jaccard stability, cosine similarity, and NMSE are used to systematically compare the robustness, directional consistency, and proximity to ground truth of the explanations.

5. **Comprehensive Analysis Phase**: The performance of different "model-explainer" combinations is compared, analyzing whether symbolic regression achieves a better balance between accuracy and interpretability.

## Challenges Addressed and Limitations of Existing Work
> While existing work generally assumes symbolic regression is more interpretable than black-box models, this judgment is often based on rather coarse criteria like "shorter expressions, more formula-like," lacking a unified, rigorous, and reproducible explanation benchmark. Furthermore, existing explanatory methods themselves suffer from instability, sensitivity to input perturbations, and contradictions between different methods. Therefore, it is necessary to compare not only models but also the explanation methods themselves.

## Most Impressive Point
> The most interesting aspect of this paper is that it does not take "symbolic regression is inherently more interpretable" as a given conclusion. Instead, it turns this into a question requiring experimental validation: if the explainer, model, and quality metrics differ, how does the interpretability of SR actually perform?

## Inspiration for Us
> This paper is highly inspiring for survey writing. First, it reminds us that a survey should not be organized solely around "who recovers equations better," but should also dedicate a section to discussing the interpretability and evaluation of symbolic regression. Second, it provides a good structure: separating "model type" and "explainer type," then analyzing the explanation quality of their combinations. This organizational approach is well-suited for writing benchmark/evaluation chapters.

## Ease of Conception
> **The idea is not particularly difficult to conceive, but actually building a systematic benchmark is not easy**: Many people realize that "SR is more interpretable" and "explainers need evaluation," but unifying different models, explainers, and quality metrics into a reproducible framework and systematically experimenting on a large-scale physics benchmark presents a significant challenge.

## Novelty/Originality
> **A benchmark/evaluation-oriented original contribution**: It is neither a new SR search method nor a new explanation algorithm. Instead, it provides a relatively complete evaluation framework and experimental paradigm for the question of "how the interpretability of symbolic regression can be quantified, compared, and reported."

## Relevance to Current Hot Topics
> **An important work at the intersection of SR and XAI**: While it is not as trendy as "LLM for equation discovery" (like LLM-SR), it is highly representative in discussions on symbolic regression interpretability, explanation benchmarking, and the trustworthiness of scientific discovery.

## Other Points to Add (Optional)
> 1. The authors open-sourced iirsBenchmark to unify the interfaces for regression models and explanatory methods.
> 2. Besides the 100 Feynman problems, the paper also analyzes 4 common benchmarks from the GP community.
> 3. In terms of conclusions, Partial Effects and SHAP performed most robustly, while Integrated Gradients tended to be unstable on tree models.

## Connections to Other Papers (Optional)
> - Differs from papers like AI Feynman and Deep Symbolic Regression: the latter focus more on "how to discover formulas," while this paper focuses more on "how to evaluate interpretability after discovery."
> - It pairs well with subsequent symbolic regression surveys: this paper can serve as a core representative reference for a dedicated section on interpretability/benchmarking.
> - If writing a survey on "LLM for SR" later, this paper can serve as background, illustrating that the SR community was already concerned with interpretability and evaluation standards before the introduction of LLMs.

## Remaining Limitations (Future Work)
> 1. This paper primarily focuses on feature-importance explanations, whereas interpretability itself encompasses much more than this single form.
> 2. The evaluation is mainly based on quantitative metrics, with limited incorporation of human-centered evaluation or domain expert perspectives.
> 3. The benchmark is mainly centered on physics/Feynman scenarios, and its cross-domain generalization remains limited.
> 4. It addresses "how to compare explanations" more than "how to directly design explanation-aware SR algorithms."
