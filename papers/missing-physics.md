---
id: missing-physics
title: Experimental Design for Missing Physics
authors:
- Arno Strouwen
- Sebastian Micluţa-Câmpeanu
publication_year: 2025
venue: IFAC-PapersOnLine
status: journal
paper_type: method
primary_category: priors
tags:
- experimental-design
- universal-differential-equations
llm_roles: []
arxiv: '2604.01231'
preprint_year: 2026
revised: null
doi: 10.1016/j.ifacol.2025.07.192
paper_url: https://doi.org/10.1016/j.ifacol.2025.07.192
code_url: null
dataset_url: null
---

# Experimental Design for Missing Physics

## Overview

The authors study which experiment to run next when a differential-equation model has missing physics. A universal differential equation represents the missing component before symbolic approximation.

## Evidence and interpretation

The bioreactor example uses 15 hourly substrate measurements per experiment; the target is the Monod law $\mu(C_s)=\mu_{\max}C_s/(K_s+C_s)$ for $K_s>0$, $C_s\ge0$ (Eqs. 2–3). For a growth-rate model, an informative experiment must distinguish plausible rate laws, not merely add samples in a well-observed regime. Validate on trajectories not used to choose the experiment.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

1. Limitations of Traditional Model-Based Experimental Design: Existing methods mainly focus on precise parameter estimation or discrimination among a limited set of model structures, and cannot handle missing physics problems where the model structure is completely unknown. For example, in bioreactors, when the functional form of the specific growth rate is unknown, traditional techniques lack a direct mechanism to explore the continuous expression space.

2. Challenges in Data Efficiency and Information Quality: Machine learning methods such as universal differential equations and symbolic regression require high-quality data to successfully recover the true model structure, but neural networks themselves are data-hungry and have poor extrapolation capabilities. If data collection is not informative, fitting may only be valid within the measurement region and fail to generalize to unobserved regions, thus hindering the discovery of correct physical laws.

3. Insufficient Method Integration and Automation: Although existing work combines universal differential equations and symbolic regression, the experimental design step often relies on random or heuristic strategies, lacking systematic optimization of data collection to accelerate model discovery. This leads to resource waste and slow convergence, especially in complex systems where multiple experiments are needed to distinguish numerous candidate expressions.

### Illustrative example

Taking a bioreactor as an example, where the specific growth rate μ is an unknown function (the true form is the Monod equation). Traditional experimental design methods cannot directly handle completely unknown model structures. The proposed method first fits initial experimental data using a universal differential equation (neural network), then generates a set of candidate symbolic expressions (e.g., constant functions, linear functions) via symbolic regression. Next, when designing the second experiment, the control input (feed rate) is optimized so that different candidate models produce maximum differences in state predictions. Specifically, the algorithm finds that a high feed rate causes candidate models to diverge in predicting substrate concentration: one group predicts μ continuously increasing with Cs, while another group predicts μ remaining below 0.1/h. By collecting data under such discriminative conditions, unreasonable candidate models can be quickly eliminated, allowing structures closer to the true Monod equation to rise to the top. After three sequential experiments, the Monod equation ranks highest in symbolic regression scores, whereas random experiments fail to recover the true model.

### Workflow

1. Initial Experiment and Universal Differential Equation Fitting: Conduct a baseline experiment (e.g., zero control) and collect state measurement data; replace the unknown function part of the model with a neural network, train the universal differential equation to fit the data, obtaining an initial black-box approximation of the missing physics.
2. Symbolic Regression for Candidate Model Generation: Based on the predictions of the universal differential equation at measurement time points, apply symbolic regression (genetic algorithm searching expression trees) to generate a set of symbolic expressions that match the neural network output, retaining the top M candidate structures ranked by accuracy and complexity.
3. Model Discrimination Experimental Design: Compute the maximum squared difference in predicted outputs between all pairs of candidate model structures, optimize the control input to maximize the average of these differences, thereby designing the next experiment to cause candidate models to diverge in key regions.
4. Sequential Iteration and Model Refinement: Execute the new experiment, collect data, retrain the universal differential equation, and reapply symbolic regression to update the candidate model set; repeat steps 2-4 until candidate models converge or resources are exhausted, finally outputting the highest-scoring symbolic expression as the discovered missing physics.

### Method details

The core of the proposed method is a sequential experimental design framework for efficiently discovering missing physics, combining universal differential equations, symbolic regression, and model discrimination optimization. The workflow consists of three key modules: universal differential equation fitting, symbolic regression candidate generation, and experimental design based on maximizing differences.

1. Universal Differential Equation Fitting Module: Replace the unknown function part of the system with a neural network, as shown in Equation (6). The input is a preprocessing function g(x), and the output is an approximation of the missing physics. During training, the L2 loss function and L-BFGS optimizer are used. The network structure has two hidden layers (5 units each), with tanh activation functions and a sigmoid output layer. The differential equation is solved using the Rodas5P algorithm, handling discontinuities from piecewise constant control. This module provides a differentiable black-box model as the basis for symbolic regression.

2. Symbolic Regression Candidate Generation Module: Based on the predictions of the universal differential equation (at measurement time points), apply a symbolic regression algorithm to search the mathematical expression space. Implemented using SymbolicRegression.jl, it traverses expression trees via a genetic algorithm, balancing accuracy and complexity (number of nodes). The operator set includes exponential, sine, cosine, addition, subtraction, multiplication, and division. It runs for 1000 iterations, tracking the top M=10 candidate structures with deduplication to avoid repeated forms. This module outputs a set of human-readable symbolic expressions, such as constant, linear, or Monod-type functions, as candidate physical models.

3. Experimental Design Optimization Module: To discriminate among candidate models, an improved T-optimal design criterion is proposed. As shown in Equation (8), it computes the maximum squared difference in predicted outputs between all pairs of candidate models and maximizes the average difference. The control input u(t) is parameterized as a piecewise constant function, jumping at measurement time points. An optimization algorithm (adaptive de rand 1 bin) is used to find the optimal control sequence, constrained within [umin, umax]. The goal is to cause significant divergence in candidate model predictions in key state regions (e.g., substrate concentration in a bioreactor), thereby collecting the most informative data. This module runs iteratively, updating the candidate set after each experiment to progressively refine model discovery.

### Further details

1. Implementation details rely on the Julia ecosystem: The method heavily depends on packages such as ModelingToolkit.jl, DifferentialEquations.jl, and SymbolicRegression.jl, reflecting the advantage of reproducible computation but potentially affecting portability to other platforms.

2. Fixed hyperparameters may limit adaptability: The paper mentions that hyperparameters such as network structure and symbolic regression iterations remain constant across experiments. Future work should investigate online adaptive tuning to further improve performance.

3. Scalability discussion: The authors note that the method can handle missing physics with multiple inputs and outputs and allows optimization of other design variables (e.g., measurement times, initial conditions), offering potential for more complex applications.

### Related work

This paper is directly related to Universal Differential Equations (Rackauckas et al., 2020) and symbolic regression (Koza, 1994), while also citing literature on model-based experimental design (Franceschini and Macchietto, 2008) and T-optimal designs (Uciński and Bogacka, 2005). It continues the work of Versyck et al. (1997) and Telen et al. (2012) on the bioreactor case study.

### Limitations and open questions

1. Hyperparameters require manual setting: The neural network structure and symbolic regression parameters are fixed in the current framework. Future work should develop automatic tuning mechanisms to achieve fully online adaptive experimental design.

2. Only handles pure missing function problems: The method assumes only the functional form is unknown, while real scenarios often involve unknown parameters simultaneously. Future work could incorporate parameter estimation criteria for multi-objective optimization.

3. High computational cost: Sequential iteration involves multiple differential equation solves, neural network training, and global optimization, which may be inefficient for high-dimensional systems. Acceleration strategies such as parallelization or model simplification need to be studied.

### Research directions

Close the loop by fitting plausible rate laws, designing a measurement where their predictions differ and checking whether the new observation actually resolves the ambiguity.
