---
id: recent-advances
title: Recent Advances in Symbolic Regression
authors:
- Junlan Dong
- Jinghui Zhong
publication_year: 2025
venue: ACM Computing Surveys
status: journal
paper_type: survey
primary_category: evaluation
tags:
- survey
- symbolic-regression
llm_roles: []
arxiv: null
preprint_year: null
revised: null
doi: 10.1145/3735634
paper_url: https://doi.org/10.1145/3735634
code_url: null
dataset_url: null
---

# Recent Advances in Symbolic Regression

## Overview

The review organizes developments in symbolic regression, covering algorithm families and evaluation practice. It is a map of the literature, not a single controlled comparison.

## Scope and evidence

The abstract provides an overview of the literature. The reading guide below draws on the archived figure and our notes. Verify detailed classifications and the survey's selection criteria against the full text before citing them.

![recent-advances — recent_advances_in_SR](../images/recent_advances_in_SR.png)

*Source: [paper](https://doi.org/10.1145/3735634), Figure 2 (as numbered in the archived illustration).*

## Reading guide

| Approach | Examples to compare | Question to ask |
| --- | --- | --- |
| Deterministic search and optimization | Enumeration, mixed-integer formulations, Fast Function Extraction (FFX) | Which grammar, depth or feature library bounds the search? |
| Genetic programming | Tree, linear, graph and grammar encodings; semantic operators; knowledge-guided search | Which operators preserve constraints, and what is tested only after fitting? |
| Neural methods | Reinforcement learning, Transformers, equation learners, neural guidance for GP | What is learned offline and what is optimized on each new dataset? |

These families can overlap. For example, a network may propose mutations while a GP population supplies the search state. Determinism alone does not guarantee a global optimum. Evaluate recovery, prediction error, expression complexity and computation separately; record operator sets, noise levels and budgets before comparing rankings.

## Research notes and open questions

How does the survey's grouping of deterministic, genetic and neural methods handle hybrids? Re-index hybrids by their main search operation and keep learned components as tags.

For high-dimensional problems, separate feature screening from expression generation. Record the date of the review when assessing coverage of later LLM-based methods. A software inventory should distinguish implementations from paper materials and should not be used as a common-budget benchmark.
