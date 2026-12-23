---
id: llm-pisr
title: Knowledge integration for physics-informed symbolic regression using pre-trained large language models
authors:
- Bilge Taskin
- Wenxiong Xie
- Teddy Lazebnik
publication_year: 2026
venue: Scientific Reports
status: journal
paper_type: method
primary_category: priors
tags:
- domain-knowledge
- physics-informed
llm_roles:
- prior
arxiv: '2509.03036'
preprint_year: 2025
revised: null
doi: 10.1038/s41598-026-35327-6
paper_url: https://doi.org/10.1038/s41598-026-35327-6
code_url: https://github.com/bilgesi/SR-LLM-Integration
dataset_url: null
---

# Knowledge integration for physics-informed symbolic regression using pre-trained large language models

## Overview

The authors use pretrained language models to introduce domain knowledge into physics-informed regression. Suggestions affect the search before numerical comparison.

## Evidence and interpretation

For free fall from rest, $v=\sqrt{2gh}$ describes speed for $g,h\ge0$ without drag. The authors compare DEAP, gplearn and PySR with Falcon, Mistral and Llama 2. Their early-stopping rule uses less than 0.1% improvement over three generations. A plausible prompt does not check the initial conditions, units or sign convention.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

1. Existing methods for Physics-Informed Symbolic Regression (PiSR) typically require manual integration of domain knowledge, for instance, through specialized formulations, handcrafted feature engineering, or custom constraints to achieve physical guidance. This limits the generality of the methods, making them primarily suitable for domain experts and difficult to transfer across different physical domains. For example, many PiSR methods rely on hardcoded physical rules or symmetries, lacking flexibility, and may perform poorly with noisy data or complex nonlinear systems.

2. Traditional symbolic regression methods (e.g., those based on genetic algorithms, sparse regression, or deep learning) often rely solely on data fitting error and complexity penalties when exploring the expression space, neglecting physical plausibility. This can lead to discovered equations that fit the data mathematically well but are physically meaningless, such as being dimensionally inconsistent or violating fundamental conservation laws. Although some advanced methods (e.g., AI Feynman or EQL) attempt to incorporate physical insights, they typically require substantial domain expertise to design the model structure or loss function.

3. Recent attempts to combine Large Language Models (LLMs) with symbolic regression (e.g., work by Sharlin and Josephson) mostly use LLMs as pipeline tools, such as generating or refining expressions before or after the search, rather than deeply integrating them into the optimization process. These methods may not fully leverage the LLM's contextual understanding to guide the search in real-time and often rely on iterative feedback, leading to high computational costs. Furthermore, existing methods lack systematic exploration of prompt engineering and scoring consistency, potentially leading to unstable or irreproducible results.

### Illustrative example

A model for speed given drop height might predict $v=gh$, which has units of speed squared. The candidate $v=gt$ is dimensionally consistent for a time-based experiment but requires a different input. A prompt can ask a model to distinguish these cases when scoring dimensional consistency, simplicity and physical plausibility. The score is a heuristic, not a units checker.

### Workflow

![llm-pisr — LLM-SR-knowledge-integration](../images/LLM-SR-knowledge-integration.png)

*Source: [paper](https://doi.org/10.1038/s41598-026-35327-6), Figure 1 (as numbered in the archived illustration).*

1. Data and Problem Setup: Given a dataset from a physical system (e.g., velocity vs. height data for free fall), the goal is to find a symbolic expression that fits the data and adheres to physical constraints. The system initializes a symbolic regression model (e.g., PySR) and a pre-trained LLM (e.g., Mistral 7B).
2. Loss Function Construction: A composite loss function L = w1*e + w2*s + w3*c is designed, where e is the mean squared error between predictions and data, s is the number of nodes in the expression tree (measuring complexity), and c is the LLM's score for the candidate equation based on physical knowledge (obtained via a prompt; a lower score indicates worse physical consistency). The weights w1, w2, w3 are adjustable and sum to 1.
3. Optimization and Search: The symbolic regression algorithm searches the expression space (e.g., via genetic algorithm selection, crossover, mutation), calculating the loss L for each candidate equation. The LLM part, using a deterministic prompt (temperature set to 0), returns scores for the equation's dimensional consistency, simplicity, and physical realism, which are normalized into the c term.
4. Iteration and Early Stopping: The optimization process is repeated for multiple generations (e.g., 50). If the best loss improves by less than 0.1% for three consecutive generations, the process stops early to prevent overfitting and save computational resources.
5. Output and Evaluation: The final symbolic expression with the minimum loss is output. Its performance is evaluated using metrics like Mean Absolute Error (MAE) and coefficient of determination (R²), and it is compared to the true physical equation using expression tree distance.

### Method details

The core of the proposed method is integrating a pre-trained Large Language Model (LLM) into the loss function of Physics-Informed Symbolic Regression (PiSR) to automate domain knowledge integration. The specific process and key modules are as follows:

1. Loss Function Design and LLM Score Integration:
The authors propose a composite loss function L = w1*e + w2*s + w3*c, where e is the mean squared error (measuring data fit), s is the number of nodes in the expression tree (measuring complexity), and c is the LLM's physics knowledge-based scoring term. The weights w1, w2, w3 are adjustable and sum to 1. The LLM score c is obtained via a prompt, based on three metrics: dimensional consistency (dim_corr), simplicity (simp), and physical realism (sim). The LLM returns a three-element list [c1, c2, c3], and the final c = 1 - (c1 + c2 + c3)/3, where a lower score indicates worse physical consistency. This method treats physical constraints as optimizable soft constraints, avoiding manual hardcoding.

2. Prompt Engineering and LLM Configuration:
To ensure the reliability and consistency of the scoring, the authors carefully designed the prompt. Key design principles include: setting temperature to zero for deterministic output; using a "### ROLE" section to clearly define the LLM's scientific reasoning role; clearly defining the three scoring metrics in a "### METRICS" section, accompanied by examples (e.g., classical kinematic equations) to anchor the logic; and forcing the output to be a Python list format to minimize extraneous text. The experiments used three open-source LLMs (Mistral 7B, Llama 2 7B, Falcon 7B), all deployed locally to avoid API dependency and data privacy issues. This configuration makes scores comparable across different models and reduces the impact of random noise.

3. Symbolic Regression Algorithm and Optimization Strategy:
The method is implemented on three popular genetic algorithm-based symbolic regression tools (DEAP, gplearn, PySR) to demonstrate generality. Common settings include: population size 100, 50 generations, operator set (+, -, ×, ÷, exp, log, sin, cos). Specific optimization details vary by tool: PySR uses Huber loss and complexity penalty; DEAP controls crossover probability (0.05), mutation probability (0.01), and maximum tree depth (8); gplearn applies a significant complexity penalty. Additionally, early stopping limits computation; its effect on generalization requires separate evaluation. The search process explores the expression space through genetic operations (selection, crossover, mutation), while the LLM score guides the search direction in real-time.

4. Experimental Validation and Ablation Analysis:
The method is comprehensively evaluated on three physical scenarios (free fall, simple harmonic motion, damped wave), generating synthetic data with added Gaussian noise to simulate real-world conditions. Experiment types include: benchmarking (comparing performance with and without LLM integration), prompt knowledge integration experiments (exploring the impact of different prompt contents, such as no information, data column descriptions, experimental descriptions, or the true equation), and noise robustness tests. Evaluation metrics cover Mean Absolute Error (MAE), Mean Squared Error (MSE), coefficient of determination (R²), and expression tree distance. Results are averaged over 25 repetitions to ensure statistical robustness.

### Further details

1. The experimental section provides a detailed comparison of the combined performance of three LLMs (Mistral, Llama 2, Falcon) and three symbolic regression tools (DEAP, gplearn, PySR), demonstrating the method's generality and robustness, but does not offer specific performance rankings or in-depth analysis of the optimal configuration.

2. The authors emphasize the importance of prompt engineering, exploring the impact of different prompt contents (e.g., adding data descriptions or the true equation) on results through ablation experiments. This provides practical design guidelines for future research, but the exact prompt text is not fully shown in the main text.

3. The method relies on synthetic data experiments. Although it covers classical physics scenarios, its application to real-world data or more complex physical systems (e.g., fluid dynamics or quantum mechanics) remains to be validated, which could be a direction for future work.

### Related work

This paper is closely related to research on Physics-Informed Symbolic Regression (PiSR) and LLM-enhanced symbolic regression. Specifically, it cites methods like AI Feynman and EQL as representatives of PiSR, and works by Sharlin and Josephson (2025) and Merler et al. (2024) as prior attempts to combine LLMs with symbolic regression, but notes that these methods mostly use LLMs for pipeline-based generation or optimization, rather than deep integration into the loss function.

### Limitations and open questions

Main limitations include: the method heavily relies on prompt engineering, where different prompts can lead to performance fluctuations, lacking an automatic prompt optimization mechanism; experiments are based on synthetic data and classical physics scenarios, so generalization to more complex or real-world data is unverified; LLM scoring may be affected by biases in its training data, limiting the accuracy of physical evaluation; computational cost is high due to the frequent need to call the LLM for scoring. Future work could explore adaptive prompt learning, extension to broader scientific domains (e.g., biology or chemistry), and the development of more efficient LLM integration strategies to reduce computational overhead.

### Research directions

Which LLM suggestions can be compiled into checkable constraints? Compare a prompt-only intervention with a validated penalty in the loss and report the cost of manual screening.
