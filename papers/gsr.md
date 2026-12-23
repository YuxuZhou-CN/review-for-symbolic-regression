---
id: gsr
title: Graph-based Symbolic Regression with Invariance and Constraint Encoding
authors:
- Ziyu Xiang
- Kenna Ashen
- Xiaofeng Qian
- Xiaoning Qian
publication_year: 2025
venue: NeurIPS
status: conference
paper_type: method
primary_category: representation
tags:
- expression-graphs
- rewriting
- tree-search
llm_roles: []
arxiv: null
preprint_year: null
revised: null
doi: null
paper_url: https://proceedings.neurips.cc/paper_files/paper/2025/hash/0a4e065fb5ee13441c90bb4b4d6072d0-Abstract-Conference.html
code_url: null
dataset_url: null
project_url: https://github.com/QianLab/GSR-Platform
---

# Graph-based Symbolic Regression with Invariance and Constraint Encoding

## Overview

GSR addresses redundant expression representations and sparse feedback from constraints. Its expression graph (EG) represents shared subexpressions after rewriting. It is not an exhaustive collection of mathematically equivalent formulas.

## Representation and conditional guarantee

![gsr — Graph-based-SR-Invariance-constraint-encoding](../images/Graph-based-SR-Invariance-constraint-encoding.png)

*Source: [paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/0a4e065fb5ee13441c90bb4b4d6072d0-Abstract-Conference.html), Figure 3.*

For the paper's rewrite relation $R$, the authors argue that termination and confluence yield a unique normal form. Sharing identical subterms gives a minimal directed acyclic graph, unique **up to isomorphism** for terms equivalent under $R$ (Appendix C.2). This result depends on the specified rules and their assumptions. It cannot establish that arbitrary functions have identical domains or values.

**Teaching example.** Reordering operands of an ordinary real sum preserves its value. Replacing $x/x$ by $1$ changes the domain unless $x\ne0$ is enforced. Similar care is needed for logarithms and square roots.

## Search and experimental results

A relational graph convolutional network encodes operand relations. Hybrid neural-guided MCTS uses complete-expression information, including constraint checks that may require fitting constants. Adaptive exploration and learned guidance affect which trajectories supply training examples. A better representation alone does not explain every change in performance.

Table 1 compares six tasks (Nguyen-12 and five constant-bearing variants). Reported average solution rates are 98.0% for GSR, 90.3% for MCTS-EG, 92.7% for hnMCTS-ET and 85.8% for MCTS. The sparse-rate statistic measures invalid generated expressions halfway through training. Evaluation counts and time to first solution are separate measurements. Figure 4 compares prediction and model size; Table 2 concerns fitted interatomic potentials.

## Research notes and open questions

A useful ablation would separate graph sharing from the cost of normalization, constant fitting and constraint checks. Record which rewrites require side conditions. The [project page](https://github.com/QianLab/GSR-Platform) advertised GSR but exposed only a README and license at inspection; it is not indexed as a verified implementation.
