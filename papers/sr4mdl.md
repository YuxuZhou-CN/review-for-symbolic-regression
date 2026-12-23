---
id: sr4mdl
title: 'Symbolic regression via MDLformer-guided search: from minimizing prediction error to minimizing description length'
authors:
- Zihan Yu
- Jingtao Ding
- Yong Li
- Depeng Jin
publication_year: 2025
venue: ICLR
status: conference
paper_type: method
primary_category: selection
tags:
- description-length
- model-selection
llm_roles: []
arxiv: null
preprint_year: null
revised: null
doi: null
paper_url: https://proceedings.iclr.cc/paper_files/paper/2025/hash/a402493de088886740b5939f666a6e56-Abstract-Conference.html
code_url: https://github.com/tsinghua-fib-lab/SR4MDL
dataset_url: null
---

# Symbolic regression via MDLformer-guided search: from minimizing prediction error to minimizing description length

## Overview

SR4MDL uses MDLformer to estimate description length and guide search. The learned estimate is distinct from prediction error and from a literal count of expression-tree nodes.

## Evidence and interpretation

For $\sin(2x)e^x/(x+1)^2$ exclude $x=-1$. A learned score need not decrease at every step of an arbitrary search; test whether its ranking transfers outside the training distribution.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

1. **Non-monotonic Prediction Error Problem**: Traditional symbolic regression methods (e.g., genetic programming, reinforcement learning) use prediction error (e.g., MSE) as the optimization objective. However, there is a highly nonlinear relationship between the symbolic form of a formula and its function shape, causing prediction error not to decrease monotonically along the search path. For example, when the symbolic structure of a candidate formula is close to the target, its function shape may differ significantly, and vice versa. This leads to a lack of optimal substructure in the search, making it difficult to gradually approach the target formula through local adjustments.

2. **Limitations of Existing Work**: Although some methods introduce formula complexity as a regularization term (e.g., PySR, SPL), the dominance of prediction error remains unchanged, and the improvement in recovery rate is limited. AIFeynman recursively simplifies functions using hand-designed symmetry rules, but the rules depend on specific datasets and are sensitive to noise. Generative methods (e.g., E2ESR, SNIP) directly predict formula sequences, but small changes in input data can cause drastic fluctuations in output, and using more computation requires an explicit strategy for sampling or refinement.

Description length depends on a coding scheme. A learned proxy can introduce estimation error; it should not be conflated with uncomputable Kolmogorov complexity.

### Illustrative example

Figure 1 compares $0$, $\sin(2x)$, $\sin(2x)e^x$ and the final rational expression. Adding a correct subexpression can worsen MSE before the denominator is introduced. The illustrated description lengths (12, 8, 4, 0) describe this path only.

### Workflow

![sr4mdl — MDLformer](../images/MDLformer.png)

*Source: [paper](https://proceedings.iclr.cc/paper_files/paper/2025/hash/a402493de088886740b5939f666a6e56-Abstract-Conference.html), Figure 2 (as numbered in the archived illustration).*

1. 1. Train MDLformer: By generating a large number of symbolic formulas and their corresponding numerical data (approximately 131 million pairs), train the MDLformer using cross-modal alignment and prediction loss, enabling it to estimate the Minimum Description Length from numerical data.
2. 2. Initialize Candidate Sub-formula Set: Start from an empty formula or simple formulas, maintaining a set of candidate sub-formulas, each representing a part of the target formula.
3. 3. MDL-based Monte Carlo Tree Search: Within the MCTS framework, use the output of the MDLformer as guidance for the Upper Confidence Bound (UCB). Iteratively select, expand, simulate, and backtrack, prioritizing candidate sub-formulas with lower MDL.
4. 4. Update Candidate Set: Generate new sub-formulas from the current candidate sub-formulas using symbolic function operators (e.g., linear combinations), evaluate their MDL using the MDLformer, and retain candidates with lower MDL.
5. 5. Termination and Post-processing: After K iterations, select the sub-formula with the lowest MDL from the candidate set, and fit the remaining transformation with a simple parametric function (e.g., a linear function) to obtain the final target formula.

### Method details

The core of the method in this paper is MDLformer-guided symbolic regression (SR4MDL), which consists of two parts: training the MDLformer and the MDL-guided search.

**1. Design and Training of MDLformer**
The MDLformer is a Transformer-based neural network used to estimate the Minimum Description Length (MDL) from numerical data (x, y), i.e., the minimum number of symbols required to describe y=f(x). Its architecture includes:
- **Embedding Layer**: Samples the input data x and y row-wise (up to N_max pairs). Each numerical value is tokenized using base-10 floating-point representation (sign, mantissa, exponent) and embedded into a fixed dimension d_f.
- **Transformer Encoder**: Processes the embedded sequence, removing positional encoding (as the order of data points is irrelevant).
- **Attention Pooling**: Uses learnable weights to perform a weighted sum of the encoder outputs, obtaining a fixed-size representation.
- **MLP Readout Layer**: Maps the pooled representation to an MDL value.
Training data is generated automatically: symbolic formulas are randomly generated (using the algorithm by Kamienny et al., including binary and unary operators, and simplified), then numerical data is sampled (x generated from a Gaussian mixture model or function transformation), and y=f(x) is calculated. A total of approximately 131 million pairs are generated. Training employs a two-step strategy: first, pre-training with a cross-modal alignment loss (aligning the latent spaces of the numerical encoder and symbolic encoder); second, fine-tuning with a prediction loss (MSE), where numerical data is generated via function transformation, more closely resembling the actual SR scenario.

**2. MDL-guided Symbolic Regression**
Unlike traditional methods that maintain a candidate set of target formulas, SR4MDL maintains a candidate set of **sub-formulas** of the target formula. Each candidate sub-formula f_k,i is a part of the target formula, and the complexity C[ϕ] of the remaining transformation ϕ is estimated by the MDLformer. The search process is based on Monte Carlo Tree Search (MCTS), but the UCB value is calculated from the output of the MDLformer, prioritizing candidates with lower MDL. Specific steps:
- **Initialization**: Start from an empty formula or simple formulas.
- **Iterative Update**: Generate new sub-formulas from the current candidates using symbolic function operators (e.g., linear combinations), and evaluate their MDL using the MDLformer.
- **Selection**: Select the most promising node based on the MDL-based UCB.
- **Termination**: After K rounds, select the sub-formula with the lowest MDL from the candidate set, and fit the remaining transformation with a linear function to obtain the final formula f* = ϕ_θ(ˆf).

**3. Key Advantage**
A useful diagnostic is whether the predicted description length ranks partial formulas in the same order as the reference transform costs. Approximation error can violate that ordering.

### Further details

1. This paper used approximately 131 million data pairs for training the MDLformer, but the estimation speed of the MDLformer during inference is very fast, making the search time reasonable (average 338 seconds for Strogatz).
2. The paper compares recovery with noise intensities up to 10%. Check the baseline noise condition when interpreting these results.
3. The code is open source, facilitating reproduction and extension.

### Related work

This paper is closely related to the following works: 1) Genetic programming methods (e.g., PySR, GPlearn) and reinforcement learning methods (e.g., DSR, SPL), which use prediction error as the objective and lack optimal substructure; 2) Generative methods (e.g., E2ESR, SNIP), for which additional sampling and refinement have separate costs; 3) AIFeynman, which uses symmetry rules for recursive simplification, but the rules depend on specific datasets; 4) Kamienny et al. (2023), which combines pre-trained Transformers with MCTS, but the objective remains prediction error. SR4MDL instead uses estimated description length.

### Limitations and open questions

1. The estimation accuracy of the MDLformer is limited by the training data distribution. For data outside the training distribution (e.g., containing special functions or high-dimensional data), the estimation may be inaccurate.
2. The current remaining transformation only uses a linear function, which may be insufficient for complex formulas requiring nonlinear transformations. Future work could explore more complex parametric functions.
3. Although the search time is reasonable, it is still longer compared to generative methods. Future work could optimize search efficiency or combine generative methods for initialization.

### Research directions

Measure rank errors of the learned description-length estimator on related partial expressions. Compare that guidance with [SNIP](snip.md)'s cross-modal similarity under the same decoder.
