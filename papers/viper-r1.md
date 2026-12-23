---
id: viper-r1
title: 'Mimicking the Physicist''s Eye: A VLM-centric Approach for Physics Formula Discovery'
authors:
- Jiaqi Liu
- Songning Lai
- Pengze Li
- Di Yu
- Wenjie Zhou
- Yiyang Zhou
- Peng Xia
- Zijun Wang
- Xi Chen
- Shixiang Tang
- Lei Bai
- Wanli Ouyang
- Mingyu Ding
- Huaxiu Yao
- Aoran Wang
publication_year: null
venue: arXiv
status: preprint
paper_type: method
primary_category: search
tags:
- vision-language
- formula-generation
llm_roles:
- vision-language-generator
arxiv: '2508.17380'
preprint_year: 2025
revised: null
doi: null
paper_url: https://arxiv.org/abs/2508.17380
code_url: https://github.com/Jiaaqiliu/VIPER-R1
dataset_url: null
project_url: https://jiaaqiliu.github.io/VIPER-R1/
---

# Mimicking the Physicist's Eye: A VLM-centric Approach for Physics Formula Discovery

## Overview

VIPER-R1 combines visual evidence about motion, trajectories and symbolic reasoning. The manuscript introduces the PhysSymbol corpus for multimodal formula discovery.

## Evidence and interpretation

Separate error in extracting motion from error in deriving a formula. The authors use Qwen2.5-VL backbones. The vision-language setting is tagged explicitly; generic text-only model results are not a substitute for that comparison.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

1. Existing methods suffer from a "sensory deprivation" problem, severely limiting their ability to discover physical laws. Traditional symbolic regression methods rely on purely numerical data and require computationally expensive combinatorial space searches. While methods based on large language models can perform symbolic reasoning, they are limited to the text modality and cannot leverage the rich visual representations that physicists rely on daily. This reliance on single-modal symbolic data prevents models from interpreting visual patterns in phase diagrams to infer conservation laws, or identifying decay envelopes to hypothesize damping forces, thus hindering the intuitive leaps common in human scientific breakthroughs.

2. Symbolic regression faces the combinatorial challenge of navigating a vast search space without strong priors. Although modern methods like AI Feynman and PySR have made progress, they often lead to computationally expensive searches and may produce physically implausible equations. Meanwhile, LLM-based scientific discovery methods, while capable of generating equation hypotheses, raise concerns about memorization rather than genuine discovery; the model might simply recall known formulas instead of performing true data-driven reasoning.

3. The application of multimodal models in scientific domains is still in its early stages. While existing work has utilized multimodal LLMs to discover governing equations from video data, our work focuses on a different and complementary aspect of the scientific workflow: focusing on the 2D graphical representations that scientists create for analysis. Previously, there was a lack of a fine-tuned VLM framework specifically designed to generate hypotheses directly from physical images, limiting the model's ability to simulate the human cycle of observation and reasoning, leading to fragility when handling complex dynamical systems and difficulty in extracting key insights from purely numerical data.

### Illustrative example

For an illustrative forced oscillator, a trajectory may suggest an acceleration model $\dot v=-kx-cv+F\sin(\omega t)$. The derivative is of velocity, not displacement. Fitting residuals can suggest missing terms, but visual resemblance alone cannot identify the coefficients.

### Workflow

![viper-r1 — VIPER-R1](../images/VIPER-R1.png)

*Source: [paper](https://arxiv.org/abs/2508.17380), Figure 1 (as numbered in the archived illustration).*

1. Motion Structure Induction: The model learns to interpret motion patterns from motion images and trajectory data through supervised fine-tuning, and generates a causal chain of thought and an initial symbolic hypothesis, simulating the cognitive process of a physicist from qualitative observation to quantitative hypothesis.
2. Reward-Guided Symbolic Calibration: Uses reinforcement learning based on Group Relative Policy Optimization to calibrate the generated hypotheses via a structural reward function, prioritizing topological correctness over coefficient matching to improve the structural purity of the formulas.
3. Symbolic Residual Realignment: The model acts as an agent, actively calling an external symbolic regression tool to calculate the residual between the initial hypothesis and the empirical data, and lets the symbolic regression tool specifically model the residual field to discover correction terms.
4. Theoretical Re-alignment: Combines VIPER-R1's initial hypothesis with the residual expression discovered by symbolic regression to form the final, highly accurate law of motion, completing the full pipeline from visual reasoning to precise symbolic expression.

### Method details

1. Motion Structure Induction serves as the foundational training stage, aiming to equip VIPER-R1 with the ability to infer the underlying symbolic structure of system dynamics from visual phenomenological representations. This curriculum is divided into two steps, simulating the cognitive progression from qualitative observation to quantitative hypothesis. The first step is the joint induction of causal reasoning and symbolic structure. The model is trained to simultaneously generate a causal chain of thought and an initial symbolic hypothesis, with the input being the complete set of empirical evidence. The goal is to maximize the likelihood of the structured output, forcing the model to ground its symbolic output in an explicit, physically-driven reasoning process. The second step is C-CoT-guided symbolic formulation. The model, provided with empirical evidence and the true C-CoT, only generates the correct symbolic law. This decouples the reasoning task from the formulation task, enhancing the stability and effectiveness of learning.

2. The Reward-Guided Symbolic Calibration stage uses reinforcement learning to "anneal" the model's generation strategy, focusing on producing topologically correct physical laws. We choose the Group Relative Policy Optimization algorithm because it is suitable for large-scale models and does not require a separate value network. For each empirical evidence instance, a set of candidate symbolic expressions is sampled from the current policy to encourage exploration within the space of possible physical theories. The reward function includes three weighted components: a format reward ensures the output conforms to a predefined template; a parameter-agnostic structure reward evaluates the basic correctness of the generated law's structure by calculating the Jaccard similarity of the "structural skeleton" between the generated answer and the canonical equation; an exact match accuracy reward is provided only when the generated formula is symbolically identical to the ground truth. Policy updates use relative advantages to prevent instability from high-variance rewards and are regularized via a KL divergence penalty.

3. Symbolic Residual Realignment is an agentic refinement step during the inference phase. After completing internal calibration, the model produces a high-confidence symbolic hypothesis and then actively calls an external symbolic regression tool. This process first calculates the residual field, i.e., the difference between the true target value and the prediction from VIPER-R1's hypothesis. Next, the symbolic regression engine focuses on modeling this residual field, searching for a concise and accurate symbolic expression. Finally, the final empirically re-aligned law of motion is constructed by combining the initial hypothesis with the discovered residual expression. This approach constrains the search space of the symbolic regression tool to a smaller, well-behaved residual error space, greatly improving efficiency, and simulates the physicist's process of performing perturbation analysis to reconcile theory with experience.

### Further details

1. The paper introduces PhysSymbol, a large-scale multimodal corpus containing 5000 instances, specifically designed for training and evaluating physics formula discovery models. This dataset aims to avoid pre-training data contamination issues and includes instances of complex physical systems.

2. The evaluation separates initial hypothesis generation from refinement. Compare structure and accuracy scores with mean squared error after symbolic residual realignment; these quantities have different meanings.

3. The model is built upon the Qwen-VL-2.5 architecture, with 3B and 7B parameter versions available. Parameter-efficient fine-tuning techniques like LoRA were used during training to accommodate the needs of large-scale model training.

### Related work

The paper systematically reviews three research directions in its related work section: symbolic regression for scientific discovery, LLM-based scientific discovery, and multimodal model-based scientific discovery. It specifically mentions symbolic regression methods like AI Feynman and PySR, LLM frameworks like LLM-SR and Scientific Generative Agents, and multimodal models like GPT-4V and Qwen-VL. The paper points out that existing methods are either limited by single-modal data or lack specialized visual reasoning capabilities, and VIPER-R1 addresses these shortcomings by integrating visual perception and symbolic reasoning.

### Limitations and open questions

Potential limitations of the paper include: 1) The current framework is primarily targeted at kinematic systems; future work could extend it to broader physics domains, such as electromagnetism, thermodynamics, or quantum mechanics. 2) The reliance on visual representations may limit its applicability in scenarios lacking high-quality image data; future work could explore the integration of other modalities. 3) The symbolic residual alignment stage depends on the performance of the external symbolic regression tool, whose efficiency and quality can affect the final results. Future work could further optimize the tool-calling strategy or develop more tightly integrated methods. 4) Although the PhysSymbol dataset avoids contamination issues, its synthetic nature may not fully capture real-world complexity; future work needs to construct more challenging real-world benchmarks.

### Research directions

Compare visual input, trajectories and residual fitting by withholding each in turn. Which errors can an external symbolic solver correct, and which arise before numerical fitting?
