---
id: coevo
title: 'CoEvo: Continual Evolution of Symbolic Solutions Using Large Language Models'
authors:
- Ping Guo
- Qingfu Zhang
- Xi Lin
publication_year: 2026
venue: AAAI
status: conference
paper_type: method
primary_category: search
tags:
- evolutionary-search
- knowledge-reuse
llm_roles:
- generator
- prior
arxiv: '2412.18890'
preprint_year: 2024
revised: '2025-11-14'
doi: 10.1609/aaai.v40i3.37160
paper_url: https://doi.org/10.1609/aaai.v40i3.37160
code_url: https://github.com/pgg3/CoEvo
dataset_url: https://github.com/pgg3/CoEvo/tree/master/data
---

# CoEvo: Continual Evolution of Symbolic Solutions Using Large Language Models

## Overview

CoEvo evolves executable solutions and natural-language ideas together. The paper describes a broader symbolic search framework; its central quantitative comparison uses equation discovery. The knowledge library and the current population serve different purposes.

## Search and memory

![coevo — CoEvo_framework](../images/CoEvo_framework.png)

*Source: [paper](https://doi.org/10.1609/aaai.v40i3.37160), Figures 2–4.*

1. Generate several initial ideas, refine branches of an idea tree, then turn selected ideas into solutions. The paper calls these steps inspiring, thinking and solving.
2. Evaluate solutions. Positive crossover encourages resemblance to parent ideas; negative crossover encourages alternatives. Mutation supplies further candidates.
3. Abstract knowledge from successful searches, cluster related ideas by cosine similarity of sentence embeddings and retrieve ideas to influence subsequent proposals. The bounded library lets information survive population changes. It is not a proof that knowledge transfers indefinitely.

## Experimental evidence and a failure mode

The AAAI version ([author manuscript](https://arxiv.org/abs/2412.18890v2), Table 1) reports ID and OOD NMSE on two oscillators, bacterial growth and stress–strain. The CoEvo configuration uses 100 generations of 20 samples and a library of size 30. For Oscillation 2, GPT-3.5-turbo CoEvo reports OOD NMSE $1.32\times10^{-10}$, versus $3.11\times10^{-5}$ for the listed LLM-SR baseline.

The authors describe an important shortcut: with time-ordered inputs, a program can estimate acceleration by applying `numpy.gradient` to velocity. The numerical derivative depends on neighboring observations. It is not an explicit pointwise force law $a=f(x,v,t)$. This is a difference in what the evaluator permits, not evidence that numerical differentiation is itself incorrect.

## Research notes and open questions

The library recalls cultural algorithms; the branching process resembles tree-based reasoning. [LLM-SR](llm-sr.md) already retains within-run experience, so the distinction is not memory versus no memory. Test pointwise candidates separately from sequence operators, and vary library capacity, clustering and retrieval at a fixed query budget. Compare time-series performance with evaluation on independent trajectories.
