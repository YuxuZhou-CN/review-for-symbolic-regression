---
id: newtonbench
title: 'NewtonBench: Benchmarking Generalizable Scientific Law Discovery in LLM Agents'
authors:
- Tianshi Zheng
- Kiu Wai Tam
- Kim Hue Nam Nguyen
- Baixuan Xu
- Zhaowei Wang
- Cheng Jiayang
- Hong Ting Tsang
- Weiqi Wang
- Jiaxin Bai
- Tianqing Fang
- Yangqiu Song
- Ginny Wong
- Simon See
publication_year: 2026
venue: ICLR
status: conference
paper_type: benchmark
primary_category: evaluation
tags:
- benchmark
- experimental-design
llm_roles:
- agent
- evaluated-system
- judge
arxiv: '2510.07172'
preprint_year: 2025
revised: '2026-02-24'
doi: null
paper_url: https://proceedings.iclr.cc/paper_files/paper/2026/hash/a0e1c2c40fc245b5fe7251ea33fbb045-Abstract-Conference.html
code_url: https://github.com/HKUST-KnowComp/NewtonBench
dataset_url: null
---

# NewtonBench: Benchmarking Generalizable Scientific Law Discovery in LLM Agents

## Overview

NewtonBench tests agents that interact with simulated systems under counterfactual laws. The ICLR study covers 324 tasks across 12 physics domains, rather than 324 independent real experiments.

## Evidence and interpretation

The reported 98.3% human–judge agreement for both GPT-4.1 and Nemotron-ultra-253b (Appendix A.4.1, Table 8) is a check on evaluation, not the agents' discovery rate. The paper also evaluates data fidelity using RMSLE. Keep interaction budgets and measurement noise fixed in comparisons.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

1. Methodological Trilemma: Existing benchmarks face a forced trade-off among scientific relevance, scalability, and memorization resistance. For example, the Out-of-Distribution Law paradigm uses complex, less-known principles to ensure relevance and memorization resistance, but scarcity makes it hard to scale; the Transformed Law paradigm offers scalability by rewriting known principles but is susceptible to memorization, as models might recall the original law rather than reason from data; the Synthetic Law paradigm achieves maximum scalability and is inherently memorization-resistant but lacks alignment with real-world phenomena, sacrificing scientific relevance.

2. Limitations of Static Function Discovery: Existing benchmarks frame scientific discovery as a static function discovery problem, i.e., simply fitting mathematical formulas to variables in tabular datasets. This starkly contrasts with the real scientific process, which relies on interactive exploration of complex model systems (e.g., J.J. Thomson inferring the e/m ratio through cathode ray manipulation). This static framework fails to capture the essence of scientific discovery, leading to less realistic evaluations.

3. Single Evaluation Dimension: Previous work often lacks fine-grained control over task difficulty, preventing systematic analysis of model collapse points in complex environments. For instance, they might focus only on the complexity of the equation itself, ignoring the extrinsic complexity of the experimental system, thus limiting a deep understanding of the boundaries of LLM scientific reasoning capabilities.

### Illustrative example

Replace $F=Gm_1m_2/r^2$ with $F'=G'm_1m_2/r^3$ for $r>0$. The new constant needs one more power of length in its units. This illustrates a counterfactual law shift, not a proposed correction to gravity. Altering a law tests whether an agent can move beyond its familiar form; it does not rule out all effects of memorization.

### Workflow

![newtonbench — NewtonBench](../images/NewtonBench.png)

*Source: [paper](https://arxiv.org/abs/2510.07172), Figure 1 (as numbered in the archived illustration).*

1. Physical Law Curation: Collect foundational seed laws from 12 physics domains, then apply counterfactual law shifts by mutating operators or constants in the expression tree to generate novel variants. Define three difficulty levels (Easy, Medium, Hard) based on the number of mutations.
2. Task Instantiation: Instantiate each shifted law in three model systems: Pure Equation (target law only), Simple System (target law embedded with a few auxiliary equations), and Complex System (target law embedded with more auxiliary equations and confounding variables), generating a total of 324 tasks.
3. Interactive Exploration: The agent actively designs experiments using the <run_experiment> tool, specifying model input variables (e.g., mass, distance), receiving outputs from a virtual environment, and interactively probing the system to collect data for inferring the hidden target law.
4. Computational Assistance: In an optional code-assisted setting, the agent can use the <python> tool to execute Python code for numerical computation, regression, or hypothesis testing, shifting the evaluation focus from computational ability to scientific discovery capability.
5. Performance Evaluation: Use two metrics to evaluate the correctness and data fit of the law discovered by the agent: Symbolic Accuracy (checking equation structural equivalence via an LLM-as-a-judge) and RMSLE (evaluating predictive fidelity).

### Method details

The core of the NewtonBench method revolves around two design principles: counterfactual law shifts and interactive model discovery, addressing the limitations of existing benchmarks.

1. Counterfactual Law Shift: This method generates novel problems by systematically altering the mathematical structure of classical physical laws. Operationally, this involves mutation operations on the expression tree of the law. These mutations can change mathematical operators (e.g., addition to multiplication) or the values of numerical constants (e.g., modifying an exponent to change a quadratic relationship to a cubic one). Mutations may break dimensional homogeneity, so this is compensated for by systematically adjusting the units of embedded physical constants to maintain physical coherence. Each target law must contain at least one such constant for compensation. Based on the cumulative number of mutations, three difficulty levels are defined: Easy (1-2 mutations), Medium (1-2 more mutations from an Easy law), and Hard (1-2 more mutations from a Medium law). 108 shifted laws were curated from 12 classical laws, with a subsequent check for plausibility.

2. Interactive Model Discovery Environment: The benchmark elevates evaluation from static function fitting to interactive model discovery. The agent must actively explore a complex model system within a virtual environment. Model M is defined as an ordered sequence of equations, where the target equation f_target is hidden. The agent needs to infer it by designing experiments using the <run_experiment> tool. In Simple and Complex system settings, the target equation is embedded within a larger model containing auxiliary equations and confounding variables. The agent must use the auxiliary equations to decouple confounding variables and discover the target law. This simulates the real scientific process, requiring the agent to perform hypothesis formulation, experimental design, and data synthesis.

3. Difficulty Control and Evaluation Protocol: The benchmark controls difficulty through two independent dimensions: the intrinsic complexity of the target law (adjusted via counterfactual shifts) and the extrinsic complexity of the experimental system (adjusted via the model system setting). Evaluation uses two metrics: Symbolic Accuracy and RMSLE. Symbolic Accuracy checks the structural equivalence of equations via an LLM-as-a-judge protocol, ignoring physical constant values. This protocol achieves 98.3% agreement with human experts. RMSLE quantifies data fidelity, preferred for its logarithmic scale suitable for physical quantities spanning multiple orders of magnitude. Additionally, the benchmark provides an optional code interpreter tool, allowing the agent to execute Python code to shift the bottleneck from computation to discovery, thereby better isolating scientific reasoning ability.

### Further details

1. The benchmark contains 324 tasks covering 12 physics domains (e.g., gravity, Coulomb's law, Fourier's law). Each shifted law is instantiated in three model systems, providing a rich set of evaluation scenarios.

2. Code assistance changes how agents divide their budget between exploration and fitting. The authors discuss premature exploitation as a possible explanation for reduced performance in some settings.

3. In the noise study (§4.2), the authors report a 12–16% reduction in accuracy relative to the noise-free setting at a noise level of 0.0001. This is a protocol-specific sensitivity result.

### Related work

This paper compares with existing benchmarks such as AI Feynman, EmpiricalBench, LLM-SR, EvoSLD, LSR-Transform, LSR-Synth, and PhysSymbol (see Table 1), pointing out their limitations in scientific relevance, scalability, memorization resistance, and task framework, thereby highlighting the innovations of NewtonBench.

### Limitations and open questions

1. The benchmark currently focuses primarily on the physics domain. Future work could extend to other scientific disciplines like chemistry and biology to evaluate LLM scientific discovery capabilities in broader fields.

2. Counterfactual law shifts rely on mutating the expression trees of classical laws, which may not cover all types of scientific principle variations. Future work could explore more complex mutation strategies or incorporate more diverse sources of laws.

3. While the interactive environment enhances realism, it increases the computational cost and complexity of evaluation. Future work could optimize the experimental protocol or develop more efficient simulation tools to reduce overhead.

4. The benchmark's sensitivity to noise indicates insufficient LLM reasoning ability under noisy data. Future research could focus on improving model robustness or developing better denoising and error-handling techniques.

### Research directions

Compare agents under equal observation budgets on paired ordinary and counterfactual systems. Which agents revise a familiar law when a measurement contradicts it?
