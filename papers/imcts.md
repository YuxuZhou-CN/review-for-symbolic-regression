---
id: imcts
title: Improving Monte Carlo Tree Search for Symbolic Regression
authors:
- Zhengyao Huang
- Daniel Huang
- Tiannan Xiao
- Dina Ma
- Zhenyu Ming
- Hao Shi
- Yuanhui Wen
publication_year: 2025
venue: NeurIPS
status: conference
paper_type: method
primary_category: search
tags:
- monte-carlo-tree-search
- extreme-bandits
llm_roles: []
arxiv: '2509.15929'
preprint_year: 2025
revised: '2025-09-24'
doi: null
paper_url: https://proceedings.neurips.cc/paper_files/paper/2025/hash/3a28dd36daed2e3d66a3a143ab8b53cc-Abstract-Conference.html
code_url: https://github.com/PKU-CMEGroup/MCTS-4-SR
dataset_url: null
---

# Improving Monte Carlo Tree Search for Symbolic Regression

## Overview

The authors adapt MCTS to finding a high-reward expression rather than maximizing the average reward of repeated plays. A second change allows jumps between search states instead of always appending one token.

## Search and analysis

![imcts — MCTS-4-SR](../images/MCTS-4-SR.png)

*Source: [paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/3a28dd36daed2e3d66a3a143ab8b53cc-Abstract-Conference.html), Figure 1.*

UCB-extreme scores arm $k$ using its best observed reward and a bonus of the form $c(\log T/T_k)^\gamma$ (Eq. 7). The objective in Eq. 6 compares maxima, not cumulative rewards. Mutation and crossover operate on promising expressions stored in per-node priority queues. Bidirectional propagation updates queues across parent and child nodes.

**Teaching example.** On a polynomial task such as Nguyen-4, editing a successful subtree can avoid regenerating a long prefix. This also changes the distribution of future rewards, complicating a stationary bandit interpretation.

Theorem 1 studies arms supported on $[0,b_k]$ with CDF $1-(1-x/b_k)^{a_k}$, $a_k\ge1$, $0<b_k\le1$, and a strictly larger upper endpoint for the optimal arm. The allocation bounds impose further conditions on the exploration parameters. These are bounds for the stated bandit model, not a global optimality theorem for arbitrary expression trees or nonstationary jump actions.

## Experiments

NeurIPS Table 1 uses 100 trials with at most two million expression evaluations per trial. Across 12 Nguyen datasets the reported average recovery rates are 93.25% for the proposed method, 92.33% for NGGP and 74.41% for PySR. This comparison uses a restricted action space; it is not a significance test. Table 2 ablates search choices. Figure 3 instead plots black-box test $R^2$ and size, where no reference expression is required.

## Research notes and open questions

Compare [TPSR](tpsr.md)'s learned proposal distribution with state jumps. Track duplicate evaluations, queue memory and elapsed time at fixed evaluation counts. A heavy upper tail in one empirical reward histogram does not establish the distributional assumptions at every node.
