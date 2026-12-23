---
id: deep-symbolic-regression
title: 'Deep symbolic regression: Recovering mathematical expressions from data via risk-seeking policy gradients'
authors:
- Brenden K. Petersen
- Mikel Landajuela
- T. Nathan Mundhenk
- Claudio P. Santiago
- Soo K. Kim
- Joanne T. Kim
publication_year: 2021
venue: ICLR
status: conference
paper_type: method
primary_category: search
tags:
- reinforcement-learning
- risk-seeking
llm_roles: []
arxiv: '1912.04871'
preprint_year: 2019
revised: '2021-04-05'
doi: null
paper_url: https://iclr.cc/virtual/2021/poster/2578
code_url: https://github.com/dso-org/deep-symbolic-optimization
dataset_url: null
---

# Deep symbolic regression: Recovering mathematical expressions from data via risk-seeking policy gradients

## Overview

Deep symbolic regression samples expression sequences with a recurrent policy and learns from the high-reward tail. Equation 1 conditions the expected reward on exceeding a policy-dependent quantile.

## Evidence and interpretation

The top fraction $\epsilon$ controls selection pressure. A smaller fraction retains fewer samples per batch and can raise estimator variance. Risk-seeking training is not a guarantee of global recovery.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

1. Limitations of Traditional SR Methods: Methods based on genetic programming (GP) (e.g., Eureqa), while effective, suffer from poor scalability and sensitivity to hyperparameters. GP typically requires post-hoc rejection of evolutionary operations that violate constraints, which can degrade performance. Furthermore, GP optimizes the average fitness of the population rather than focusing on finding the best individual, which does not align with the ultimate goal of symbolic regression.

2. Problems with Existing Deep Learning Methods: Some deep learning methods have been attempted for symbolic regression but have flaws. For instance, GrammarVAE optimizes in a latent space but struggles to recover expressions exactly and may generate invalid syntax; the method by Sahoo et al. uses symbolic operators as neural network activation functions but requires simplifying the search space, thereby failing to learn certain simple expression classes (e.g., √x or sin(x/y)). These methods do not fully leverage the representational power of deep learning.

3. The Expectation Problem and Mismatch in Optimization Objective: In fields like symbolic regression, neural architecture search, and program synthesis, final performance is measured by a single or a few best samples found during training. However, traditional policy gradient methods optimize the expected reward, leading to a disconnect between the objective and the evaluation metric. Existing work, such as the priority queue training by Abolafia et al., is only applicable to environments with deterministic dynamics and rewards, lacking generality.

### Illustrative example

For the expression in Figure 1, $\sin(cx)/\log(y)$, real-valued evaluation requires $y>0$ and $y\ne1$.

The approach involves proposing the risk-seeking policy gradient to address the "expectation problem" in symbolic regression. Traditional policy gradient methods optimize the expected value of the reward, but in tasks like symbolic regression, the final performance is typically determined by the few best samples found during training. For example, on the Nguyen benchmark, DSR uses the risk-seeking policy gradient, computing the gradient using only the top ε proportion of samples in each batch whose rewards are above the (1-ε) quantile (e.g., ε=0.05), thereby focusing on improving the performance of the best samples. This approach contrasts with the risk-averse optimization of Conditional Value at Risk (CVaR), which focuses on the worst-case scenario. Through this optimization, DSR achieves higher exact recovery rates on multiple benchmarks, demonstrating its effectiveness in improving best-case performance.

### Workflow

![deep-symbolic-regression — deepSR_recovering_expression_via_RSPG](../images/deepSR_recovering_expression_via_RSPG.png)

*Source: [paper](https://arxiv.org/abs/1912.04871), Figure 1 (as numbered in the archived illustration).*

1. Expression Generation: A recurrent neural network (RNN) is used to sample mathematical expressions in an autoregressive manner. Expressions are represented as pre-order traversal sequences, and in-situ constraints are applied during sampling to ensure syntactic validity.
2. Constant Optimization: Non-linear optimization (e.g., BFGS) is performed on constant placeholders contained in the sampled expressions to maximize the reward function, improving the fit of the expression to the data.
3. Reward Calculation: The expression is instantiated, and the Normalized Root Mean Square Error (NRMSE) is calculated, which is then transformed into a bounded reward via a compression function to evaluate expression quality.
4. Risk-Seeking Policy Gradient Training: The (1-ε) quantile is calculated based on the batch sample rewards. Only samples with rewards above this threshold are used to compute the gradient. The RNN parameters are updated via gradient ascent to optimize the best performance.
5. Best Expression Update: The best-fitting expression found during training is continuously tracked and updated, and this expression is finally output as the result.

### Method details

1. Expression Generation and RNN Architecture: DSR uses a recurrent neural network (RNN) as an autoregressive generative model, representing mathematical expressions as pre-order traversal sequences. At each time step, the RNN outputs a categorical distribution over a token library (e.g., {+, -, ×, ÷, sin, x, constant}), from which a token is sampled to build the expression. To capture the hierarchical structure, the RNN's input includes not only the previously sampled token but also representations of the parent and sibling nodes (using a null token for missing cases). This method allows for generating variable-length, hierarchical expression trees while ensuring syntactic validity through in-situ constraints (e.g., limiting expression length, avoiding invalid combinations), without the need for post-hoc sample rejection.

2. Reward Function and Constant Optimization: After expression instantiation, the Normalized Root Mean Square Error (NRMSE) is calculated for the fit, and it is transformed into a bounded reward via a compression function R(τ) = 1/(1 + NRMSE). If the expression contains constant placeholders, a non-linear optimization algorithm (e.g., BFGS) is used to internally optimize these constants to maximize the reward. This step combines the discrete structure search of symbolic regression with continuous parameter optimization, enhancing the expression's fitting capability.

3. Risk-Seeking Policy Gradient Training: The core innovation of DSR is the risk-seeking policy gradient, which aims to optimize the best performance rather than the average performance. The objective function J_risk(θ; ε) is defined as the conditional expectation of rewards above the (1-ε) quantile. Gradient estimation is achieved via Monte Carlo sampling: N expressions are sampled from the current policy, rewards are calculated, and the empirical (1-ε) quantile R_ε is determined. Only the top ε proportion of samples with rewards above R_ε are used to compute the gradient. The gradient formula is ∇_θ J_risk ≈ (1/(εN)) Σ [R(τ^(i)) - R_ε] · 1_{R(τ^(i)) ≥ R_ε} ∇_θ log p(τ^(i)|θ). Additionally, a maximum entropy reward is added to encourage exploration. This method is highly general and can be applied to any stochastic policy gradient algorithm that uses batch training.

### Further details

1. Rigorous Experimental Design: The paper conducted comprehensive evaluations on the Nguyen benchmark suite, using 100 random seeds to ensure statistical significance, and compared against multiple baselines including commercial software, making the results convincing.

2. Flexible Constraint Handling: The framework supports applying various constraints in-situ (e.g., expression length limits, avoiding invalid operator combinations), which is more efficient than GP's post-hoc rejection, and experiments show that constraints improve performance.

3. Open-Source Code: The authors made the source code publicly available on GitHub, promoting the reproducibility of the method and subsequent research.

### Related work

It is related to Neural Architecture Search (NAS) and program synthesis, as they all involve using RNNs and reinforcement learning to search for discrete objects. It specifically compares Priority Queue Training (PQT) by Abolafia et al. and standard policy gradients (VPG) as baselines to highlight the advantages of the risk-seeking policy gradient.

### Limitations and open questions

1. Computational Cost: Although reward calculation is efficient, RNN training and constant optimization may still require a large number of expression evaluations (e.g., 2 million), which may limit scalability for very complex problems.

2. Expression Complexity Limits: The framework limits expression length to between 4 and 30, which may prevent capturing very long or deeply nested expressions, although this helps maintain interpretability.

3. Future Work: Possible explorations include more complex RNN architectures or attention mechanisms to better capture expression structure; extending the method to multi-output or dynamical systems; and further theoretical analysis of the convergence properties of the risk-seeking policy gradient.

### Research directions

At the same evaluation budget, compare upper-tail training with expected reward. Report the distribution of the best expression over seeds rather than only the best run.
