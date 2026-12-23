---
id: symbolic-r1
title: Finetuning Large Language Model as an Effective Symbolic Regressor
authors:
- Yingfan Hua
- Ruikun Li
- Jun Yao
- Guohang Zhuang
- Shixiang Tang
- Bin Liu
- Wanli Ouyang
- Yan Lu
publication_year: null
venue: arXiv
status: preprint
paper_type: method
primary_category: search
tags:
- fine-tuning
- formula-generation
llm_roles:
- generator
arxiv: '2508.09897'
preprint_year: 2025
revised: '2025-09-30'
doi: null
paper_url: https://arxiv.org/abs/2508.09897
code_url: null
dataset_url: null
---

# Finetuning Large Language Model as an Effective Symbolic Regressor

## Overview

Symbolic-R1 fine-tunes a language model for equation generation. Its training procedure uses feedback about formula form in addition to numerical behavior.

## Evidence and interpretation

Report form consistency separately from $R^2$. Two algebraically identical expressions may have different token sequences, and a structurally plausible expression can still have poor fitted constants.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

1. Existing LLM methods face bottlenecks in effectiveness and generalization for symbolic regression tasks. The paper points out that current LLM-based symbolic regression methods mainly rely on direct inference or prompt engineering, iteratively generating a large number of candidate equations and retaining the best one. This approach is essentially closer to exhaustive search than true reasoning, leading to low efficiency, with performance often plateauing slightly above random baselines and struggling with complex equation targets. The root cause is the inherent tension between pre-trained LLMs, which excel at approximate reasoning, and the high mathematical precision required by symbolic regression tasks. Minor symbolic deviations in LLM output (e.g., operator substitution or slight coefficient changes) can lead to error accumulation during equation evaluation, causing catastrophic drops in accuracy.

2. There is a lack of dedicated datasets for symbolic regression fine-tuning. Although fine-tuning is recognized as an effective strategy for injecting task-specific constraints and precise knowledge into LLMs, there was previously no large-scale, high-quality dataset specifically designed for symbolic regression fine-tuning. Existing symbolic regression benchmarks (e.g., Nguyen, SRbench) are either too small, lack clear training/testing splits, or have single evaluation metrics (usually focusing only on numerical fit), making them unsuitable for effective LLM model training and comprehensive evaluation. This constitutes a key obstacle to advancing the application of LLMs in the field of symbolic regression.

3. Traditional evaluation metrics have limitations and struggle to comprehensively measure model performance. Previous symbolic regression evaluations have mainly relied on numerical metrics (e.g., R², tolerance-based accuracy). However, these metrics have flaws: an equation with a structurally incorrect form but over-optimized coefficients can perform well on numerical metrics, thus masking its true formal error. This makes it impossible for the evaluation to distinguish between "numerically good but formally wrong" and "both numerically and formally correct" model outputs, hindering the guidance of models towards learning correct symbolic structures.

### Illustrative example

For dimensionless $x,y$ with $y>0$, compare $\sin x+\log y$ with $0.99\sin x+1.01\log y+0.001x$. On a small interval the added linear term can have little effect on the fit. Form-GRPO combines numerical reward with checks on syntax, form similarity and skeleton matching. Whether a near miss receives credit depends on normalization and on how constants are treated.

### Workflow

![symbolic-r1 — Finetuning-LLM](../images/Finetuning-LLM.png)

*Source: [paper](https://arxiv.org/abs/2508.09897), Figure 2 (as numbered in the archived illustration).*

1. Data and Benchmark Construction: First, over 148,000 diverse mathematical equations are generated programmatically, forming the SymbArena dataset. This process includes defining a symbol space, generating equations based on tree structures, performing uniqueness and complexity checks, and sampling numerical data for each equation. The dataset is explicitly divided into training and testing sets, and new evaluation metrics that consider both numerical accuracy and formal consistency are introduced.
2. Two-Stage Model Training: The first stage is instruction fine-tuning. The symbolic regression task is formatted as text input ("instruction + data"), and the LLM is supervised fine-tuned using cross-entropy loss to learn the basic mapping from data to equations.
3. Form-GRPO based Reinforcement Fine-Tuning: Building on instruction fine-tuning, reinforcement learning fine-tuning is performed using the Group Relative Policy Optimization algorithm. The key innovation is the design of a composite reward function that integrates rewards from four dimensions: form correctness, form similarity, numerical fit, and a structural match under the reward definition, aiming to optimize both the structural accuracy and numerical precision of the model's output.
4. Hypothesis-Experiment-Revision Inference: An iterative framework is used during the inference stage. For each input, the model first generates multiple candidate equation hypotheses. These hypotheses are then "experimentally" validated by numerical optimization and calculating R² scores. Subsequently, the model generates reflective comments based on the validation results, which are stored in a memory bank along with the scores. Finally, high-quality information from the memory bank is provided as context feedback to the model for generating better hypotheses in the next round, iterating in this manner.

### Method details

The core of the method section is the proposal and detailed explanation of the full pipeline for Symbolic-R1, an LLM-based symbolic regression baseline model, mainly comprising three modules: benchmark dataset construction, two-stage model training, and an iterative inference framework.

1. Construction Method of the SymbArena Benchmark Dataset: This forms the foundation for all subsequent methods. The paper generates equations programmatically. First, a symbol space containing unary/binary operators and variable/constant placeholders is defined. Then, each equation is represented as a tree structure, generated by recursively sampling and inserting nodes, ensuring all equations conform to mathematical grammar rules. After generation, strict post-processing is applied: uniqueness is checked via skeleton string similarity; equations with too few (<4, too simple) or too many (>12, too complex) layers are filtered out to control data complexity. Next, independent variables are randomly sampled within a specific value range for each equation, and dependent variables are calculated to generate numerical data pairs. Finally, the dataset is split into a training set (147,590 equations) and a test set (512 equations) based on the equation skeleton (not specific coefficients) to prevent information leakage at the form level. A "reality enhancement" check is performed on the test set to ensure it reflects real scientific scenarios.

2. Two-Stage Model Training Pipeline: The first stage is instruction fine-tuning. The task is formatted as text: a fixed task instruction (definition, examples, operation instructions) plus specific data key-value pairs (e.g., x0=..., y=...). The LLM is supervised fine-tuned using standard next-token prediction loss (cross-entropy), with parameter updates using the efficient LoRA technique. This enables the model to initially learn the pattern of generating equations from data. The second stage is Form-GRPO based reinforcement fine-tuning, the key innovation of the method. The GRPO algorithm samples a group (G=8) of candidate responses for the same input. The reward function is a carefully designed composite form: R = w1*R_format + w2*R_similarity + w3*R_numerical + w4*R_equiv. Here, R_format penalizes syntactically invalid equations; R_similarity directly uses the paper's proposed form consistency metric (based on skeleton feature vector similarity); R_numerical is based on the R² score but is only applied to syntactically correct equations; R_equiv gives a high reward (+1.0) for predictions that exactly match the ground truth equation skeleton. This reward design forces the model to simultaneously focus on the syntactic correctness, structural similarity, numerical fit, and potential for a structural match under the reward definition of its output during optimization.

3. Hypothesis-Experiment-Revision Inference Framework: During inference, instead of a single generation, a multi-round iterative HER loop is used. For a given input, the model first generates K candidate hypothesis equations. Each hypothesis undergoes coefficient optimization. Then, an "experiment" is conducted: the R² score of each optimized hypothesis on the data is calculated as quantitative validation. This is followed by "revision": the model generates qualitative comments for each hypothesis (e.g., "needs to incorporate a non-linear term") based on these scores and self-reflection. The scores and comments are stored in a memory bank that keeps a history of the top-5 records. In the next iteration, the contents of the memory bank are compiled into a reflection prompt, appended to the original input, to guide the model in generating new, better hypotheses. This process simulates the scientific discovery cycle, progressively improving the quality and reliability of the output equations through iterative feedback.

### Further details

1. The paper performed a "reality enhancement" check during test set construction, using an LLM to retrieve and evaluate the similarity of generated equations to known scientific equations, filtering out those with too low similarity. This step aims to ensure the evaluation is close to real scientific problems while avoiding the LLM potentially having "seen" the exact same equations during pre-training, enhancing the fairness and practicality of the evaluation.
2. The method section mentions using Qwen2.5-7B-Instruct as the LLM backbone and employing LoRA for parameter-efficient fine-tuning, which reduces computational cost and makes the method easier to reproduce and promote.
3. The ablation study in the experimental section (Table 3) clearly demonstrates the individual contributions of instruction fine-tuning, reinforcement fine-tuning, and the HER inference framework, as well as the performance gains from their combination, providing solid evidence for understanding the effectiveness of the method.

### Related work

The paper mentions related symbolic regression methods in its introduction and experimental comparisons: traditional genetic programming-based methods (e.g., gplearn, PySR), specific deep learning-based methods, and existing LLM-based methods (e.g., LLM-SR, SGA). The SymbArena benchmark is also compared with existing datasets like Nguyen, SRbench, and LLM-SRbench. This work builds upon these existing efforts, deepening and improving upon the limitations identified in LLM-based methods.

### Limitations and open questions

The limitations and future work directions mentioned in the paper include: 1. Data Generation Range: The sampling value range (dom) for independent variables in SymbArena is fixed. Although the paper notes this can be handled by de-normalization, it could potentially limit the model's generalization ability on real-world, non-normalized data. Future work could explore more flexible or adaptive data generation strategies. 2. Method Scalability: The current method is mainly targeted at relatively controllable equation complexities (tree depth 4-12). Its effectiveness for extremely complex or high-dimensional equations needs further validation. Future work could explore methods for handling more complex symbolic structures. 3. Reward Function Design: The reward weights in Form-GRPO are manually set. Future work could investigate adaptive or learning-based reward weight adjustment mechanisms. 4. Computational Cost: Despite using LoRA, two-stage fine-tuning of a large-scale LLM and the HER iterative inference still require considerable computational resources. Future work could explore more efficient training and inference strategies.

### Research directions

Ablate numerical and structural reward terms separately. Does a gain in skeleton consistency survive coefficient refitting and evaluation on unfamiliar target families?
