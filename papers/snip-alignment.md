---
id: snip-alignment
title: 'Multi-modal Learning Meets Genetic Programming: Analyzing Alignment in Latent Space Optimization'
authors:
- Benjamin Léger
- Kazem Meidani
- Christian Gagné
publication_year: 2026
venue: PPSN
status: conference
paper_type: analysis
primary_category: representation
tags:
- latent-space
- contrastive-learning
- alignment
llm_roles: []
arxiv: '2604.08324'
preprint_year: 2026
revised: '2026-08-05'
doi: 10.1007/978-3-032-36229-2_10
paper_url: https://doi.org/10.1007/978-3-032-36229-2_10
code_url: null
dataset_url: null
---

# Multi-modal Learning Meets Genetic Programming: Analyzing Alignment in Latent Space Optimization

## Research question

Does [SNIP](snip.md)'s global cross-modal alignment resolve small changes to an expression? This is a diagnostic study of latent-space optimization, not a new end-to-end recovery benchmark.

## Protocol

![snip-alignment — overview-of-LSO](../images/overview-of-LSO.png)

*Source: [paper](https://doi.org/10.1007/978-3-032-36229-2_10), Figure 1 in the archived illustration.*

The study examines alignment during optimization and then isolates a local ranking problem. A numerical target is embedded from 200 standardized input points. Candidate symbolic embeddings are ranked by cosine similarity to that fixed target. Perturbations change a unary operator, binary operator, constant or variable where applicable.

**Teaching example.** For $\sin(x+1)$, compare $\cos(x+1)$ and $\sin(x+2)$ against the unmodified expression. The model chooses among supplied candidates; it does not synthesize a tree from scratch.

## Experimental evidence

Figure 2 tracks 80 optimization iterations without early stopping on Feynman and Strogatz problems with at most ten inputs. Fitness improves while cross-modal alignment is flat or decreases. This trajectory analysis is distinct from the local retrieval test below.

Table 2 of the [revised manuscript](https://arxiv.org/abs/2604.08324v4) gives the following local retrieval results:

| Target set | Cases | Mean candidates | SNIP top-1 | Reported random baseline |
| --- | ---: | ---: | ---: | ---: |
| Feynman subset | 82 | 3.67 | 18.3% | 27.3% |
| Synthetic | 100 | 4.42 | 23.0% | 22.9% |

The two percentages in the first row compare a model with chance on the **same retrieval test**. Neither measures the probability of recovering an unknown law by symbolic regression. Table 3 separates perturbation types; not all edits apply to every expression.

## Research notes and open questions

A decoder and a numerical optimizer might still find useful formulas even when embedding similarity ranks near neighbors poorly. Compare local retrieval with fit after constant optimization, stratifying by operator, sample domain and perturbation size. The result does not establish that all multimodal representations fail.
