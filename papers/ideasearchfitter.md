---
id: ideasearchfitter
title: Iterated agent for symbolic regression
authors:
- Zhuo-Yang Song
- Zeyu Cai
- Shu-Tao Zhang
- Jiashen Wei
- Jichen Pan
- Shi Qiu
- Qing-Hong Cao
- Tie-Jiun Hou
- Xiaohui Liu
- Ming-xing Luo
- Hua Xing Zhu
- IdeaSearch Collaboration
publication_year: 2026
venue: Communications in Theoretical Physics
status: journal
paper_type: method
primary_category: search
tags:
- evolutionary-search
- program-search
llm_roles:
- generator
arxiv: '2510.08317'
preprint_year: 2025
revised: null
doi: 10.1088/1572-9494/aea105
paper_url: https://ctp.itp.ac.cn/EN/10.1088/1572-9494/aea105
code_url: https://github.com/IdeaSearch/IdeaSearch-framework
dataset_url: null
---

# Iterated agent for symbolic regression

## Overview

IdeaSearchFitter uses natural-language rationales and language-model proposals as evolutionary operators. The paper discusses both benchmark regression and parametrizations of parton distributions.

## Evidence and interpretation

Assess extrapolation, parameter constraints and physical interpretation separately. The linked IdeaSearch repository is a general framework; availability of every experiment-specific configuration has not been established.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

1. Traditional symbolic regression methods face the core challenges of combinatorial explosion and overfitting. Popular genetic programming methods (e.g., PySR, Operon) perform evolutionary search on syntactic expression trees via random mutation and crossover. While elegant and widely used, they have fundamental limitations: combinatorial explosion makes exhaustive exploration infeasible, even with modern hardware; unconstrained syntactic mutations easily produce overly complex forms that capture spurious correlations, leading to low training error but poor generalization and low interpretability. This creates a fundamental trade-off where accuracy often demands higher complexity, which in turn harms understandability and the ability to reflect true scientific mechanisms.

2. Existing improved methods remain constrained by their search paradigm and prior constraints. Recent progress has partially mitigated these issues through multi-objective optimization, domain-informed priors, and neural network-guided search. For example, PySR exposes the Pareto frontier for user selection, and AI-Feynman incorporates dimensional analysis and heuristic templates to favor compact, unit-consistent forms. However, these methods are still limited: pure syntactic search (e.g., Operon) can be irrelevant in specific domain contexts; rigid priors may overlook complexities present in real data. Together, they highlight a critical gap: not just *how* to search, but *where* to search—the hypothesis space itself must be semantically bounded to favor expressions that are not only mathematically valid but also conceptually coherent with domain knowledge.

3. There is a lack of effective semantic guidance mechanisms to balance exploration and interpretability. Although prior work has attempted to integrate priors, designing a semantic operator that can automatically navigate a scientifically coherent hypothesis space is extremely difficult. This leads to inefficiency in existing tools for discovering mechanism-aligned, interpretable models, especially when dealing with real-world data characterized by high noise, small sample sizes, or high dimensionality. For instance, AI-Feynman often fails on PMLB datasets due to incompatible neural network preprocessing, and while Operon occasionally achieves slightly lower normalized mean squared error, it often does so at the cost of higher complexity, harming interpretability.

### Illustrative example

For an object moving a distance $r$ along constant acceleration $g$, the sketch $v_1=v_0+gr$ adds terms with incompatible units. A work–energy argument suggests $v_1^2=v_0^2+2gr$ instead. For nonnegative radicand, the speed is $\sqrt{v_0^2+2gr}$; this does not determine the sign of velocity. A rationale helps propose the sketch, but parsing and scoring it in the island search do not validate the rationale.

### Workflow

![ideasearchfitter — IdeaSearchFitter](../images/IdeaSearchFitter.png)

*Source: [paper](https://arxiv.org/abs/2510.08317), Figure 1 (as numbered in the archived illustration).*

1. Preprocessing and Context Construction: Integrates structured metadata (e.g., variable names, units, user-provided domain priors) with numerical data and its uncertainty. Leverages a large language model to expand this into a rich, internally consistent context summary, computes key diagnostic indicators, and ultimately synthesizes a dynamic prompt to provide initial information and high-quality seeds for the evolutionary loop.
2. Large Language Model-Driven Candidate Generation: Operates through a two-stage hypothesis agent. First, a proposal generator large language model, conditioned on the current context and snapshots of top ideas, produces a short natural language principle and one or more symbolic expression sketches. Subsequently, an extractor large language model converts the sketch into a single canonical, parseable symbolic expression, accompanied by metadata such as suggested parameter names, initial bounds, and implied units, to guide subsequent generation and parsing.
3. Multi-Island Evolutionary Search: Distributes candidate ideas across multiple independently evolving islands. Each island uses the large language model as the core mutation operator (traditional tree mutation and crossover are disabled in this experiment). Diversity is induced by controlling large language model generation, utilizing heterogeneous backends, seeding from different prior ideas, and conditioning on island-specific contexts. Islands are periodically repopulated with the global best ideas to facilitate idea migration and prevent premature convergence.
4. Evaluation and Archiving: Evaluates the fit quality of each generated symbolic expression to the data using a simplified chi-squared per degree of freedom statistic, while also counting the number of expression tree nodes to measure structural complexity. Evaluated ideas are stored in a database, and each island's population is updated based on fit quality and complexity.
5. Pareto Frontier Construction and Post-Processing: Upon search completion (or user interruption), constructs a Pareto frontier along two axes: fit quality (chi-squared per degree of freedom) and structural complexity (canonical node count of the expression tree). Generates a compact, actionable report including the natural language principle for each surviving idea, parameter estimates with uncertainties, unit checks, and diagnostic plots (e.g., training/validation residuals, simple extrapolation checks), providing users with a set of interpretable candidate models that trade off accuracy and complexity.

### Method details

The core of the method section is the IdeaSearchFitter framework, which uses semantic as well as syntactic information by integrating large language models as semantic operators into evolutionary search. The method flow mainly includes three stages: preprocessing, evolutionary search loop, and post-processing. Key modules include the hypothesis agent, multi-island architecture, and Pareto frontier selection.

1. Preprocessing and Dynamic Prompt Generation: The framework first integrates two complementary information streams to construct a dynamic prompt. One stream processes structured metadata and user-provided domain priors (e.g., boundary conditions), which are expanded by a large language model into a rich, internally consistent context summary. The other stream ingests numerical data and its uncertainty, computing key diagnostics and a lightweight report. These two streams are fused into a single context prompt, fed to the generation agent. A key innovation is that, each cycle, this prompt is augmented with snapshots of the current top ideas, providing the large language model with high-quality, evolving seeds to guide the search towards more promising regions.

2. Large Language Model-Driven Evolutionary Search Loop: The search is implemented as a multi-island evolutionary process, where the mutation operator is deliberately centered on the large language model. In the reported experiments, all new symbolic candidates are proposed by the large language model agent; traditional tree mutation and crossover operators are available in the codebase but are disabled here. Therefore, diversity is induced by controlling large language model generation, utilizing heterogeneous large language model backends, seeding from different prior ideas, and conditioning on island-specific contexts. Each candidate is produced by a two-stage hypothesis agent: the proposal generator large language model first generates a short natural language principle and one or more sketch expressions; the extractor large language model then converts the sketch into a single canonical, parseable symbolic expression, along with metadata like suggested parameter names, initial bounds, and implied units. This decomposition enables broad semantic exploration while enforcing syntactic validity and normalization. Each island evolves its ideas independently, and islands are periodically repopulated with the global best ideas to promote migration and prevent premature convergence.

3. Post-Processing and Pareto Frontier Selection: Upon search completion, the archive is analyzed to produce a compact, actionable report. The main post-processing step is constructing a Pareto frontier on two axes: fit quality (simplified chi-squared per degree of freedom) and structural complexity (canonical node count of the expression tree). The reported Pareto set is presented alongside the natural language principle for each surviving idea, parameter estimates with uncertainties, unit checks, and diagnostic plots (e.g., training/validation residuals, simple extrapolation checks). This Pareto-driven report provides human experts with a set of interpretable candidate models that trade off accuracy and complexity, leaving further manual refinement to domain experts as needed. In terms of optimization, the framework jointly optimizes accuracy, complexity, and interpretability through multi-objective evolutionary search, where the semantic guidance of the large language model biases which structures are considered. Section 4.2 examines parton distributions as an application.

### Further details

The framework has been integrated into the broader iterative agent framework IdeaSearch, which is publicly available and supports diverse physics applications beyond symbolic regression.
The experimental section not only evaluates performance but also uses the framework to dynamically assess the reasoning phenotypes of large language models in complex iterative searches, providing a new method for evaluating the diversity of problem-solving strategies in large language models.
On real-world PMLB datasets and high-energy physics parton distribution function applications, the framework demonstrates the ability to discover mechanism-aligned models, such as identifying logarithmic memory effects in agricultural yields or mechanistic separation dynamics in supernova light curves.

### Related work

It is related to genetic programming methods (e.g., PySR, Operon) and physics-aware methods (e.g., AI-Feynman), but distinguishes itself by introducing large language model semantic guidance. It is inspired by FunSearch and AlphaEvolve, but focuses on symbolic regression and designs a specific two-stage hypothesis agent and multi-island evolutionary loop.

### Limitations and open questions

The framework currently relies entirely on large language models for candidate generation, with traditional tree mutation and crossover disabled, which might limit search diversity in some cases; future work could explore hybrid configurations.
The use of large language models introduces computational cost and API dependency, potentially affecting scalability and offline applicability; future work needs to optimize efficiency and explore lightweight alternatives.
On some highly variable real-world datasets, the framework failed to produce equally effective expressions, indicating challenges in handling extreme noise or high-dimensional data; future work could enhance adaptive prompting and prior integration.

### Research directions

Compare rationales with shuffled descriptions while holding evolutionary operators fixed. Does a change on the error–complexity frontier also help a domain expert distinguish two models?
