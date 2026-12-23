---
id: iirs-benchmark
title: 'Interpretability in symbolic regression: a benchmark of explanatory methods using the Feynman data set'
authors:
- Guilherme Seidyo Imai Aldeia
- Fabrício Olivetti de França
publication_year: 2022
venue: Genetic Programming and Evolvable Machines
status: journal
paper_type: benchmark
primary_category: evaluation
tags:
- benchmark
- interpretability
llm_roles: []
arxiv: '2404.05908'
preprint_year: 2024
revised: null
doi: 10.1007/s10710-022-09435-x
paper_url: https://doi.org/10.1007/s10710-022-09435-x
code_url: https://github.com/gAldeia/iirsBenchmark
dataset_url: https://github.com/gAldeia/iirsBenchmark/tree/main/datasets
---

# Interpretability in symbolic regression: a benchmark of explanatory methods using the Feynman data set

## Overview

This benchmark studies how explanatory methods describe models on Feynman tasks. An explanation of a predictor and an expression recovered from data are different objects.

## Evidence and interpretation

Figure 9 compares integrated gradients, partial effects and SHAP using cosine similarity and normalized error. Separate explanation quality from predictive accuracy and formula size. Where several variables are redundant, attribution can depend on the chosen background distribution.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

While existing work generally assumes symbolic regression is more interpretable than black-box models, this judgment is often based on rather coarse criteria like "shorter expressions, more formula-like," lacking a unified, rigorous, and reproducible explanation benchmark. Furthermore, existing explanatory methods themselves suffer from instability, sensitivity to input perturbations, and contradictions between different methods. Therefore, it is necessary to compare not only models but also the explanation methods themselves.

### Illustrative example

In the past, many works claimed that "symbolic regression is more interpretable," but this was often measured only by expression length. This paper further questions: if different models can all be paired with explanatory methods, where exactly does the "interpretability" of SR lie? Thus, the authors uniformly compare various models and explainers on 100 Feynman benchmark problems with known ground-truth physical equations, transforming "which is more interpretable" from an intuitive judgment into a quantifiable analytical question.

### Workflow

![iirs-benchmark — benchmark-4-explanatory-feyman-data-set](../images/benchmark-4-explanatory-feyman-data-set.png)

*Source: [paper](https://doi.org/10.1007/s10710-022-09435-x), Figure 3 (as numbered in the archived illustration).*

1. **Benchmark Data Construction**: The authors select known physical equations from the Feynman benchmark to generate synthetic data. Because the true generating functions are known, they provide a ground-truth reference for explanation evaluation.

2. **Model Training Phase**: Two types of symbolic regression methods and various white-box, gray-box, and black-box regression models are trained on the same batch of data, forming a unified comparison set.

3. **Explanation Generation Phase**: Different explanatory methods are applied to each trained model to generate local or global feature-importance explanations.

4. **Explanation Quality Evaluation Phase**: Metrics such as stability, infidelity, Jaccard stability, cosine similarity, and NMSE are used to systematically compare the robustness, directional consistency, and proximity to ground truth of the explanations.

5. **Comprehensive Analysis Phase**: The performance of different "model-explainer" combinations is compared, analyzing whether symbolic regression achieves a better balance between accuracy and interpretability.

### Further details

1. The authors open-sourced iirsBenchmark to unify the interfaces for regression models and explanatory methods.
2. Besides the 100 Feynman problems, the paper also analyzes 4 common benchmarks from the GP community.
3. In terms of conclusions, Partial Effects and SHAP performed most robustly, while Integrated Gradients tended to be unstable on tree models.

### Related work

- Differs from papers like AI Feynman and Deep Symbolic Regression: the latter focus more on "how to discover formulas," while this paper focuses more on "how to evaluate interpretability after discovery."
- It pairs well with subsequent symbolic regression surveys: this paper can serve as a core representative reference for a dedicated section on interpretability/benchmarking.
- If writing a survey on "LLM for SR" later, this paper can serve as background, illustrating that the SR community was already concerned with interpretability and evaluation standards before the introduction of LLMs.

### Limitations and open questions

1. This paper primarily focuses on feature-importance explanations, whereas interpretability itself encompasses much more than this single form.
2. The evaluation is mainly based on quantitative metrics, with limited incorporation of human-centered evaluation or domain expert perspectives.
3. The benchmark is mainly centered on physics/Feynman scenarios, and its cross-domain generalization remains limited.
4. It addresses "how to compare explanations" more than "how to directly design explanation-aware SR algorithms."

### Research directions

Cross model type with explainer type before aggregating results. Does a small formula also give a stable feature ranking under changes to the evaluation sample?
