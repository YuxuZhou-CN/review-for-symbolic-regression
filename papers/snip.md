---
id: snip
title: 'SNIP: Bridging Mathematical Symbolic and Numeric Realms with Unified Pre-training'
authors:
- Kazem Meidani
- Parshin Shojaee
- Chandan Reddy
- Amir Barati Farimani
publication_year: 2024
venue: ICLR
status: conference
paper_type: method
primary_category: representation
tags:
- contrastive-learning
- latent-space
llm_roles: []
arxiv: '2310.02227'
preprint_year: 2023
revised: '2024-03-15'
doi: null
paper_url: https://proceedings.iclr.cc/paper_files/paper/2024/hash/b935d7193defab655b5f5d5b6f07ad41-Abstract-Conference.html
code_url: https://github.com/deep-symbolic-mathematics/Multimodal-Symbolic-Regression
dataset_url: null
pretraining_url: https://github.com/deep-symbolic-mathematics/Multimodal-Math-Pretraining
---

# SNIP: Bridging Mathematical Symbolic and Numeric Realms with Unified Pre-training

## Overview

SNIP learns a shared representation from paired symbolic expressions and numerical observations. It studies property prediction and downstream symbolic regression, which use different training and evaluation protocols.

## Method

![snip — SNIP](../images/SNIP.png)

*Source: [paper](https://proceedings.iclr.cc/paper_files/paper/2024/hash/b935d7193defab655b5f5d5b6f07ad41-Abstract-Conference.html), Figure 1.*

The authors generate synthetic expression–sample pairs. A symbolic encoder processes the token sequence; a numerical encoder processes sampled points. Contrastive training favors corresponding pairs over mismatches in a batch. For normalized embeddings $s_i,v_j$, one direction of the objective has the form

$$
-\log\frac{\exp(s_i^\top v_i/\tau)}{\sum_j\exp(s_i^\top v_j/\tau)}.
$$

**Teaching example.** Samples of $f(x)=\sin(x)+x^2$ form a positive pair with its expression. A different expression can agree on the finite sample. Contrastive training does not supply an oracle for mathematical equivalence.

For regression (Appendix E.2) the authors add an expression decoder, then search in latent space and assess decoded expressions after fitting. The pretraining and [downstream implementation](https://github.com/deep-symbolic-mathematics/Multimodal-Symbolic-Regression) are separate repositories; see also the [pretraining code](https://github.com/deep-symbolic-mathematics/Multimodal-Math-Pretraining).

## Evidence and scope

Table 1 compares a supervised model, frozen SNIP and fine-tuned SNIP. For non-convexity ratio prediction their NMSE values are 0.5299, 0.0731 and 0.0683. That task measures prediction of a property, not recovery of the generating expression. Figures 4 and 6 describe the separate regression pipeline and the accuracy–complexity trade-off on SRBench.

## Research notes and open questions

The [PPSN alignment study](snip-alignment.md) probes distinctions between nearby symbolic alternatives. Coarse property information may transfer even when local ranking fails. Compare hard negatives with ordinary batch negatives while holding the decoder and constant optimizer fixed. Separate the effect of synthetic pretraining coverage from the effect of the search budget.
