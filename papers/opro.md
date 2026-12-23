---
id: opro
title: Large Language Models as Optimizers
authors:
- Chengrun Yang
- Xuezhi Wang
- Yifeng Lu
- Hanxiao Liu
- Quoc V Le
- Denny Zhou
- Xinyun Chen
publication_year: 2024
venue: ICLR
status: conference
paper_type: method
primary_category: related
tags:
- optimization
- prompting
llm_roles:
- optimizer
arxiv: '2309.03409'
preprint_year: 2023
revised: '2024-04-15'
doi: null
paper_url: https://proceedings.iclr.cc/paper_files/paper/2024/hash/3339f19c5fcee3ad74502947a32be9e6-Abstract-Conference.html
code_url: https://github.com/google-deepmind/opro
dataset_url: null
---

# Large Language Models as Optimizers

## Overview

OPRO prompts a language model with previous candidates and scores to propose new solutions. Prompt optimization is one application; the method does not require an expression grammar.

## Evidence and interpretation

When reusing this loop for SR, reserve observations that never enter the feedback prompt. Training-set prompt accuracy should not be compared with equation recovery.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

1. Limitations of Traditional Optimization Methods: Existing work, such as gradient-based algorithms, faces challenges in gradient-free scenarios, while heuristic methods (e.g., genetic algorithms) require customization for specific problems and lack generality. In prompt optimization, human-designed prompts rely on trial and error, are inefficient, and struggle to find optimal solutions; existing automatic prompt generation methods (e.g., editing based on natural language feedback) typically modify only a single prompt or require semantic consistency, failing to fully leverage the complete optimization trajectory for systematic exploration.

2. Underexplored Potential of LLMs for Optimization: Although LLMs excel in natural language understanding, research on their use as general-purpose optimizers is insufficient. Prior work mainly focuses on LLM applications in specific tasks (e.g., code generation or question answering), without systematically exploring their ability to handle continuous and discrete optimization problems through natural language descriptions, especially balancing exploration and exploitation in black-box settings.

3. Technical Implementation Challenges: During optimization, LLMs are sensitive to context; low-quality solutions can affect generation stability. Additionally, the context window length limits the description of large-scale problems (e.g., high-dimensional linear regression or multi-node traveling salesman problems), causing optimization to easily fall into local optima or fail to converge. These factors restrict the direct application of OPRO in complex scenarios.

### Illustrative example

In the GSM8K prompt experiment, a meta-prompt contains previous instructions and their training scores. The paper reports 80.2% test accuracy for a PaLM 2-L-IT proposal versus 71.8% for the step-by-step baseline, a difference of 8.4 percentage points in that comparison.

### Workflow

![opro — OPRO](../images/OPRO.png)

*Source: [paper](https://proceedings.iclr.cc/paper_files/paper/2024/hash/3339f19c5fcee3ad74502947a32be9e6-Abstract-Conference.html), Figure 2 (as numbered in the archived illustration).*

1. Construct Meta-Prompt: Combine the optimization problem description, historical solutions and their scores (sorted in ascending order), and task examples (e.g., input-output pairs for prompt optimization) into a natural language prompt, serving as input to the optimizer LLM.
2. Generate New Solutions: Based on the meta-prompt, the optimizer LLM generates multiple candidate solutions (e.g., new linear regression coefficients, traveling salesman paths, or prompt instructions), balancing exploration and exploitation by adjusting the sampling temperature.
3. Evaluate Solutions: Use the objective function (e.g., mean squared error, path length, or training accuracy) to evaluate the performance score of the new solutions, forming solution-score pairs.
4. Update Meta-Prompt: Add the new solutions and their scores to the historical optimization trajectory, replacing or sorting them to maintain context length, providing updated context for the next optimization round.
5. Iterative Optimization: Repeat the generate-evaluate-update steps until no better solution can be generated or the maximum number of steps is reached, finally outputting the solution with the highest score in the history.

### Method details

1. Core Design of the OPRO Framework: The core of OPRO is using an LLM as the optimizer, with its method flow based on iterative prompting. At each step, the optimizer LLM receives a meta-prompt containing two key pieces of information: the optimization problem description (in natural language, including the objective function and constraints) and the optimization trajectory (historical solutions and their scores, sorted in ascending order). For example, in prompt optimization, the meta-prompt provides task examples (e.g., math problem input-output pairs) and meta-instructions (e.g., "Generate a new instruction that achieves higher accuracy"). The LLM generates new solutions based on this context, and then an evaluator (e.g., another LLM or a mathematical function) computes the scores. The new solution-score pairs are added back to the meta-prompt to update the trajectory. The entire process requires no gradient computation, achieving black-box optimization solely through natural language interaction.

2. Key Modules and Strategies: The method involves several key modules to enhance performance. The meta-prompt design allows the LLM to understand the task and leverage historical patterns; the solution generation phase improves stability by generating multiple solutions (e.g., up to 8 per step) and balances exploration and exploitation by adjusting the sampling temperature (low temperature encourages exploiting good solutions, high temperature promotes exploring new regions). In prompt optimization, position insertion strategies (e.g., Q_begin, Q_end, A_begin) are introduced to adapt to different LLMs (pre-trained or instruction-tuned). The management of the optimization trajectory retains only high-scoring solutions to save context length, ensuring the LLM can focus on promising directions.

3. **Tasks.** The authors consider small instances of linear regression and the traveling salesman problem, then compare optimized instructions on GSM8K and Big-Bench Hard. Changing the optimizer or scoring model changes the experiment.

### Further details

1. The experimental setup uses various LLM combinations (e.g., PaLM 2-L, GPT series), demonstrating the model-agnostic nature of the method, but performance differences indicate that the optimizer LLM's capability affects results; for example, GPT-4 performs better than other models on the traveling salesman problem.

2. The paper mentions limitations, such as the context window restricting large problem sizes and the tendency to fall into local optima on rugged optimization landscapes, suggesting future improvements in meta-prompt compression or integration of external search strategies.

3. The code is open-sourced on GitHub, facilitating reproduction and extension, but reliance on API access may limit practical deployment, requiring consideration of cost and control.

### Related work

It is related to automatic prompt generation work, such as Zhou et al. (2022b) on zero-shot prompt generation and Pryzant et al. (2023) on natural language feedback editing. However, OPRO distinguishes itself by leveraging the complete optimization trajectory for iterative optimization. In mathematical optimization, it compares traditional heuristic algorithms (e.g., nearest neighbor insertion) and neural network-based TSP methods, highlighting its advantage of requiring no training.

### Limitations and open questions

Main shortcomings include: the context length limitation hinders application to large-scale problems; optimization stability is affected by initial solutions and LLM sensitivity, potentially leading to variance; and it easily falls into local optima on complex landscapes. Future work could explore meta-prompt compression techniques, integrate external search algorithms (e.g., evolutionary strategies) to enhance exploration, extend to higher-dimensional or dynamic optimization tasks, and investigate more efficient evaluation strategies to reduce computational costs.

### Research directions

Can a history of failed prompts help when scores are noisy? Repeat scoring on an independent split before promoting a prompt into the next search round.
