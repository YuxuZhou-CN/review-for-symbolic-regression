---
id: dysymnet
title: A Neural-Guided Dynamic Symbolic Network for Exploring Mathematical Expressions from Data
authors:
- Wenqiang Li
- Weijun Li
- Lina Yu
- Min Wu
- Linjun Sun
- Jingyi Liu
- Yanjie Li
- Shu Wei
- Deng Yusong
- Meilan Hao
publication_year: 2024
venue: ICML
status: conference
paper_type: method
primary_category: search
tags:
- reinforcement-learning
- symbolic-networks
llm_roles: []
arxiv: '2309.13705'
preprint_year: 2023
revised: '2024-06-01'
doi: null
paper_url: https://proceedings.mlr.press/v235/li24ap.html
code_url: https://github.com/AILWQ/DySymNet
dataset_url: https://github.com/AILWQ/DySymNet/tree/main/data
---

# A Neural-Guided Dynamic Symbolic Network for Exploring Mathematical Expressions from Data

## Overview

DySymNet uses reinforcement learning to choose architectures for symbolic networks and optimizes the resulting models. The search is over networks of symbolic operations.

## Evidence and interpretation

A sparse network and a small expanded equation need not have the same complexity. Specify whether shared intermediate computations are counted once or each time they are used.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

1. **Limitations of Traditional GP Methods**: Genetic programming-based symbolic regression methods represent expressions as binary trees and search for high-fitness solutions in a vast function space through iterative evolution. While capable of handling nonlinear problems, these methods often produce complex expressions, incur high computational costs, and are highly sensitive to hyperparameters, making the optimization process difficult.

2. **Shortcomings of Early Neural Network Methods**: Methods represented by the Equation Learner (EQL) use fully connected networks with predefined architectures, where activation functions are elementary functions. This approach constrains the search space by optimizing a predefined network, but its fixed network architecture limits the complexity of predictable expressions and lacks flexibility for different specific problems.

3. **Common Challenges of Current Mainstream Methods**: Current mainstream symbolic regression methods, whether search-from-scratch (e.g., reinforcement learning-based methods directly searching expression trees) or large-scale pre-trained Transformer methods, face significant challenges. Search-from-scratch methods (e.g., DSR and its variants) directly search for expression trees in a vast function space, leading to difficulties in handling high-dimensional problems and optimizing constants. While Transformer-based methods offer fast inference, they are inductive and rely on large-scale pre-training on synthetic data. When the given data distribution differs from the training data, or the input variable dimension exceeds what was seen during pre-training, these methods may encounter generalization issues, and model performance heavily depends on the training set.

### Illustrative example

DySymNet searches over symbolic network architectures rather than directly mutating expression trees. For instance, when tackling a high-dimensional physical law discovery task, traditional genetic programming or reinforcement learning-based methods need to directly search for expression trees in a vast function space (e.g., all possible combinations of operators), which often leads to low search efficiency and difficulty in constant optimization. In contrast, DYSYMNET uses an RNN controller to first sample and generate an architecture description of a symbolic network (including the number of layers, the number and types of operators per layer), then instantiates the network and performs end-to-end training. This network itself is a fully connected feedforward network whose neurons represent basic algebraic operation building blocks (e.g., addition, multiplication, sine function). By adopting this "design network structure first, then optimize network parameters to obtain the expression" approach, DYSYMNET transforms the combinatorial explosion problem of expression search into a more controllable problem of network architecture search and parameter optimization, thus enabling more effective handling of high-dimensional inputs and constant learning.

### Workflow

![dysymnet — neural_guided_DYSYMNET](../images/neural_guided_DYSYMNET.png)

*Source: [paper](https://proceedings.mlr.press/v235/li24ap.html), Figure 2 (as numbered in the archived illustration).*

1. **Architecture Sampling**: A recurrent neural network (RNN) controller is used to sample a batch of architecture descriptions for DYSYMNET in an autoregressive manner. This process is modeled as a Markov decision process, where the controller sequentially outputs the number of layers, the number of operators per layer, and the specific type of each operator.
2. **Network Instantiation and Training**: Based on the sampled architecture description, the corresponding symbolic network is instantiated. This network is a fully connected feedforward network with learnable weights and biases. The network is trained using backpropagation and weight pruning techniques. The objective function includes a mean squared error loss and an L*0.5 regularization term to promote sparsity, balancing accuracy and expression simplicity.
3. **Constant Refinement and Controller Update**: The trained symbolic network can be parsed into a mathematical expression. Constants within this expression are refined using the BFGS nonlinear optimization algorithm to achieve better fitting. Then, based on the fitting accuracy of the refined expression (reward calculated via compressed MSE), the risk-seeking policy gradient and an entropy regularization term are used to update the parameters of the RNN controller, encouraging exploration and generation of higher-performing network architectures.

### Method details

The core of the DYSYMNET method is a neural-guided dynamic symbolic network search and optimization framework. Its method flow, key modules, and optimization strategies can be elaborated as follows:

1. **Dynamic Symbolic Network Architecture and Representation**: DYSYMNET itself is a symbolic network with a flexible and variable architecture, rather than a fixed one. It is a fully connected feedforward network whose number of layers (L), and the number and types of operators per layer are dynamically determined by an RNN controller. Each network layer consists of a linear mapping phase and a nonlinear transformation phase. The linear mapping maps the output of the previous layer to an intermediate representation. The nonlinear transformation phase is composed of two types of operator units: unary operator units (e.g., identity mapping, sine, cosine, exponential function) and binary operator units (e.g., addition, subtraction, multiplication, division). These operators are selected from a predefined function library F. The final layer of the network is a linear readout layer without operator units. The output of the entire network can be parsed into a mathematical expression ˜f(·).

2. **Training and Sparsification of the Symbolic Network**: The symbolic network has its own learnable parameters Θ (weights and biases), trained end-to-end via backpropagation. To obtain concise and interpretable expressions, the method employs a dual strategy. First, hard constraints are imposed on network depth (maximum 5 layers) and width (maximum 6 neurons). Second, a regularization term is added to the training objective to sparsify weights, followed by pruning after training. Specifically, the training objective includes a mean squared error loss and an L*0.5 regularization term. L*0.5 regularization is a variant of L1 regularization that promotes stronger sparsity without overly penalizing weight magnitudes. A smooth version of L*0.5 is used to avoid gradient singularities. After training, weights with absolute values less than 0.01 are set to zero, resulting in a sparse network structure and thus a concise expression. Additionally, an adaptive gradient clipping strategy is proposed to enhance training stability, dynamically adjusting the clipping threshold based on a moving average of the gradient norm.

3. **Reinforcement Learning-based Architecture Search and Optimization**: The RNN controller is responsible for generating the architecture description of the symbolic network. The generation process is modeled as a Markov decision process, where the controller sequentially takes "actions" to determine the architecture parameters (number of layers, number of operators per layer, operator types). After generating a complete architecture, the corresponding symbolic network is instantiated and trained, yielding the expression ˜f(·). The BFGS algorithm is used to refine the constants in the expression, obtaining ˜f*(·). Then, a reward is calculated based on the fitting accuracy of ˜f*(·) on the data (R = 1 / (1 + MSE)). Since the reward signal is non-differentiable with respect to the controller parameters θc, a policy gradient method is used to optimize the controller. The paper notes that the standard policy gradient objective (optimizing average performance) does not align with the goal of symbolic regression, which focuses on the performance of the best sample. Therefore, the risk-seeking policy gradient is adopted, whose objective Jrisk(θc; ε) is to maximize the expected reward of samples in the top ε quantile of the reward distribution. This focuses training on improving the performance of the best samples. Furthermore, an entropy regularization term Jentropy is added to encourage exploration and prevent premature convergence of the policy. The controller, symbolic network training, and constant refinement processes iterate until an expression meeting performance requirements is obtained.

### Further details

1. **Comprehensive Experimental Validation**: The paper conducts extensive experiments on low-dimensional standard benchmark datasets (e.g., Nguyen, Keijzer) and high-dimensional SRBench datasets (including Feynman, Strogatz, and Black-box), comparing against various representative baselines including uDSR, NGGP, NeSymReS, and EQL, demonstrating its advantages in fitting accuracy (R2) and model simplicity.

2. **Ablation Study**: The paper validates the effectiveness of its key components through ablation experiments, including regularization and pruning (RC), policy gradient (PG), and adaptive gradient clipping (AGC). Experiments show that removing these components leads to a decrease in solution accuracy on the Nguyen and Feynman benchmarks, confirming their contribution to overall performance.

3. **Noise Robustness and Practical Application Potential**: The paper specifically sets up research questions (RQ3 and RQ4) to explore DYSYMNET's robustness to noise and its potential application in discovering real-world physical laws. Although detailed results are not expanded in the abstract, this indicates the authors' concern for the method's practicality in complex real-world scenarios.

### Related work

In the related work section, the paper explicitly categorizes symbolic regression methods into two main types: search-from-scratch methods and Transformer-based methods. DYSYMNET is related to genetic programming methods (e.g., traditional GP), reinforcement learning-based methods (e.g., DSR, NGGP), and early neural network methods (e.g., EQL) within the former category, attempting to address their limitations in search space, high-dimensional processing, and constant optimization. Simultaneously, it differs from inductive Transformer-based methods (e.g., SymbolicGPT, NeSymReS), which rely on large-scale pre-training, whereas DYSYMNET is a method that searches and optimizes for each specific task.

### Limitations and open questions

Potential limitations:  extending the method to more complex operator libraries or domain-specific constraints, further optimizing search efficiency to handle higher-dimensional or larger-scale datasets, and exploring how to incorporate prior knowledge to guide the network architecture search process.

### Research directions

Compare the best and average sampled network as controller objectives. Does either lead to simpler expressions after expansion and coefficient optimization?
