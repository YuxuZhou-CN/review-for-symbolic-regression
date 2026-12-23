---
id: tpsr
title: Transformer-based Planning for Symbolic Regression
authors:
- Parshin Shojaee
- Kazem Meidani
- Amir Barati Farimani
- Chandan Reddy
publication_year: 2023
venue: NeurIPS
status: conference
paper_type: method
primary_category: search
tags:
- transformer
- tree-search
llm_roles: []
arxiv: '2303.06833'
preprint_year: 2023
revised: '2023-10-27'
doi: null
paper_url: https://proceedings.neurips.cc/paper_files/paper/2023/hash/8ffb4e3118280a66b192b6f06e0e2596-Abstract-Conference.html
code_url: https://github.com/deep-symbolic-mathematics/TPSR
dataset_url: null
---

# Transformer-based Planning for Symbolic Regression

## Overview

TPSR uses a pretrained Transformer to guide planning over partial expressions with Monte Carlo tree search. The policy supplies candidate continuations rather than a proof of structural correctness.

## Evidence and interpretation

Compare against decoding from the same model with a matched evaluation budget. Report test fit and expression complexity separately.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

1. Limitations of Traditional SR Methods: Traditional methods like genetic programming lack large-scale pre-trained prior knowledge, requiring a search from scratch for each dataset, leading to high computational cost, slow convergence, and susceptibility to overfitting or parameter sensitivity. These methods have low exploration efficiency in complex function spaces and struggle to balance fitting accuracy with model complexity.

2. Shortcomings of Pre-trained Transformer Methods: Recent pre-trained Transformer-based symbolic regression models (e.g., E2E, NeSymReS) leverage synthetic data for pre-training and can quickly generate equation sequences. However, their training objective is derived from token-level cross-entropy loss for text generation, ignoring the core goals of symbolic regression (e.g., fitting accuracy and equation complexity). Although beam search or sampling decoding generates multiple candidate equations, followed by constant optimization and selection based on fitting metrics, the generation process itself receives no performance feedback. This leads to generated equations that may be similar at the token level but do not meet actual discovery needs.

3. Insufficient Application of Planning Algorithms in Sequence Generation: In NLP and code generation, planning algorithms (e.g., MCTS) have been used to optimize specific objectives (e.g., code compilability), but the symbolic regression field has not effectively integrated such methods. Existing work lacks a mechanism to incorporate non-differentiable objectives (e.g., fitting error) as external knowledge into the Transformer generation process, limiting further improvements in accuracy and generalization.

### Illustrative example

Two continuations of a partial equation can have similar token probabilities but different fitted errors. TPSR expands a shortlist from the Transformer, completes candidates by beam search and backs up a reward that combines fit and complexity (Eq. 2). The best completion may fall outside the shortlist.

### Workflow

![tpsr — TPSR](../images/TPSR.png)

*Source: [paper](https://proceedings.neurips.cc/paper_files/paper/2023/hash/8ffb4e3118280a66b192b6f06e0e2596-Abstract-Conference.html), Figure 2 (as numbered in the archived illustration).*

1. State Representation and Action Selection: The equation generation is modeled as an MDP, where the current partial sequence is the state, and selecting the next token from the vocabulary is the action. The P-UCB criterion balances exploiting the pre-trained model's probabilities and exploring unvisited nodes.
2. Expansion and Candidate Generation: For nodes not fully expanded, child nodes are selected from the top-k high-probability tokens of the pre-trained Transformer, to guide construction of a prefix expression.
3. Simulation and Evaluation: For newly expanded partial equations, the pre-trained Transformer is invoked for beam search (beam size b) to generate complete equation candidates, and a reward is calculated (based on fitting NMSE and complexity).
4. Backpropagation and Update: The highest reward from the simulation is backpropagated to all state-action pairs along the path, updating Q-values to guide subsequent searches. This iteration repeats until generation ends.
5. Cache Optimization: Top-k caching and sequence caching mechanisms store computed token probabilities and complete equations, reducing redundant computation and improving inference efficiency.

### Method details

The core of the TPSR method is integrating Monte Carlo Tree Search planning into the decoding process of a pre-trained Transformer to optimize equation generation. The method section details the MCTS-guided equation generation process, reward function design, and efficient implementation mechanisms.

1. MCTS-Guided Equation Generation Framework: This method models the symbolic regression task as a Markov Decision Process, where the state is the current partial equation sequence, and the action is selecting the next token. MCTS balances exploration and exploitation in the search tree: during expansion, child nodes are selected only from the top-k high-probability tokens of the pre-trained Transformer, to propose expansions; during evaluation, beam search simulates completing the equation, and a reward is calculated; finally, Q-values are updated via backpropagation. The key innovation is incorporating the pre-trained model's probability information (Pθ(a|s)) into the P-UCB selection criterion (Equation 1), allowing the search to both leverage prior knowledge and explore new paths.

2. Reward Function Design: To promote fitting accuracy while controlling complexity, the reward function is defined as r = 1/(1 + NMSE) + λ exp(-l/L), where NMSE measures normalized mean squared error, l is equation complexity (prefix notation sequence length), L is the maximum sequence length, and λ is a hyperparameter balancing the two terms. This design encourages high-accuracy and low-complexity equations, achieving a fitting-complexity trade-off by adjusting λ. Experiments show that λ=0 over-optimizes fitting, leading to high complexity, while λ=0.1 provides the best balance.

3. Efficient Implementation and Caching Mechanisms: To reduce computational redundancy, TPSR introduces two caching strategies: top-k caching stores the top-k token probabilities for computed states, avoiding repeated retrieval; sequence caching stores already generated complete equations, directly reusing them when states match. These mechanisms reduce inference time, making TPSR faster than traditional GP methods while maintaining performance. The method also details integration with pre-trained Transformers (e.g., E2E models), including encoder-decoder architecture and constant optimization steps.

### Further details

1. Table 1 compares TPSR with beam search and sampling on SRBench and in-domain synthetic data. Compare each subset separately; decoding cost, prediction error and complexity answer different questions.
2. The method is model-agnostic and can be applied to other pre-trained SR models (e.g., NeSymReS), enhancing generality.
3. The choice of hyperparameter λ impacts results; λ=0.1 is recommended as the default for optimal balance.

### Related work

Related work includes traditional genetic programming methods, pre-trained Transformer symbolic regression models (e.g., E2E, NeSymReS), and the application of planning algorithms in NLP and code generation. This paper builds upon and improves these areas.

### Limitations and open questions

Limitations include: 1) The method depends on the quality of the pre-trained Transformer and synthetic data, potentially limited by the coverage of pre-training data; 2) MCTS search may increase computational overhead, despite caching optimizations, requiring further efficiency improvements for large-scale problems; 3) The hyperparameter λ in the reward function requires tuning, and future work could explore adaptive mechanisms. Future work could extend to more complex equation forms, multi-objective optimization, or combine other planning algorithms to enhance performance.

### Research directions

Keep the decoder fixed and vary lookahead depth. Which gains survive when execution time and cache hits, rather than generated token counts, define the budget?
