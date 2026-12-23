---
id: dgsr
title: Deep Generative Symbolic Regression
authors:
- Samuel Holt
- Zhaozhi Qian
- Mihaela van der Schaar
publication_year: 2023
venue: ICLR
status: conference
paper_type: method
primary_category: search
tags:
- generative-models
- neural-generation
llm_roles: []
arxiv: '2401.00282'
preprint_year: 2023
revised: null
doi: null
paper_url: https://iclr.cc/virtual/2023/poster/11782
code_url: https://github.com/samholt/DeepGenerativeSymbolicRegression
dataset_url: null
---

# Deep Generative Symbolic Regression

## Overview

DGSR learns a conditional generator of candidate expressions while exploiting symmetries in their representation. It shifts some computation from per-task search to training.

## Evidence and interpretation

Compare inference costs at fixed sample budgets and report training cost separately. Learned invariance is not a complete equivalence procedure for functions with restricted domains.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

1. Traditional symbolic regression methods face challenges of poor scalability and high computational cost when the number of input variables increases. Symbolic regression aims to discover concise closed-form mathematical equations from data. However, because the equation space grows exponentially with equation length and contains both discrete and continuous components, the search becomes extremely complex. Existing methods, such as heuristic search, reinforcement learning, and pre-trained deep learning, struggle to achieve both high scalability and computational efficiency simultaneously, limiting symbolic regression to problems with few variables.

2. Existing methods are insufficient in representing equation invariances. Heuristic search methods represent equations as expression trees and can only capture commutativity by swapping the leaves of binary operators, but cannot capture other properties like distributivity. Sequence-based encoder-decoder methods treat equations as token sequences and cannot encode any invariance structure; for example, x1 + x2 and x2 + x1 are treated as different sequences. Reinforcement learning methods do not learn equation representations at all, requiring training a policy network from scratch for each new dataset, resulting in high computational cost.

3. There is a lack of a unified framework that can simultaneously learn equation and dataset invariances, achieve efficient inference, and generalize to unseen input variables. DGSR aims to address these limitations by learning equation invariances through a deep conditional generative framework, using an end-to-end loss for pre-training and gradient refinement, thereby achieving higher efficiency during inference and the ability to handle higher-dimensional input variables not seen during training.

### Illustrative example

The expressions $x_1x_2+x_1x_3$ and $x_1(x_2+x_3)$ agree by distributivity on real inputs. Their token sequences and trees differ. Conditioning a decoder on observations may let it assign probability to either representation; it does not imply that its latent vectors coincide.

### Workflow

![dgsr — DGSR_block_diagram](../images/DGSR_block_diagram.png)

*Source: [paper](https://arxiv.org/abs/2401.00282), Figure 2 (as numbered in the archived illustration).*

1. Pre-training Step: A conditional generative model pθ(f|D) is constructed using a set transformer encoder and a specific transformer decoder. It is trained on a pre-training dataset using an end-to-end normalized mean squared error loss to learn the inherent regularities of equations and datasets, thereby capturing equation invariances.
2. Encoding the Dataset: The observed dataset D is encoded into a latent vector V. The encoder's permutation invariance handles different numbers of samples n, ensuring the dataset representation is unaffected by sample ordering.
3. Decoding to Generate Equations: The decoder autoregressively generates equation tokens, incorporating a hierarchical tree state representation, and samples equations from the conditional generative model to learn equation structure.
4. Inference Step: During inference, the same end-to-end loss and policy gradient optimization algorithm (e.g., neural-guided priority queue training) are used to perform gradient refinement on the pre-trained model, adapting it to new datasets.
5. Posterior Optimization: The initial approximate posterior distribution is converged to a high-probability density region containing the true equation f* through the optimization algorithm, enabling efficient inference.

### Method details

1. Framework Overview and Core Components: The core of the DGSR framework is using a deep conditional generative model to learn the inherent regularities of equations and datasets. The framework consists of a pre-training step and an inference step. In the pre-training step, the model learns the posterior distribution pθ(f|D), where θ represents the model parameters, including encoder parameters ζ and decoder parameters ϕ. The encoder uses a set transformer, which is permutation invariant and can handle datasets with different numbers of samples, ensuring the dataset representation is unaffected by sample ordering. The decoder uses a specific transformer, combined with a hierarchical tree state representation, to autoregressively generate equation tokens. The loss function employs a normalized mean squared error loss, optimized via policy gradient methods, to learn equation invariances.

2. Detailed Implementation of the Pre-training Step: During pre-training, DGSR trains the conditional generative model on a pre-training dataset. The pre-training dataset consists of m datasets, each obtained by sampling an equation f(j) from a prior distribution p(f) and evaluating it at random points. The encoder encodes the dataset D into a latent vector V∈R^w, and the decoder generates equation tokens ¯f, sampled from p(¯fi|¯f1:(1-i);θ;D). The loss function L(θ) is based on NMSE and maximizes the likelihood p(D|f) via a Monte Carlo scheme, assuming the dataset is sampled with Gaussian independent and identically distributed noise. Optimization uses policy gradient methods, transforming the loss into a reward function R(θ)=1/(1+L(θ)), for end-to-end training.

3. Optimization and Generalization in the Inference Step: The inference step aims to achieve efficient inference and generalization to unseen input variables. DGSR provides a good initial approximation of the posterior distribution pθ(f|D) by encoding the observed dataset D, and then performs gradient refinement using the same NMSE loss and policy gradient optimization algorithm. The optimization algorithm employs neural-guided priority queue training to converge the initial distribution to a high-probability density region containing the true equation. This allows the model to start from a better distribution during inference, reducing the number of search steps and improving computational efficiency. Furthermore, through gradient refinement, the model can generate equations for higher-dimensional input variables not seen during training, achieving generalization. The entire framework, by combining invariance-aware neural networks and a Bayesian-inspired end-to-end loss, satisfies the three key properties of learning equation invariances, efficient inference, and generalization to unseen variables.

### Further details

1. The DGSR framework is flexible regarding the optimization algorithm, allowing the use of any relevant end-to-end non-differentiable optimization algorithm, such as policy gradient methods, which increases its applicability.
2. Table 2 compares average recovery rates and evaluation counts on reference equations. Do not interpret a fit to a black-box dataset as recovery of a known expression.
3. The appendix provides additional details on the specification of the prior distribution p(f), the use of other architectures, and pseudocode, enhancing the reproducibility and depth of understanding of the method.

### Related work

DGSR is related to existing symbolic regression methods, including heuristic search, reinforcement learning methods, and pre-trained encoder-decoder methods. The paper compares these methods in Table 1 regarding their capabilities in learning equation invariances, efficient inference, and generalization, highlighting the advantages of DGSR. Specific references include the RL method by Petersen et al., the encoder-decoder method by Biggio et al., among others.

### Limitations and open questions

Limitations of DGSR may include its dependence on the pre-training data distribution and potential generalization issues in certain extremely complex equation scenarios. Future work could explore more efficient invariance encoding methods, extend the model to handle larger equation spaces, or combine it with other optimization techniques to further improve performance. Additionally, research could investigate how to apply DGSR to a wider range of practical scientific problems.

### Research directions

Test whether equivalent rewrites become easier to generate or merely more frequent in training. Compare decoder mass across equivalent forms and record the cost of deduplication.
