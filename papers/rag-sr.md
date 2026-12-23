---
id: rag-sr
title: 'RAG-SR: Retrieval-Augmented Generation for Neural Symbolic Regression'
authors:
- Hengzhe Zhang
- Qi Chen
- Bing Xue
- Wolfgang Banzhaf
- Mengjie Zhang
publication_year: 2025
venue: ICLR
status: conference
paper_type: method
primary_category: search
tags:
- retrieval
- genetic-programming
- neural-generation
llm_roles: []
arxiv: null
preprint_year: null
revised: null
doi: null
paper_url: https://proceedings.iclr.cc/paper_files/paper/2025/hash/19a8e70828c01059631f913442ae31e6-Abstract-Conference.html
code_url: https://github.com/hengzhe-zhang/RAG-SR
dataset_url: null
---

# RAG-SR: Retrieval-Augmented Generation for Neural Symbolic Regression

## Overview

RAG-SR uses retrieval to propose features during genetic programming. The retrieved objects are symbolic trees indexed by their outputs on sampled inputs. The generator learns from the evolutionary search itself; this is not a pretrained LLM retrieving documents.

## Method and example

![rag-sr — RAG-SR](../images/RAG-SR.png)

*Source: [paper](https://proceedings.iclr.cc/paper_files/paper/2025/hash/19a8e70828c01059631f913442ae31e6-Abstract-Conference.html), Figure 1.*

For a linear combination of tree features, $f(X)=b+\sum_j w_j\phi_j(X)$, temporarily remove a feature and consider the residual $r=y-f_{-j}(X)$. Semantic descent seeks a replacement whose output vector helps explain $r$. It need not increase the number of features.

1. Maintain a semantic library of trees and sampled outputs. Retrieve a nearby tree to condition generation; closeness on this sample does not imply equality as functions.
2. Combine an encoding of the retrieved tree with a numerical embedding of the target semantics. Train a decoder on tree tokens with cross-entropy, using a masked contrastive objective alongside generation. The library supplies examples rather than external pretraining.
3. Use sign augmentation and dual queries: in a linear combination the fitted coefficient can reverse a feature's sign. Evaluate solutions on the training set, not just the instances selected for library construction.

**Teaching example.** If $r$ resembles exponential decay, retrieving a tree containing $\exp(-x)$ may be useful. Its output and its negative span the same one-dimensional linear subspace; an unrestricted tree generator need not treat them as interchangeable.

## Experimental results

Section 4.2 and Figures 5–7 compare 25 algorithms on 120 PMLB black-box problems. RAG-SR uses 200 individuals, at most 100 generations, ten trees per solution and neural proposal probability 0.1. The reported test $R^2$ advantage over TPSR concerns predictive performance; size and training time are separate axes. Figures 3–4 measure generation quality and cost in ablations. Appendix L.2 treats 119 Feynman and 14 Strogatz datasets separately.

## Research notes and open questions

Compare this behavior-based retrieval with the verbal concepts in [LaSR](lasr.md). Sparse early libraries and near-duplicate vectors may bias the proposals. Measure cold-start cost and test the retrieved features outside the sampled interval before interpreting them.
