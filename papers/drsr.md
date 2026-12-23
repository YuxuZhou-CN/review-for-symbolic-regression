---
id: drsr
title: 'DrSR: LLM based Scientific Equation Discovery with Dual Reasoning from Data and Experience'
authors:
- Runxiang Wang
- Boxiao Wang
- Kai Li
- Yifan Zhang
- Jian Cheng
publication_year: null
venue: arXiv
status: preprint
paper_type: method
primary_category: search
tags:
- reflection
- program-search
llm_roles:
- generator
- critic
arxiv: '2506.04282'
preprint_year: 2025
revised: null
doi: null
paper_url: https://arxiv.org/abs/2506.04282
code_url: null
dataset_url: null
---

# DrSR: LLM based Scientific Equation Discovery with Dual Reasoning from Data and Experience

## Overview

DrSR adds two sources of feedback to program search: observations about the data and reflections on earlier proposals. These play different roles even if the same language model implements them.

## Method

![drsr — drsr](../images/drsr.png)

*Source: [paper](https://arxiv.org/abs/2506.04282), Figure 1.*

- **Data-aware insight.** Inspect the observed variables and update the analysis using residuals when a better candidate is found.
- **Inductive idea extraction.** Compare each proposal with a reference. Positive examples suggest reusable terms; negative ones suggest changes; invalid executions provide a separate failure signal. Store these lessons in an idea library. A separate buffer retains high-scoring equations as demonstrations.
- **Generation and selection.** Condition a new skeleton on the task, current analysis and retrieved ideas, fit constants with BFGS, and evaluate it. See Figure 1 and the prompt examples in the appendix.

**Teaching example.** Consider the oscillator candidate $0.8\sin x-0.5xv-0.5v^3-0.2x^3$. A residual correlated with $v^3$ suggests testing nonlinear damping. Compare refitted models with and without that term. This illustrates reflection, not a transcription of a recovered law or a measured error.

## Experimental evidence

Table 1 reports six tasks or task groups. On Oscillation 2 with Llama 3.1, the reported NMSE is $1.23\times10^{-9}$ for DrSR and $4.70\times10^{-5}$ for LLM-SR. The protocol allows up to 1,000 DrSR iterations versus 2,000 or more for comparison methods. These are not matched token or wall-clock budgets. Figure 4 measures executable, evaluable solutions; Figure 5 ablates the feedback streams. Neither test certifies symbolic recovery.

## Research notes and open questions

[LLM-SR](llm-sr.md) reuses scored programs; [LaSR](lasr.md) abstracts concepts from promising expressions. Would separating syntax failures from numerically unstable evaluations improve idea reuse? Repeated runs should track structural redundancy, not just the best error. An idea inferred from noisy residuals can bias later proposals.
