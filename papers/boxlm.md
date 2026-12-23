---
id: boxlm
title: Automated Statistical Model Discovery with Language Models
authors:
- Michael Y. Li
- Emily Fox
- Noah Goodman
publication_year: 2024
venue: ICML
status: conference
paper_type: method
primary_category: related
tags:
- statistical-modeling
- model-criticism
llm_roles:
- generator
arxiv: '2402.17879'
preprint_year: 2024
revised: '2024-06-22'
doi: null
paper_url: https://proceedings.mlr.press/v235/li24v.html
code_url: null
dataset_url: null
---

# Automated Statistical Model Discovery with Language Models

## Overview

BoxLM uses language models to propose statistical models and revise them in light of model criticism. The output can be a probabilistic program rather than a single closed-form regression equation.

## Evidence and interpretation

On the example with ages and lengths of 27 dugongs, separate posterior predictive checks from recovery of a true process. Comparisons with SR should account for the choices of likelihood and priors.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Illustrative example

For the dugong growth data, the authors examine how metadata changes the proposed model. A von Bertalanffy curve links age to an asymptotic length. Compare this biological interpretation with an empirical growth curve using predictive checks rather than treating a close fit as identification of the growth mechanism.

### Workflow

![boxlm — BoxLM](../images/BoxLM.png)

*Source: [paper](https://proceedings.mlr.press/v235/li24v.html), Figure 1 (as numbered in the archived illustration).*

1. Model Construction Step: The language model, based on the dataset, metadata, examples of previous high-scoring programs, and natural language feedback, generates new probabilistic programs as candidate models, utilizing in-context learning and chain-of-thought to improve proposal quality.
2. Model Fitting Step: Automatic inference is performed on the generated probabilistic programs using a probabilistic programming library (e.g., pymc), computing posterior distributions via methods such as Markov Chain Monte Carlo, thereby decoupling modeling from inference.
3. Model Criticism Step: Based on model fitting results (e.g., ELPD LOO scores) and posterior predictive statistics, the language model acts as a critic to generate natural language feedback, summarizing model strengths and weaknesses and proposing directions for improvement.
4. Feedback Update Step: The best program, posterior predictive statistics, and natural language feedback are integrated into the prompt to update the language model's context, guiding the next round of model construction and forming an iterative optimization loop.

### Method details

The core of the method in this paper is integrating language models into the Box's Loop framework to achieve automated statistical model discovery. The method consists of three key steps: model construction, model fitting, and model criticism, each fully leveraging the capabilities of language models.

1. Model Construction Step: The language model (e.g., GPT-4V) acts as a proposer, generating probabilistic programs based on multimodal inputs (dataset, metadata, examples of previous high-scoring programs, and natural language feedback). Through in-context learning, the language model learns modeling strategies from examples and uses chain-of-thought to generate intermediate reasoning steps, such as reflecting on data properties, drafting high-level modeling approaches, and hypothesizing tests, thereby improving program quality. The temperature is set to 0.7 to balance exploration and exploitation, with m proposals per round, and the search is guided by selecting the best k programs as examples for the next round.

2. Model Fitting Step: General inference is performed on the generated probabilistic programs using a probabilistic programming language (e.g., pymc), automatically assigning Markov Chain Monte Carlo samplers (e.g., Hamiltonian Monte Carlo) to compute posterior distributions. This step decouples modeling from inference, with the language model focusing on model structure construction while external tools handle computationally intensive inference, similar to augmented language models using tool use (e.g., Python interpreters).

3. Model Criticism Step: The language model acts as a critic, generating natural language feedback based on model fitting results (e.g., ELPD LOO scores) and posterior predictive statistics (e.g., mean and variance). The criticism process selects the top d programs from the current round as examples to avoid long-context issues and employs a state-space update method to integrate historical information. The feedback drives the next round of model revision, such as suggesting the use of the von Bertalanffy growth function or setting informative priors, thereby forming a self-reinforcing loop. The entire process (termed BoxLM) is validated in three experimental settings: constrained DSL search, open-space probabilistic model discovery, and expert model improvement based on natural language constraints.

### Further details

The experimental section covers three common usage scenarios: searching for Gaussian process kernels in a constrained DSL, constructing probabilistic programs in an open space, and improving expert models based on natural language constraints, validating the generality of the method.

Through ablation experiments on simulated datasets and by removing metadata, the impact of language models using domain knowledge is analyzed, and concerns about data leakage are mitigated.

The real-data examples include eight schools, dugong growth, surgical outcomes and peregrine falcon counts. Evaluate each against its own expert model. The authors report that removing metadata improved performance on the peregrine dataset.

### Related work

It is related to the Automatic Statistician, but this method does not require a predefined DSL; it is connected to work on language models in inductive reasoning and tool use (e.g., Wang et al., 2024; Gao et al., 2023), but focuses on statistical modeling and probabilistic program generation.

### Limitations and open questions

The method relies on the performance of the language model and may be affected by training data bias and context length limitations; the selection strategy in the criticism step (e.g., example selection) may impact search efficiency, and future work could explore more complex feedback mechanisms.

The experiments are primarily based on specific datasets and language models (e.g., GPT-4V), and generalization to broader domains or resource-constrained environments requires further validation.

The expression and processing of natural language constraints are still relatively preliminary; future research could investigate how to more precisely formalize domain knowledge or incorporate multimodal inputs to improve the accuracy and interpretability of model discovery.

### Research directions

Can a model critic exploit useful metadata without simply selecting the familiar textbook model? Compare the same observations with correct, missing and deliberately uninformative metadata.
