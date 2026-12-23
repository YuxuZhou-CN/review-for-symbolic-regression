---
id: mdbench
title: 'MDBench: Benchmarking Data-Driven Methods for Model Discovery'
authors:
- Amirmohammad Ziaei Bideh
- Aleksandra Georgievska
- Jonathan Gryak
publication_year: 2026
venue: AAAI
status: conference
paper_type: benchmark
primary_category: evaluation
tags:
- benchmark
- dynamical-systems
llm_roles: []
arxiv: '2509.20529'
preprint_year: 2025
revised: '2026-01-24'
doi: 10.1609/aaai.v40i24.39056
paper_url: https://doi.org/10.1609/aaai.v40i24.39056
code_url: https://github.com/gryaklab/mdbench
dataset_url: https://doi.org/10.5281/zenodo.17611099
---

# MDBench: Benchmarking Data-Driven Methods for Model Discovery

## Overview

MDBench compares data-driven methods for discovering dynamical models, including differential equations. Its datasets and evaluation scripts are separate resources.

## Evidence and interpretation

The authors split trajectories by time into 60% training, 20% validation and 20% test. Tune on validation only. Compare trajectory prediction, coefficient error and support recovery separately, including noise and differentiation settings.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

1. Limited and fragmented coverage of existing benchmarks. Although some symbolic regression or scientific discovery benchmarks exist (e.g., SRBench, PDEBench), they mostly focus on time-invariant regression problems for single equations or only evaluate black-box prediction models, lacking a comprehensive evaluation of model discovery for dynamical systems, especially PDEs. For instance, SRBench does not involve differential equations, PDEBench only evaluates solvers rather than symbolic equation discovery, and other benchmarks (e.g., Gilpin et al.) include chaotic ODEs but evaluate a limited number of methods and neglect model complexity analysis. This results in a lack of a unified, standardized testbed within the field for fairly comparing the capabilities of different algorithms in discovering interpretable dynamical models.

2. Existing datasets fail to adequately capture the complexity of real-world dynamical systems. PDE systems commonly used in the literature (e.g., Burgers, KdV equations) are often relatively simple and low-dimensional, failing to represent real-world phenomena in fields like fluid dynamics and thermodynamics that involve spatially dependent forcing, high-dimensional state variables, or complex boundary conditions. This gap limits the assessment of algorithm robustness and generalization ability in more challenging scenarios.

3. Lack of systematic and consistent method evaluation. Different studies often use custom datasets, noise models, evaluation metrics, and hyperparameter settings, making cross-method comparisons difficult and irreproducible. Furthermore, many evaluations do not adequately consider noise robustness, computational efficiency, and the trade-off between equation complexity and accuracy, which are crucial for practical applications.

### Illustrative example

A heat equation with piecewise forcing tests more than interpolation: smoothing a discontinuity can distort estimates of spatial derivatives. In a fluid system such as Navier–Stokes, also record which state variables are observed. Otherwise the same error metric can conceal different sources of difficulty.

### Workflow

![mdbench — MDBench](../images/MDBench.png)

*Source: [paper](https://arxiv.org/abs/2509.20529), Figure 1 (as numbered in the archived illustration).*

1. Data Preparation and Preprocessing: Generate or load observed trajectory data for each dynamical system (ODE/PDE). For PDE systems, use finite difference methods to precompute state variables and their spatial derivatives up to the fourth order, construct a symbolic feature library, and set the time derivative as the target variable.
2. Noise Simulation and Data Splitting: Add Gaussian multiplicative noise with different signal-to-noise ratios to clean data to evaluate robustness. Subsequently, split the dataset along the time dimension into training, validation, and test sets at a 60%/20%/20% ratio.
3. Hyperparameter Tuning and Model Training: For each method-dataset pair, perform a search over a predefined hyperparameter grid. Use a composite fitness function balancing equation complexity and prediction accuracy to select the best configuration on the validation set. Then, retrain the model on the combined training and validation sets using the selected hyperparameters.
4. Evaluation and Metric Calculation: Evaluate the trained models on the held-out test set. Core metrics include the normalized mean squared error of predicted time derivatives (measuring trajectory-level prediction fidelity) and the complexity of the equation expression tree (encouraging parsimony), thereby systematically comparing the accuracy and interpretability of different methods.
5. Result Analysis and Comparison: Aggregate performance metrics for all methods under different noise levels and system types (ODE/PDE). Conduct statistical tests (e.g., Wilcoxon signed-rank test) to identify significant performance differences and visualize results to highlight the strengths, weaknesses, and current limitations of each method class.

### Method details

The core method section of this paper details the design and implementation of the MDBench benchmarking framework, focusing on its systematic evaluation pipeline and the benchmarking of four major classes of model discovery methods.

1. Standardized Pipeline of the Benchmark Framework. MDBench establishes a unified pipeline covering data preparation, noise injection, hyperparameter tuning, training, and evaluation. For PDE systems, a key preprocessing step is using a finite difference package (findiff) to compute state variables and their spatial derivatives up to the fourth order, constructing a symbolic feature library that allows general methods originally designed for supervised learning to be applied to PDE discovery. Evaluation metrics include normalized mean squared error (measuring the accuracy of predicted time derivatives) and equation complexity (based on the count of nodes and operators in the expression tree). A composite fitness function (balancing NMSE and complexity) guides hyperparameter selection. Data is split along the time dimension (60% training, 20% validation, 20% test), and uniform experimental conditions (e.g., 12-hour time limit, specific hardware configuration) are set to ensure fair comparison.

2. Systematic Evaluation of Four Classes of Model Discovery Methods. Based on the classification in Section 2, MDBench selects 12 representative methods for benchmarking:
   - **Linear Models**: Includes SINDy (for ODEs), PDEFIND (for PDEs), WSINDy (weak form for improved robustness), ESINDy (ensemble learning), and DeepMoD (neural network combined with sparse regression). These methods represent equations as sparse linear combinations of candidate basis functions, promoting sparsity via LASSO, etc. Their advantage is generally greater robustness under noise and producing simpler equations, but they are limited by the linear assumption and construction of the basis function library.
   - **Genetic Programming Methods**: Represented by PySR and Operon. They use evolutionary operators (e.g., crossover, mutation) to search the space of expression trees for the best-fitting equation. Their advantage is not relying on a predefined basis function library, allowing discovery of more complex nonlinear structures. However, they may struggle with convergence in large search spaces and are sensitive to noise, potentially leading to overfitted complex equations.
   - **Deep Learning Methods**: Includes EQL (using symbolic operators as neural network activation functions) and uDSR (a recurrent neural network unifying GP, LM, and LSPT methods). These methods leverage the representational power of neural networks. EQL is fully differentiable, facilitating integration, while uDSR is trained via risk-seeking policy gradients and performs well on SRBench. However, they have high computational costs and may be limited by weak reward signals.
   - **Large-Scale Pretrained Methods**: Exemplified by ODEFormer (a Transformer for ODEs) and End2end (an end-to-end Transformer). They are pretrained on large corpora of synthetic equations and then quickly infer on new data. Inference speed is fast, but they may struggle to generalize to real dynamical systems whose distribution differs from the training data, and performance degrades under noise.

3. Experimental Setup and Handling Challenges. To accommodate method differences, MDBench employs automated hyperparameter tuning and uses subsampling for methods constrained by memory or runtime (e.g., DeepMoD, uDSR) on large datasets. Evaluation focuses not only on performance under clean data but also systematically tests robustness under noise with SNRs from 40 dB to 10 dB. For PDEs, since high-order spatial derivatives amplify noise, the evaluation specifically highlights method sensitivity to this challenge, revealing the advantage of linear models in low-noise PDE settings and the lower prediction error of genetic programming methods in low-noise ODE settings.

### Further details

1. Resources and Reproducibility: The authors provide complete open-source code (GitHub), datasets (Zenodo), and an extended version (arXiv), greatly promoting research reproducibility and subsequent community use and extension.
2. Computational Efficiency Considerations: The benchmark explicitly records the training time differences among methods. For example, SINDy and Operon are the most computationally efficient, while EQL and uDSR are orders of magnitude slower, providing practical guidance for method selection in real-world applications.
3. Handling Method Limitations: The paper candidly points out that certain methods (e.g., End2end, EQL) could not complete all PDE evaluations due to implementation issues or input dimension limitations, and explains the handling approach (e.g., subsampling). This increases the transparency and utility of the benchmark.

### Related work

This paper is closely related to and directly compares with several existing benchmark works: SRBench (symbolic regression benchmark, but focused on static equations), PDEBench (PDE solving benchmark, but evaluates black-box models), Gilpin et al.'s chaotic ODE benchmark, cp3-bench (cosmology domain), etc. MDBench extends and integrates the scope of these works by covering ODEs/PDEs, focusing on model discovery algorithms, introducing new datasets, and providing systematic evaluation.

### Limitations and open questions

Limitations and future work directions of this paper include: 1) The benchmark currently relies primarily on simulated data; future work could incorporate more real-world experimental datasets to test method performance under practical challenges like measurement errors and non-uniform sampling. 2) The evaluated equation complexity metric is relatively basic; future work could explore more refined semantic complexity or physical consistency metrics. 3) Some methods (e.g., some LSPT methods) performed poorly due to pretraining data distribution differences or implementation limitations; future work could focus on improving these methods or better adapting them to dynamical system discovery tasks. 4) The benchmark does not yet cover all emerging method types (e.g., new reinforcement learning variants); the framework's extensibility allows for the continuous integration of more algorithms and datasets in the future.

### Research directions

Stratify results by noise, dimension, derivative order and compute budget. Which failures arise in numerical differentiation rather than structure selection?
