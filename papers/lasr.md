---
id: lasr
title: Symbolic Regression with a Learned Concept Library
authors:
- Arya Grayeli
- Atharva Sehgal
- Omar Costilla-Reyes
- Miles Cranmer
- Swarat Chaudhuri
publication_year: 2024
venue: NeurIPS
status: conference
paper_type: method
primary_category: search
tags:
- genetic-programming
- concept-library
llm_roles:
- prior
- generator
arxiv: '2409.09359'
preprint_year: 2024
revised: '2024-12-10'
doi: null
paper_url: https://proceedings.neurips.cc/paper_files/paper/2024/hash/4ec3ddc465c6d650c9c419fb91f1c00a-Abstract-Conference.html
code_url: https://github.com/trishullab/LibraryAugmentedSymbolicRegression.jl
dataset_url: null
project_url: https://trishullab.github.io/lasr-web/
---

# Symbolic Regression with a Learned Concept Library

## Overview

LaSR (also typeset LASR) augments [PySR](pysr.md) with an evolving library of textual concepts. The concepts bias proposals; they do not impose a grammar or guarantee that an expression is physically admissible.

## Method

![lasr — LaSR](../images/LaSR.png)

*Source: [paper](https://proceedings.neurips.cc/paper_files/paper/2024/hash/4ec3ddc465c6d650c9c419fb91f1c00a-Abstract-Conference.html), Figure 1.*

- **Hypothesis evolution:** evolve several populations, fit constants and simplify candidates. With probability $p$, use an LLM proposal in place of a conventional genetic operation.
- **Concept abstraction:** extract patterns from hypotheses on the error–complexity frontier.
- **Concept evolution:** revise or combine descriptions before the next round. For example, a family of sine terms might suggest periodic dependence. This is an illustrative hypothesis, not a proof of periodicity.

[Alternative framework illustration from the authors’ project](https://trishullab.github.io/lasr-web/static/images/teaser.svg)

## Evidence and interpretation

In Table 1, with 40 search iterations on 100 Feynman problems, the authors report 59 exact solves for PySR and 72 for LaSR with GPT-3.5 at $p=0.01$. With Llama 3 8B, the respective counts at $p=0.01,0.05,0.10$ are 67, 69 and 71. The paper's qualitative exact-solve judgments differ from the numerical error threshold used in its synthetic experiment. Calls to the language model add cost beyond the common genetic search settings.

The appendix traces Coulomb's law, $F=q_1q_2/(4\pi\epsilon r^2)$ for nonzero permittivity and $r>0$. Both methods yield expressions that can be simplified; the worked comparison concerns redundancy and fitted constants, not a universal reduction in simplification steps. The synthetic tasks and the scaling-law application should be read separately from the Feynman comparison.

## Research notes and open questions

Compare concept abstraction with [DrSR](drsr.md)'s failure-aware reflection and [LLM-SR](llm-sr.md)'s buffer of implementations. General concepts could aid transfer, but a growing prompt can carry irrelevant patterns or familiar benchmark identities. Measure transfer using unfamiliar variables, fixed LLM budgets and a library shuffled between problems.
