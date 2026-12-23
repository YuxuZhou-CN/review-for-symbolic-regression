---
id: consal
title: Combining Neural Networks and Symbolic Regression for Analytical Lyapunov Function Discovery
authors:
- Jie Feng
- Haohan Zou
- Yuanyuan Shi
publication_year: 2024
venue: ICML Workshop on Foundations of Reinforcement Learning and Control
status: workshop
paper_type: method
primary_category: structured
tags:
- lyapunov-functions
- verification
llm_roles: []
arxiv: '2406.15675'
preprint_year: 2024
revised: '2024-07-12'
doi: null
paper_url: https://arxiv.org/abs/2406.15675
code_url: https://github.com/HaohanZou/CoNSAL
dataset_url: null
---

# Combining Neural Networks and Symbolic Regression for Analytical Lyapunov Function Discovery

## Overview

CoNSAL uses symbolic regression to obtain an analytical candidate from a neural Lyapunov function and examines the candidate and its Lie derivative in a specified region.

## Evidence and interpretation

For a positive-definite $V$, check $\dot V=\nabla V^\top f$ and the relevant zero sets. Nonpositivity alone is not a global asymptotic stability certificate. Distinguish training convergence, numerical root checks and proofs on an invariant region.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

1. Generalization and Scalable Verification Challenges of Existing Learning-Based Methods: Current neural network-based Lyapunov function methods (e.g., Chang et al., 2019; Wu et al., 2023; Yang et al., 2024) face two core issues. First, insufficient generalization: These methods are trained on specific dynamics and regions, making it difficult to generalize to larger state spaces or slightly different dynamics. Second, difficulty in scalable verification: Existing formal verification methods (e.g., SMT, MIP, α,β-CROWN) are computationally expensive, limiting their application in complex systems; for example, SMT solvers can handle networks with at most 30 neurons, MIP solvers are limited to 200 neurons, while real-world systems may require larger networks.

2. Template Dependence and Flexibility Limitations of Traditional Symbolic Methods: Early computational construction methods (e.g., evolutionary algorithms, SOS methods) either require predefined function templates or lack flexibility due to a limited set of candidate functions, making it difficult to adapt to complex nonlinear dynamics.

3. Lack of Direct Construction of Analytical Lyapunov Functions: Although analytical forms offer advantages in interpretability, regional stability analysis, and circumventing neural network verification, existing methods fail to directly combine neural networks with symbolic regression to produce analytical functions, resulting in a black-box learning process and a heavy verification burden.

### Illustrative example

In the path-following example, the authors use PySR to approximate the learned certificate and search numerically near roots for counterexamples. For the larger network, they report 30% convergence for the SMT-based approach and 80% success finding a valid symbolic candidate (Table 1). These criteria differ. For an illustrative $V(x)=x_1^2+x_2^2/c$ with $c>0$, positivity is easy to check; the derivative still depends on the dynamics.

### Workflow

![consal — CoNSAL](../images/CoNSAL.png)

*Source: [paper](https://arxiv.org/abs/2406.15675), Figure 1 (as numbered in the archived illustration).*

1. Neural Lyapunov Function Learning: Initialize a neural Lyapunov function based on an Input Convex Neural Network (ICNN). Update network parameters by minimizing the Lyapunov risk (i.e., the penalty for points violating the negative definiteness condition of the Lie derivative). This process is executed every Nin steps in the inner loop.
2. Symbolic Regression and Analyticalization: Every Nin steps (i.e., one epoch), uniformly sample Np points in the state space, input them into the current neural network to obtain outputs. Use PySR to perform symbolic regression on these input-output pairs, generating n candidate analytical expressions of varying complexity.
3. Root-Based Stability Verification and Counterexample Generation: For each candidate analytical expression, compute its Lie derivative using SymPy. Then, use SciPy's fsolve to numerically find the roots of the function and its Lie derivative. If a non-zero root is found (violating the stability condition), generate counterexamples by sampling near the root (e.g., by perturbing with ϵ). Otherwise, check positive definiteness to confirm the candidate function is valid.
4. Counterexample Integration and Iterative Optimization: Merge all counterexamples generated from the candidate expressions and add them to the training set for updating the neural Lyapunov function. Repeat this process until a numerically valid analytical Lyapunov function (i.e., with no violating roots) is found, at which point the algorithm terminates.
5. Optional Compositional Extension: For high-dimensional networked systems (e.g., power systems), adopt a compositional neural Lyapunov function design. Use neural networks with shared parameters to model subsystem energy and interaction energy separately, then obtain the overall Lyapunov function through a weighted sum, and apply the same framework for training and symbolic regression.

### Method details

The core method of the CoNSAL framework consists of two main parts: the basic framework workflow and the compositional extension design, both centered around the interaction between neural network learning and symbolic regression.

1. Basic Framework Workflow: Iterative Loop of Neural Learning and Symbolic Regression
The framework includes an inner learning loop and an outer counterexample generation loop. The inner loop is based on a neural Lyapunov function (Equation 5), which uses an Input Convex Neural Network (ICNN) structure to ensure convexity, and updates parameters by minimizing the Lyapunov risk (Equation 6), executed every Nin steps. The outer loop is triggered every Nin steps. First, symbolic regression is performed using PySR: uniformly sample Np points in the state space, input them into the current neural network to obtain outputs. PySR, based on a genetic algorithm, generates n candidate analytical expressions of varying complexity, with operators including +, -, *, /, square, sin, cos, and 1-cos, to match the non-negative characteristics of Lyapunov functions. Then, compute the Lie derivative of the candidate expressions using SymPy, and numerically find roots using SciPy's fsolve. If a non-zero root is found (violating the stability condition), generate counterexamples by sampling near the root (e.g., by perturbing with ϵ). Otherwise, verify positive definiteness. The counterexamples are integrated into the training set for the next round of neural network updates. This process iterates until a numerically valid analytical Lyapunov function is found, at which point the algorithm terminates.

2. Specific Implementation of Symbolic Regression and Counterexample Generation Strategy
Symbolic regression is used not only to translate the neural network but also as a tool for discovering counterexamples. PySR provides multiple candidate expressions, allowing a trade-off between complexity and accuracy. Counterexample generation focuses on the vicinity of roots: for example, if the Lie derivative is zero at root r, gradually increase ϵ to find points where LfV(r+ϵ) > 0 as counterexamples. This method is more efficient than traditional SMT solvers and can cover a wider range of violation regions (as shown in Figure 4), avoiding the potential overfitting of SMT methods. Furthermore, the framework does not restrict PySR to produce only positive semi-definite forms; non-positive semi-definite expressions can become valid through constant optimization, increasing flexibility.

3. Compositional Neural Lyapunov Function Design
To scale to high-dimensional networked systems (e.g., power systems), the framework introduces a compositional design. Assume the system consists of m subsystems, each with known dynamics and symmetric structure. The overall Lyapunov function is expressed as V(x)=∑ ciVi(xi) + ∑ cijVij(xi,xj), where Vi(xi) and Vij(xi,xj) are modeled by neural networks with shared parameters for subsystem energy and interaction energy, respectively, and ci and cij are learnable coefficients. This reduces the input dimensionality, simplifying neural network training and subsequent symbolic regression. During training, the network parameters and coefficients are jointly updated by minimizing the overall Lyapunov risk. Symbolic regression is then applied separately to Vi and Vij to obtain analytical forms, which are combined for verification. This approach, inspired by the Input-to-State Stability (ISS) condition, can effectively handle large-scale systems.

### Further details

The experiments cover diverse nonlinear systems (e.g., inverted pendulum, Van Der Pol oscillator, power systems), demonstrating the broad applicability of the method. However, the verification is based on numerical root finding, which may have errors; ultimately, SMT is relied upon for formal verification to ensure rigor.

The framework allows symbolic regression to produce non-positive semi-definite expressions, which increases flexibility but may introduce additional optimization steps.

The code is open-sourced on GitHub, facilitating reproduction and extension, but the paper does not provide a specific URL, requiring readers to search for it.

### Related work

It is related to the neural Lyapunov control work by Chang et al. (2019), but CoNSAL replaces SMT verification with symbolic regression, improving scalability. It is similar to the symbolic regression for scientific discovery method by Cranmer et al. (2020), but focuses on Lyapunov function construction and counterexample generation. It also draws on the compositional certificate design by Zhang et al. (2023) to handle high-dimensional systems.

### Limitations and open questions

The main limitations include: First, reliance on numerical root-finding tools (e.g., fsolve), which may miss counterexamples due to local optima or errors, requiring multiple initial guesses to mitigate, but completeness cannot be guaranteed. Second, the method is currently designed for autonomous systems and does not explicitly handle control inputs or time-varying dynamics, limiting its application in broader control scenarios. Third, the compositional design assumes subsystem symmetry and simple interactions, which may not be suitable for asymmetric or complexly coupled systems. Future work could explore more robust root-finding algorithms, extend to non-autonomous or hybrid systems, and develop adaptive symbolic regression strategies to reduce computational overhead.

### Research directions

Does sharing a candidate across symmetric subsystems reduce search cost without masking unstable coupling terms? Verify the assembled certificate on the joint state space.
