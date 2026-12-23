---
id: mathmo
title: 'MATHMO: Automated Mathematical Modeling Through Adaptive Search'
authors:
- Tennison Liu
- Mihaela van der Schaar
publication_year: 2026
venue: ICLR
status: conference
paper_type: method
primary_category: related
tags:
- mathematical-modeling
- adaptive-search
llm_roles:
- generator
arxiv: null
preprint_year: null
revised: null
doi: null
paper_url: https://proceedings.iclr.cc/paper_files/paper/2026/hash/ebada9442de260501b3305a489a3cc2b-Abstract-Conference.html
code_url: null
dataset_url: null
---

# MATHMO: Automated Mathematical Modeling Through Adaptive Search

## Overview

MATHMO explores alternative mathematical models and refines them within a chosen modeling framework. This includes broader choices than searching within one expression grammar.

## Evidence and interpretation

Table 1 evaluates an ablation using hypervolume. Its scale depends on the objectives and reference point; it is not an equation recovery metric. The publication links to a repository whose contents could not be retrieved.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

1. Limitations of Existing Work: Traditional automated machine learning methods (e.g., AutoML) typically presuppose a well-defined search space (e.g., hyperparameters or neural network architectures). However, mathematical modeling involves more complex, open-ended decisions, including selecting the mathematical framework, specific model formulation, and computational algorithm. Existing research using large language models to generate mathematical formulas often assumes a known modeling framework (e.g., statistical or optimization models), which limits the exploration of fundamental trade-offs offered by different frameworks. For instance, integer programming and metaheuristics may offer vastly different performance-interpretability trade-offs, but methods with a presupposed framework cannot systematically compare these options.

2. Core Challenges: Mathematical modeling faces inherent uncertainty because the optimal framework or model specification is often unknown, requiring iterative exploration. Simultaneously, modeling involves conflicting multi-objective goals (e.g., accuracy vs. interpretability), and different frameworks may occupy different regions of the Pareto frontier. Therefore, exploration must occur across frameworks, not just local optimization. Furthermore, subjective qualities (e.g., model aesthetics or domain alignment) are difficult to quantify with objective metrics but are crucial for model utility. Existing methods lack effective mechanisms to incorporate these into automated workflows.

3. Search Efficiency Problem: The search space for mathematical modeling is vast and heterogeneous, encompassing multiple levels like frameworks, models, and algorithms. Flat search strategies are prone to inefficiency. A structured approach is needed to decompose complexity by leveraging the hierarchical nature of the modeling process, improving exploration efficiency while balancing exploration and exploitation.

### Illustrative example

For a resource allocation problem, the choice between a deterministic model and a stochastic one changes the assumptions, not just a coefficient. Check which alternatives remain feasible under the same scenarios before comparing their objective values. This illustrates why exploring modeling frameworks differs from optimizing one formulation.

### Workflow

![mathmo — MATHMO](../images/MATHMO.png)

*Source: [paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/ebada9442de260501b3305a489a3cc2b-Abstract-Conference.html), Figure 1 (as numbered in the archived illustration).*

1. Upper-level Framework Selection: Based on historical performance, a candidate mathematical framework is selected for exploration using a Pareto Upper Confidence Bound strategy, balancing the exploration of new frameworks and the exploitation of known effective ones.
2. Lower-level Candidate Generation: Within the selected framework, a diverse set of model-algorithm pairs is generated via sampling using a large language model, serving as candidates for local exploration.
3. Surrogate Evaluation: A large language model is used as a surrogate model to predict the objective performance metrics of each candidate model-algorithm pair at a low cost.
4. Subjective Evaluation Integration: A large language model acts as a subjective evaluation surrogate model to predict the subjective quality (e.g., interpretability) of the model, incorporating it into the overall assessment.
5. Selection and Execution: Based on the predicted objective and subjective metrics, the estimated hypervolume for each candidate is calculated, and the optimal model-algorithm pair is selected for actual evaluation.

### Method details

The core method of MATHMO is a bi-level adaptive search framework designed to automate key decisions in mathematical modeling. This method formalizes the modeling process as a sequential decision-making problem and utilizes large language models as core search operators to navigate the open-ended search space.

1. Bi-level Search Structure: MATHMO employs a search strategy that separates the upper and lower levels. The upper-level search is responsible for selecting a mathematical framework (e.g., integer programming, deep learning, or dynamical systems), using a Pareto Upper Confidence Bound strategy based on historical performance to balance exploring new frameworks and exploiting known effective ones. The lower-level search performs local exploration within the selected framework, generating and optimizing specific model-algorithm pairs. This structure mirrors the cognitive workflow of human modelers, allowing for more effective exploration of fundamental trade-offs offered by different frameworks, as feedback is more transferable within a framework.

2. Large Language Models as Search Operators: Because the mathematical modeling space is vast and defining a domain-specific language a priori is difficult, MATHMO leverages large language models in two key roles. First, as a generative sampler, the large language model samples framework descriptions and executable code for models and algorithms based on the problem description and context. Second, as a surrogate model, the large language model predicts the objective performance metrics of candidate model-algorithm pairs and acts as a subjective evaluation surrogate model to estimate subjective qualities (e.g., interpretability), thereby incorporating subjective preferences into the search process.

3. Specific Implementation Workflow: At the upper level, the system initializes by generating candidate frameworks using a large language model and calculates an optimistic performance estimate for each framework using Pareto Upper Confidence Bound to select the next framework for exploration. At the lower level, after a framework is selected, the large language model samples a set of candidate model-algorithm pairs. Then, the large language model surrogate predicts their objective performance, combined with predictions from the subjective evaluation surrogate. Selection is based on maximizing the estimated hypervolume, favoring sets that cover a larger dominated region relative to the reference point. After evaluation, the results update the history, and the process iterates. The entire workflow is implemented via prompt engineering, integrating the problem description, framework context, and historical examples.

### Further details

1. The paper mentions four real-world tasks (two predictive, two prescriptive) to validate MATHMO's effectiveness, but the main text does not provide specific details; reference to the appendix or future work may be necessary.
2. The method relies on prompt engineering for large language models; specific prompt templates are in the appendix, which is crucial for reproduction and adaptation.
3. The implementation details of the subjective evaluation surrogate model (MOSE) are sparse; how subjective quality is quantified (e.g., via natural language feedback) may require further elaboration.

### Related work

This paper is related to automated machine learning (AutoML) but extends its scope; it is closely related to research on using large language models for mathematical formula generation but removes the assumption of a presupposed framework; it also draws upon multi-objective optimization and Bayesian optimization techniques.

### Limitations and open questions

Limitations include: the use of large language models may introduce bias or uncertainty, affecting search reliability; the method has high computational cost, relying on large language model inference; quantifying subjective evaluation remains challenging and may depend on specific prompts or datasets. Future work could explore more efficient search strategies, reduce reliance on large language models, or extend the method to a wider range of modeling domains.

### Research directions

Does it help to select a modeling family before optimizing its details? Measure performance with and without an independent evaluator so that the proposer cannot reward its own modeling assumptions.
