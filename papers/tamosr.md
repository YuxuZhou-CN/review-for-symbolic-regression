---
id: tamosr
title: LLM-based Symbolic Regression with Tool-Augmented Multi-Objective Optimization
authors: []
publication_year: null
venue: OpenReview
status: submission
paper_type: method
primary_category: selection
tags:
- multi-objective-optimization
- tool-use
llm_roles:
- agent
- generator
arxiv: null
preprint_year: null
revised: null
doi: null
paper_url: https://openreview.net/forum?id=0L4RWQV8Qa
code_url: null
dataset_url: null
submission_year: 2025
---

# LLM-based Symbolic Regression with Tool-Augmented Multi-Objective Optimization

## Overview

The available anonymous submission describes TAMOSR: one language-model component selects analytical tools and proposes strategies; another generates equations. A Pareto front tracks fit, complexity and generalization criteria.

## Evidence boundary

The overview is based on the anonymous abstract. The archived diagram below is useful for reading the proposed workflow; the complete experimental protocol and final publication status remain unverified.

![tamosr — TAMOSR](../images/TAMOSR.png)

*Source: [paper](https://openreview.net/forum?id=0L4RWQV8Qa), Figure 1 (as numbered in the archived illustration).*

## Illustrative example (reading group)

For a regularly sampled oscillator, a Fourier peak might suggest a term $A\sin(\omega t+\phi)$. A separate dependence test might motivate adding $Bx^2$. Compare the two candidates on held-out time intervals: mutual information alone does not identify a quadratic dependence.

A possible selection scheme minimizes in-range error, extrapolation error and tree size. A candidate dominates another if it is no worse on all three and better on at least one. An archive could retain alternatives and sample structurally distinct parents by subtree overlap. Check the exact objectives and sampling rule against the manuscript before implementation.

## Research notes and open questions

Unlike the retrieval of expression fragments in [RAG-SR](rag-sr.md), this proposal uses analysis tools to inform generation. If extrapolation scores guide the search, those data are validation data. An independent test is still necessary. What is the cost of an extra tool call relative to an extra generation?

Compare separate strategy and equation generators with one model under the same token budget. Track whether added tools change the Pareto set or merely increase evaluations.
