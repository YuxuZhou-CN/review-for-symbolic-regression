---
id: physical-sciences
title: Introduction to the Special issue on symbolic regression in the physical sciences
authors:
- Deaglan J. Bartlett
- Harry Desmond
- Pedro G. Ferreira
- Gabriel Kronberger
publication_year: 2026
venue: Philosophical Transactions of the Royal Society A
status: journal
paper_type: survey
primary_category: evaluation
tags:
- survey
- physics
llm_roles: []
arxiv: '2512.15920'
preprint_year: 2025
revised: null
doi: 10.1098/rsta.2024.0600
paper_url: https://doi.org/10.1098/rsta.2024.0600
code_url: null
dataset_url: null
---

# Introduction to the Special issue on symbolic regression in the physical sciences

## Overview

This introduction surveys contributions to a special issue on symbolic regression in physics. The journal title differs from the preprint title, but the manuscript links directly to the published DOI.

## Evidence and interpretation

The examples motivate symmetry, asymptotic behavior and theoretical constraints. They are not results of a common benchmark run by the introduction's authors.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

1. Scalability and Computational Complexity Challenges: A major challenge facing symbolic regression is the difficulty of scaling to high-dimensional problems, as the space of possible expressions grows rapidly with the number of input variables. Existing methods face computational limitations when searching large mathematical expressions or handling a large number of input variables, necessitating the development of more efficient heuristics and search strategies. Even with a restricted operator set or bounded expression complexity, the cost depends on the grammar and the allowed expression size, and exhaustive methods face a clear trade-off between optimality, cost, and functional flexibility.

2. Insufficient Robustness to Noise and Overfitting: Symbolic regression algorithms need to be robust to data noise, outliers, and systematic measurement errors to ensure that extracted insights are genuine physical insights rather than reproduced artifacts. Traditional fitting metrics like mean squared error are insufficient for evaluating the usefulness of symbolic models, as good interpolation does not guarantee reasonable extrapolation or physical plausibility. Furthermore, with limited or noisy data, algorithms are prone to producing spurious or overly complex equations, leading to overfitting. This highlights the need for incorporating complexity control principles, such as the minimum description length.

3. Limitations in Physical Meaning Validation and Prior Knowledge Integration: The risk of identifying mathematically correct but physically meaningless expressions persists. Therefore, domain knowledge is crucial for formulating well-posed problems, selecting appropriate operators and constraints, and assessing whether discovered relationships correspond to genuine mechanisms rather than spurious correlations. Although existing work attempts to integrate prior knowledge, such as through existing fits, physical symmetries, or analytically driven extrapolation behavior, how to systematically incorporate these constraints into the search process and evaluate their impact remains an incompletely resolved challenge, limiting the widespread application of symbolic regression in complex physical systems.

### Illustrative example

In a hypothetical galactic dynamics problem, a language model might suggest angular momentum and the gravitational potential as inputs. An informative comparison would give the same search budget to a system without these suggestions, then check limiting behavior beyond the fitted range. This is a reading-group proposal, not an experiment reported in the introduction.

### Organization of the review

As a review paper, this work systematically organizes symbolic regression methods, focusing on their application in the physical sciences. The authors discuss in detail the core aspects of symbolic regression from a methodological perspective, existing technical classifications, and future development directions.

1. Core Methodological Considerations for Symbolic Regression: The paper emphasizes that the successful application of symbolic regression is highly dependent on the nature of the problem and the execution of the search. A critical first step is strategic problem selection – symbolic regression is most likely to yield significant benefits when the goal is to obtain a potentially interpretable explicit mathematical model and a simple underlying relationship is expected. Unlike deep neural networks that focus solely on predictive accuracy, symbolic regression can work on smaller datasets, but noisy or insufficient data can lead to spurious or overly complex equations. Furthermore, defining and constraining the search space through mathematical building blocks (variables, constants, operators) and their combination rules is a key factor determining the success of symbolic regression. An overly restrictive search space may exclude the discovery of more likely equations, while an excessively large space can make the search computationally intractable or increase the risk of finding complex equations that overfit the data. The choice of basis functions should ideally be guided by domain knowledge of the system being modeled.

2. Technical Routes of Existing Symbolic Regression Methods: Although the paper does not explicitly categorize methods into deterministic/GP-based/NN-based, it mentions various technical routes through historical review and examples. Early systems include rule-based equation discovery methods (e.g., Lenat's Automated Mathematician, BACON, ABACUS, LAGRANGE). Genetic Programming (GP), an evolutionary algorithm, was introduced and popularized in the 1990s, with modern implementations including PySR and PyOperon. Later, evolutionary and rule-based methods were combined in systems like AI Feynman or AI Descartes. Systems relying on deep learning and reinforcement learning include EQL and uDSR. Recently, several different methods based on end-to-end learning, Transformers, and foundation models have been proposed. These methods have distinct characteristics: GP performs implicit feature selection through evolutionary selection pressure, automatically identifying the most relevant input variables for low-dimensional equations from high-dimensional datasets; whereas neural network-based methods may be better suited for handling large-scale data or complex patterns but are generally less interpretable than symbolic methods.

3. Frontier Directions for Future Method Development: The paper particularly emphasizes two promising future directions: the integration of prior scientific knowledge and the synergistic combination with modern AI techniques like deep learning, reinforcement learning, or large language models. Regarding the integration of prior knowledge, examples include symmetries (e.g., translational, rotational, parity), conservation laws (e.g., conservation of energy, momentum, or mass), known asymptotic behavior or boundary conditions, partial or incomplete theoretical models, and dimensional homogeneity. Explicitly incorporating such constraints effectively reduces the search space and guides the algorithm towards more meaningful and physically plausible solutions. Regarding the combination with foundation models, large language models can analyze scientific literature or problem descriptions to suggest relevant physical variables, potential functional forms, or applicable physical principles, thereby helping to define and constrain the search space for symbolic regression; they can also translate complex mathematical expressions discovered by symbolic regression into intuitive natural language explanations, making the results more accessible to a broader scientific audience or helping to formulate new hypotheses. Furthermore, LLMs can assist with the practical aspects of symbolic regression, such as generating code to set up symbolic regression experiments, implementing discovered models in simulation environments, or interfacing symbolic regression algorithms with data acquisition systems. This synergy has the potential to bridge the gap between purely data-driven discovery and theory-driven simulation, enabling more powerful and flexible modeling of complex physical phenomena.

### Further details

The specific application cases mentioned in the paper are noteworthy, including inferring the analytical profile of galaxy clusters from weak lensing data, determining analytical expressions for the properties of metal alloy materials, and building efficient simulation surrogate models for physics beyond the Standard Model. These examples demonstrate the practical utility of symbolic regression across different subfields of physics.

Furthermore, the paper emphasizes that evaluating symbolic regression models requires going beyond traditional fitting metrics to consider interpretability, parsimony, and robustness under uncertainty. Methods like the minimum description length are proposed as principled mechanisms for complexity control, providing an important evaluation framework for future research.

Finally, the paper points out that the computational and combinatorial burden of symbolic regression remains a fundamental constraint. Even with a restricted operator set or bounded expression complexity, the candidate count can grow rapidly with expression size, suggesting the continued need for developing hierarchical or hybrid modeling approaches to extend its applicability.

### Related work

Through its historical review and meeting introduction, the paper references several related studies, including early rule-based systems (e.g., BACON, ABACUS), genetic programming implementations (e.g., PySR, PyOperon), combined methods (e.g., AI Feynman, AI Descartes), and deep learning-based methods (e.g., EQL, uDSR). These works collectively form the technical lineage of symbolic regression method development.

### Limitations and open questions

The paper acknowledges that symbolic regression still faces several shortcomings: limitations in scaling to high-dimensional problems, sensitivity to noise and overfitting, and the risk of discovering mathematically correct but physically meaningless expressions. Future work needs to develop more efficient search strategies to improve scalability, improve robustness methods to handle noise and uncertainty in real-world data, and more deeply integrate domain-specific knowledge to guide the discovery process. Furthermore, creative synergy with AI techniques like large language models, and increasing applications to practical problems in the physical sciences, will be key directions for advancing the field.

### Research directions

Use asymptotic and symmetry checks to screen proposals from language models. Which checks remain informative outside the scale range used to fit the coefficients?
