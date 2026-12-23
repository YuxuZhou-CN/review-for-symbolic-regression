---
id: scaling-laws
title: Towards Scaling Laws for Symbolic Regression
authors:
- David Otte
- Jörg K. H. Franke
- Arbër Zela
- Fábio Ferreira
- Frank Hutter
publication_year: 2025
venue: NeurIPS Math-AI Workshop / EurIPS AITD Workshop
status: workshop
paper_type: analysis
primary_category: evaluation
tags:
- scaling-laws
- transformer
llm_roles: []
arxiv: '2510.26064'
preprint_year: 2025
revised: '2026-02-04'
doi: null
paper_url: https://arxiv.org/abs/2510.26064
code_url: null
dataset_url: null
---

# Towards Scaling Laws for Symbolic Regression

## Research question

How do training compute, parameter count and token count relate to numerical validation loss and the authors' solved-rate metric? The 2025 workshop presentations and the [February 2026 revision](https://arxiv.org/abs/2510.26064v2) refer to one study.

## Design

![scaling-laws — scaling_law_4_SR](../images/scaling_law_4_SR.png)

*Source: [paper](https://arxiv.org/abs/2510.26064), Figure 1.*

The authors generate 100,000 base expressions with at most two variables, instantiate constants and sample datasets of 64 points. Validation and test each use 1,000 expressions with fresh constants and data drawn using the same base pool. Disjoint expression–dataset pairs do not imply disjoint symbolic structures.

The five model sizes span 6.5M to 93M parameters. Approximate training compute is

$$
C \approx 6(N_{\mathrm{enc}}D_{\mathrm{in}}+N_{\mathrm{dec}}D_{\mathrm{out}}).
$$

A batch-size and learning-rate sweep precedes retraining with token-to-parameter ratios from 5 to 80. The study uses AdamCPR, 5% linear warm-up and cosine annealing. Selection by validation loss matters when interpreting the fitted frontier.

## Findings and boundaries

Section 4 samples 128 expressions per evaluation, keeps the highest-$R^2$ candidate and averages over three seeds. With increasing compute, **validation loss decreases** (Figure 7), while **solved rate increases** from roughly 0.03 to 0.6 (Figure 3 plots the decreasing complement $1-\mathrm{Acc}_{\mathrm{solved}}$). Figure 8 separately studies the $R^2>0.99$ criterion. Neither finite-sample test is an identity proof.

The paper estimates a compute-efficient ratio near 15 tokens per parameter in this regime. A solved rate of 0.8 at $3.8\times10^{21}$ FLOPs is an extrapolation, not an observed result. The fits are empirical rather than a universal scaling theorem.

## Research notes and open questions

A stronger test would hold out entire expression families, vary noise and dimensionality, and separate training compute from decoding cost. Refit the curves under those changes before using them to plan a larger experiment.
