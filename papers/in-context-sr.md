---
id: in-context-sr
title: In Context Learning and Reasoning for Symbolic Regression with Large Language Models
authors:
- Samiha Sharlin
- Tyler R. Josephson
publication_year: null
venue: arXiv
status: preprint
paper_type: analysis
primary_category: search
tags:
- in-context-learning
- prompting
llm_roles:
- generator
arxiv: '2410.17448'
preprint_year: 2024
revised: '2026-04-16'
doi: null
paper_url: https://arxiv.org/abs/2410.17448
code_url: https://github.com/ATOMSLab/LLMsforSR
dataset_url: https://github.com/ATOMSLab/LLMsforSR/tree/master/datasets
---

# In Context Learning and Reasoning for Symbolic Regression with Large Language Models

## Overview

The authors compare prompting and iterative reasoning for adsorption models and rough-pipe flow. The Langmuir examples have reference forms; the Nikuradse data do not supply a known target equation.

## Evidence and interpretation

For the latter case compare error and complexity, not a symbolic recovery rate. Context can guide a proposal without making a complex target identifiable.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

1. Limitations of Traditional SR Methods: Existing symbolic regression methods primarily rely on techniques like genetic algorithms, MCMC sampling, or mathematical programming. While effective at searching the expression space, they generally lack the ability to integrate domain knowledge and reasoning. For example, genetic programming methods (e.g., PySR) mainly perform local search based on syntactic similarity, making it difficult to incorporate prior scientific knowledge, leading to an "exploration bottleneck" in the search space and an inability to effectively discover semantically relevant but structurally complex expressions. Furthermore, these methods often require expert-crafted software to incorporate constraints (e.g., shape constraints, dimensional consistency), a process that is cumbersome and inflexible.

2. Shortcomings of Existing LLM-Enhanced Methods: Recent research has begun exploring the use of LLMs to replace or assist genetic programming operators (e.g., initialization, crossover, mutation). However, these methods typically limit the context to a list of previously generated expressions, failing to fully utilize the data and natural language descriptions of the scientific background. For instance, the work by Meyerson et al. had the LLM simulate an evolutionary algorithm, but the contextual information was limited, and external numerical optimization was not systematically integrated, making the LLM unreliable and inefficient for constant fitting. Additionally, these methods lack mechanisms to promote step-by-step reasoning in the model, often leading to redundant or meaningless expressions.

3. Challenge of Integrating Data and Background: Scientific data is often noisy and closely tied to theory, but traditional methods struggle to balance data fitting with scientific consistency during the search. For example, in the Hubble's law dataset, noise can mislead the search, and existing LLM methods that rely solely on data patterns might generate overly complex or physically implausible expressions. This paper attempts to address this issue through natural language context and the scratchpad mechanism, but how to design prompts to avoid bias (e.g., expression imitation caused by examples) and effectively utilize background remains an open challenge.

### Illustrative example

Giving the semimajor axis $a$ and orbital period $T$ their physical names may suggest $T^2\propto a^3$ for a fixed central mass and negligible satellite mass. Compare that prompt with one containing only anonymous columns. An earlier power-law proposal could reflect recall of Kepler's law rather than inference from noisy data.

### Workflow

![in-context-sr — inContext-learning-reasoning-4-SR](../images/inContext-learning-reasoning-4-SR.png)

*Source: [paper](https://arxiv.org/abs/2410.17448), Figure 2 (as numbered in the archived illustration).*

1. Initial Prompt and Expression Generation: The dataset (optionally including a natural language description of the scientific background) is input to the LLM (GPT-4 or GPT-4o), instructing it to generate mathematical expressions without optimizing parameters. The output is typically in LaTeX or Python string format.
2. External Numerical Optimization and Evaluation: The generated expressions are parsed using Python. Numerical optimization of the constants within the expressions is performed using SciPy (employing Nelder-Mead and basin-hopping methods). The Mean Squared Error (MSE) and complexity are calculated for each expression.
3. Result Feedback and Iterative Prompting: The optimized expression results (sorted by MSE) are fed back to the LLM in JSON format. The LLM is asked to propose new expressions based on previous results, optimizing both loss and complexity, forming a feedback loop.
4. Context Management and Pruning: During the iteration process, an external history of expressions is maintained. Pareto front selection is used to retain the best-performing expressions, and redundant or low-quality expressions are pruned to control the context window length, avoid hallucinations, and manage costs.
5. Scratchpad Integration and Reasoning Guidance: The prompt instructs the LLM to split its output into two parts: first, record preliminary analysis and observations of the data and background in a scratchpad, and then provide the final expression conclusion. This slows down the reasoning process and improves the quality of generation.

### Method details

The core of the proposed method is an iterative workflow combining LLM in-context learning with external numerical optimization, focusing on prompt engineering, the scratchpad mechanism, and context integration.

1. Workflow Design and Iterative Optimization: The system uses a two-stage prompting setup. The initial prompt tasks the LLM with generating expressions from the data (and optional scientific background) without fitting constants; expressions are output in LaTeX or Python string format. Subsequently, an external Python tool (SciPy) performs numerical optimization of the constants using Nelder-Mead and basin-hopping methods, calculating MSE and complexity. The optimized results, formatted as JSON, are fed back as input for iterative prompts, asking the LLM to propose new expressions based on previous performance, optimizing loss and complexity. The feedback loop runs for a fixed number of iterations. An external history of expressions is maintained, using Pareto front selection and pruning of redundant expressions to control context length and reduce hallucinations.

2. Prompt Engineering and Bias Control: To improve LLM output quality, the authors implemented several prompting strategies. First, to avoid bias introduced by examples (e.g., the LLM imitating given syntactic examples), a two-prompt setup is used: the initial prompt requests unbiased expression generation, while the iterative prompt provides previously generated examples as feedback. Second, to reduce syntax errors, the prompt for GPT-4o was adjusted to allow direct generation of Python strings instead of LaTeX. Furthermore, the prompt explicitly restricts the types of mathematical operators (e.g., basic binary operators +, -, *, /, or extended unary operators sqrt, log, exp) and prohibits generating implicit functions or excluding variables to guide the search space. To prevent redundant expressions (e.g., x+c1 and x-c1 are equivalent in symbolic regression), examples illustrating similarity were added to the prompt, but the issue was not fully resolved.

3. Scratchpad Mechanism and Scientific Context Integration: A key innovation is the introduction of the scratchpad technique, requiring the LLM to split its output into two parts: first, record preliminary analysis, observations, and reasoning steps about the data and background in a scratchpad, and then provide the final expression conclusion. This slows down the model's reasoning process, and experiments show a significant improvement in expression quality (e.g., faster discovery of target operators in Langmuir and Kepler datasets). Simultaneously, scientific background is integrated into the prompt in natural language form (e.g., background description for Kepler's law), aiming to align the equation search with scientific theory. Compared to traditional methods requiring custom software to add constraints, this natural language interface is more flexible and can incorporate fluid constraints like "consider the scientific background." Experiments show that context can sometimes counteract noisy data (e.g., Hubble dataset), but can also mislead the search (e.g., Bode dataset).

### Further details

1. Experimental Design Covering Multi-Domain Datasets: The authors tested five known scientific equations (e.g., Langmuir adsorption, Kepler's law) and one dataset without a known equation (pipe friction), covering different fields like chemistry and physics, enhancing the generalizability of the conclusions.

2. The authors compare GPT-4 with GPT-4o on adsorption and pipe-flow tasks. Differences on the dual-site Langmuir data do not establish a general ordering of reasoning ability.

3. Cost and Efficiency Trade-off: The workflow manages cost and context window by independently calling the LLM and pruning scratchpad text, but the computational overhead is not discussed in detail, which could be a consideration in practical deployment.

### Related work

This paper is related to the work by Meyerson et al. using LLMs to simulate genetic programming, but differs in being simpler (directly letting the LLM freely generate expressions) and expanding the context. It is also related to the work by Yang et al. using LLMs for linear regression, but this paper focuses on symbolic structure optimization, outsourcing constant fitting to SciPy. Furthermore, it shares similar goals with recent LLM-enhanced symbolic regression literature (e.g., LaSR) in integrating prior knowledge, but this paper emphasizes the natural language interface and reasoning mechanism more.

### Limitations and open questions

Limitations of this paper include: 1) The method does not surpass traditional symbolic regression programs on complex target equations, as the paper notes that LLMs still struggle to discover highly complex expressions in some cases; 2) Prompt engineering relies on manual tuning, lacking automated optimization, which may introduce bias and limit generalizability; 3) The redundant expression problem is not fully resolved; although mitigated by prompting, the LLM may still generate expressions that are equivalent in symbolic regression; 4) Experiments are primarily based on a small number of datasets; future work needs to scale to larger, more diverse benchmarks to verify robustness; 5) Cost and time efficiency are not deeply analyzed; the overhead of LLM calls and external optimization may limit practical application. Future work could explore adaptive prompting, combining symbolic simplification tools (e.g., SymPy), and multimodal context integration.

### Research directions

Does natural-language context help when the variables are anonymized? Use the same measurements, prompt budget and stopping rule for scientific and neutral descriptions.
