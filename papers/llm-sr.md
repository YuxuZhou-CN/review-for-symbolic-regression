---
id: llm-sr
title: 'LLM-SR: Scientific Equation Discovery via Programming with Large Language Models'
authors:
- Parshin Shojaee
- Kazem Meidani
- Shashank Gupta
- Amir Barati Farimani
- Chandan Reddy
publication_year: 2025
venue: ICLR
status: conference
paper_type: method
primary_category: search
tags:
- program-search
- constant-fitting
llm_roles:
- generator
- prior
arxiv: '2404.18400'
preprint_year: 2024
revised: '2025-03-20'
doi: null
paper_url: https://proceedings.iclr.cc/paper_files/paper/2025/hash/28df8e730c054c5331855fd4d5403ba9-Abstract-Conference.html
code_url: https://github.com/deep-symbolic-mathematics/LLM-SR
dataset_url: https://github.com/deep-symbolic-mathematics/LLM-SR/tree/main/data
---

# LLM-SR: Scientific Equation Discovery via Programming with Large Language Models

## Overview

LLM-SR searches over executable equation programs. A language model proposes structure from a scientific task description, variable names, an evaluation routine and previously scored programs. A numerical optimizer, not the language model, fits the free coefficients.

## Method and worked example

![llm-sr — LLM-SR-sci-equation-discovery](../images/LLM-SR-sci-equation-discovery.png)

[Alternate capture of the same figure](../images/llm-sr.png)

*Source: [paper](https://proceedings.iclr.cc/paper_files/paper/2025/hash/28df8e730c054c5331855fd4d5403ba9-Abstract-Conference.html), Figure 1.*

For inputs $X$, measurements $y$ and a candidate program $f$, the two objectives can be written as

$$
\hat\theta_f \approx \arg\min_\theta \frac{1}{n}\sum_i(f(X_i;\theta)-y_i)^2,
\qquad s(f)=-\mathrm{MSE}(f(X;\hat\theta_f),y).
$$

1. Prompt the generator with a function signature and examples. For an oscillator, the inputs may include position and velocity; the target is acceleration.
2. Optimize each executable skeleton using NumPy/BFGS or PyTorch/Adam. A better local fit need not imply a better structure.
3. Maintain multiple islands of programs. An improvement enters the source island; score signatures group programs for sampling. Examples drawn from the buffer guide subsequent prompts. A signature is not an algebraic equivalence class.

The two sampling temperatures have different effects. Cluster selection favors high mean scores, $P(i)\propto\exp(\bar s_i/\tau_c)$; within a cluster, $P(f)\propto\exp(-\tilde\ell_f/\tau_p)$ favors short programs of normalized length $\tilde\ell_f$. Lowering the first temperature concentrates score selection; lowering the second strengthens the length preference (Appendix B).

**Teaching example.** For $\dot v=a\sin x+bv+cx^3$, the choice of a sine term is structural; changing $a$ is numerical. Comparing two structures before refitting their coefficients would confound these decisions.

## Evidence and limitations

The authors compare two oscillators, *E. coli* growth and stress–strain, using roughly 2,500 iterations for the LLM-SR variants (§3, Table 1). On *E. coli* growth the reported out-of-domain NMSE is 0.0037 with Mixtral, 0.0264 with GPT-3.5 and 1.0141 with PySR. The comparison changes with task and backbone. The smaller error does not establish the biological mechanism. Figure 6 ablates the task description, representation and feedback on Oscillation 2, not across all domains.

## Research notes and open questions

[FunSearch](funsearch.md) also evolves programs. Contrast the scored examples here with [DrSR](drsr.md)'s explicit reflection and [LaSR](lasr.md)'s textual concepts. A useful control would hold the optimizer, number of executions and model calls fixed while replacing meaningful variable names with neutral labels. For reproduction, record invalid programs, timeouts and optimizer restarts as well as best loss.
