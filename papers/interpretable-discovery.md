---
id: interpretable-discovery
title: 'Interpretable scientific discovery with symbolic regression: a review'
authors:
- Nour Makke
- Sanjay Chawla
publication_year: 2024
venue: Artificial Intelligence Review
status: journal
paper_type: survey
primary_category: evaluation
tags:
- survey
- interpretability
llm_roles: []
arxiv: '2211.10873'
preprint_year: 2022
revised: '2023-05-02'
doi: 10.1007/s10462-023-10622-0
paper_url: https://doi.org/10.1007/s10462-023-10622-0
code_url: null
dataset_url: null
---

# Interpretable scientific discovery with symbolic regression: a review

## Overview

This review connects genetic programming and deep learning approaches to interpretable equation discovery. Figure 2 presents the taxonomy; Table 1 compares methods by their design choices. This is not a common-budget benchmark.

## Evidence and interpretation

Interpretability may mean short syntax, physically meaningful variables or ease of inspection. These criteria can disagree even for algebraically equivalent forms.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

1. Existing symbolic regression literature is relatively scattered, lacking a comprehensive survey that simultaneously covers problem definitions, benchmark datasets, evaluation metrics, method classification, tool applications, and future directions. Existing surveys often lean towards a specific perspective, e.g., emphasizing only physical applications, discussing only genetic programming, or focusing only on certain specific technical routes, making it difficult for readers to establish a holistic knowledge framework.

2. Symbolic regression methods themselves have various limitations. For example, genetic programming-based methods, while having high predictive accuracy, struggle to scale to high-dimensional datasets and are sensitive to hyperparameters. Linear regression-based methods, while stable and easy to analyze, suffer from high computational complexity, are prone to search space explosion, and cannot handle complex structures like function multiplication. These limitations restrict the widespread deployment of symbolic regression in practical applications.

3. Symbolic regression faces challenges at the application level, especially in critical domains requiring high interpretability (e.g., healthcare). Although symbolic regression can produce interpretable mathematical models, existing methods often require a trade-off between accuracy, generalization ability, and computational efficiency, affecting their practicality in real-world problems. Furthermore, while benchmark evaluation platforms like SRBench provide a comparison framework, fair comparison between methods remains difficult.

### Illustrative example

The survey distinguishes four families: regression-based methods, expression tree-based methods, physics-inspired methods, and mathematics-inspired methods. For instance, within expression tree-based methods, the authors detail different technical routes such as genetic programming, Transformer neural networks, and reinforcement learning, and analyze their respective advantages and disadvantages. This classification not only covers traditional methods like genetic programming but also incorporates emerging deep learning approaches, helping readers understand the core ideas and applicable scenarios of different technical routes. Furthermore, the authors created a "living survey" to continuously update the latest research in the symbolic regression field. This dynamic tracking mechanism enhances the timeliness and practicality of the survey, providing researchers with a continuously updated resource repository.

### Workflow

![interpretable-discovery — interpretable_sci_discovery_SR_review](../images/interpretable_sci_discovery_SR_review.png)

*Source: [paper](https://doi.org/10.1007/s10462-023-10622-0), Figure 2 (as numbered in the archived illustration).*

1. Problem Definition Section: Introduces the basic problem definition of symbolic regression, including data, function classes, loss functions, and optimization objectives, establishing a unified context for subsequent method discussions.
2. Method Classification Section: Divides symbolic regression methods into four major categories (regression-based, expression tree-based, physics-inspired, mathematics-inspired) and systematically reviews representative algorithms and technical characteristics for each category.
3. Method Detail Section: Further subdivides directions under the four major categories, e.g., linear and nonlinear SR within regression-based methods, and GP, Transformer, and RL within expression tree-based methods.
4. Application Evaluation Section: Discusses practical application cases of symbolic regression in fundamental and applied sciences and evaluates its effectiveness.
5. Benchmark and Tools Section: Introduces existing benchmark datasets and software tools, such as the SRBench platform, providing references for method comparison.

### Organization of the review

The core content of this paper is the systematic organization of symbolic regression methods. The authors categorize symbolic regression methods into four major classes: regression-based methods, expression tree-based methods, physics-inspired methods, and mathematics-inspired methods. The core of this classification lies in the differences in the underlying mathematical tools and expression generation mechanisms.

1. Regression-based methods: These methods emphasize using regression techniques to learn symbolic expressions. They are further divided into linear and nonlinear subclasses. Linear symbolic regression assumes the target expression is a linear combination of nonlinear functions from a predefined library, learning coefficients by solving linear equation systems. The advantage of this method is its determinism and clear constraints, but the disadvantage is its fixed model structure, which cannot handle complex operations like function multiplication. Nonlinear symbolic regression uses neural networks to learn expressions, minimizing the loss function by optimizing network parameters. Its advantage is high flexibility, but interpretability is relatively poor.

2. Expression tree-based methods: These methods represent mathematical expressions as tree structures, where internal nodes are operators and leaf nodes are operands (variables or constants). They mainly include three technical routes: genetic programming, Transformer neural networks, and reinforcement learning. Genetic programming uses evolutionary algorithms (e.g., mutation, crossover) to search in the tree space. Its advantage is the ability to discover complex expressions, but it has high computational cost and is sensitive to hyperparameters. Transformer methods encode input data and symbolic expressions as sequences, using attention mechanisms for sequence-to-sequence mapping, suitable for handling long-range dependencies. Reinforcement learning methods learn strategies for generating expressions through agent-environment interaction, often combined with other machine learning tools.

3. Physics-inspired methods: These methods draw on physical principles to guide the symbolic regression process, such as tools like AI Feynman, aiming to rediscover physical laws from data. They often incorporate domain knowledge to constrain the search space, increasing the probability of discovering physically meaningful expressions.

4. Mathematics-inspired methods: These methods utilize mathematical theories (e.g., symbolic metamodels) to generate expressions, for example, using special functions like Meijer G-functions to fit data. They focus on the rigor and generalization ability of mathematical forms.

### Further details

1. This paper provides a detailed problem definition for symbolic regression, including data, function classes, loss functions, and optimization objectives, establishing a clear theoretical foundation for readers.

2. The authors experimentally tested the performance of linear symbolic regression under different functions and libraries, specifically demonstrating the advantages and limitations of the method, enhancing the empirical nature of the paper.

3. The paper mentions the SRBench benchmark platform, which provides a practical tool for evaluating and comparing symbolic regression methods, reflecting the field's emphasis on standardized testing.

### Related work

This paper is related to existing symbolic regression surveys but distinguishes itself through a more comprehensive classification and dynamic update mechanism. It cites a large number of classic and recent studies, such as Koza's genetic programming, Schmidt and Lipson's Eureqa, and deep learning-based SR methods.

### Limitations and open questions

The limitation of this paper is that, as a survey, it primarily summarizes existing methods rather than proposing new techniques, thus having limited methodological innovation. Future work could include: developing more efficient symbolic regression algorithms to handle high-dimensional data, improving benchmark evaluation standards to promote fair comparison, and exploring the potential of symbolic regression in more interdisciplinary applications.

### Research directions

Compare surveys by which notions of interpretability they measure, which they assume and whether their accuracy comparisons include training and search costs.
