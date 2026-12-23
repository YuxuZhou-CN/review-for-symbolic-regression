---
id: probabilistic-grammars
title: Probabilistic grammars for equation discovery
authors:
- Jure Brence
- Ljupčo Todorovski
- Sašo Džeroski
publication_year: 2021
venue: Knowledge-Based Systems
status: journal
paper_type: method
primary_category: priors
tags:
- probabilistic-grammars
- prior-knowledge
llm_roles: []
arxiv: '2012.00428'
preprint_year: 2020
revised: '2021-03-22'
doi: 10.1016/j.knosys.2021.107077
paper_url: https://doi.org/10.1016/j.knosys.2021.107077
code_url: https://github.com/brencej/ProGED
dataset_url: null
---

# Probabilistic grammars for equation discovery

## Overview

The authors use probabilistic grammars to express preferences among admissible equations. The grammar specifies possible derivations; rule probabilities bias their sampling.

## Evidence and interpretation

The paper illustrates rule probabilities with the linear grammar in Eq. 1 and its parse trees in Figure 1. If multiple derivations yield the same expression, the expression probability sums over them. A likely derivation is not necessarily a good fit, and a rule with zero probability can exclude a useful solution.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

1. Traditional equation discovery methods face a dual challenge: on one hand, the candidate equation space is vast and grows exponentially with complexity, leading to computational difficulties; on the other hand, they are prone to overfitting the training data, producing unnecessarily complex equations. Existing methods mainly fall into two categories: one uses general search algorithms (e.g., genetic algorithms) to handle unconstrained spaces, while the other uses knowledge (e.g., measurement units, grammars) to constrain the search space.

2. Methods following the equation discovery paradigm have significant limitations: they can only use hard constraints, i.e., explicitly including or excluding specific equations, lacking flexibility. For example, deterministic grammars (like Context-Free Grammars) restrict the search space via hard constraints, but all parse trees are considered equally likely, which is unreasonable in practice because simpler equations are generally preferred. This necessitates external mechanisms (e.g., regularization) to implement the principle of parsimony, but these mechanisms have infinite parameter ranges and lack an intuitive probabilistic interpretation.

3. Furthermore, deterministic grammars typically require specifying a maximum tree height when generating equations and assume a uniform distribution, which can lead to inefficient search because the number of complex equations far exceeds that of simple ones, biasing sampling towards complex solutions. The introduction of probabilistic grammars aims to address these shortcomings by providing finer control over the search space through soft constraints and naturally incorporating prior knowledge.

### Illustrative example

Consider a linear grammar with rules $E\to E+V$ and $E\to V$ chosen with probabilities $p$ and $1-p$, where $0\le p<1$. The probability of exactly $n\ge1$ terms is $(1-p)p^{n-1}$ after marginalizing over the choices of $V$. This favors shorter derivations; it does not imply that the shortest formula is correct. A grammar without probabilities leaves the sampling policy unspecified.

### Workflow

1. Define Probabilistic Context-Free Grammars (PCFGs): Design a formal grammar for arithmetic expressions and assign probabilities to each production rule, thereby defining a prior distribution over the equation space.
2. Grammar-based Equation Generation: Use Monte Carlo sampling algorithms (e.g., Algorithm 1) to randomly generate parse trees from the PCFG. Each tree corresponds to a candidate equation, and its generation probability is calculated.
3. Equation Evaluation and Optimization: Convert the generated equations into a canonical form (using SymPy), calculate the fitting error (e.g., Relative Root Mean Square Error, ReRMSE) on a given dataset, and optimize the constant parameters within the equations.
4. Iterative Search and Selection: Repeat the sampling and evaluation process, selecting the best equation based on fitting quality and prior probability, until a stopping condition is met (e.g., finding a sufficiently good equation or reaching a sampling limit).

### Method details

1. Definition and Construction of Probabilistic Context-Free Grammars (PCFGs): The paper first formally defines PCFGs as a framework for generating arithmetic expressions. Building upon deterministic context-free grammars, PCFGs assign probabilities to each production rule, ensuring that the probabilities of all rules with the same left-hand side nonterminal sum to 1. This allows defining a prior probability distribution over the equation space. The paper uses the linear grammar GL as an example (e.g., E→E+V [p] | V [1-p]), demonstrating how the parameter p controls the probability of recursive rules, thereby influencing the distribution of parse tree heights: a smaller p value gives higher probability to simple parse trees, implementing the principle of parsimony.

2. PCFGs as Generative Models and Sampling Mechanism: Unlike deterministic grammars that use systematic enumeration, PCFGs support Monte Carlo-based random generation. Algorithm 1 describes the recursive sampling process: starting from the start symbol, randomly select a production rule based on its probability, recursively expand nonterminals until a sentence containing only terminals (i.e., an equation) is generated. Each generated parse tree has its own probability (the product of rule probabilities), providing a soft constraint on the search space. The paper also derives a coverage formula (CovG) to calculate the sum of probabilities of all parse trees within a specific height, showing how probability decays exponentially with tree height, in contrast to the uniform distribution of deterministic grammars.

3. Specific Grammar and Evaluation for Equation Discovery: The paper designs a PCFG for arithmetic expressions (e.g., Eq. 12), containing nonterminals E, F, T, R, V and terminals (variables, operators, functions, etc.). Rule probabilities are set based on intuition and preliminary experiments (e.g., the probability of E→F is set to 0.6 to favor simple expressions). This grammar supports generating equations containing constants, basic operations, and mathematical functions (e.g., sin, exp). In the equation discovery task, the PCFG is used to generate candidate equations, which are then evaluated through symbolic simplification (conversion to canonical form using SymPy) and error calculation (e.g., ReRMSE). Through theoretical analysis (based on the Feynman dataset) and experimental comparisons, the paper demonstrates the advantages of PCFGs in reducing the expected number of samples and improving reconstruction efficiency.

### Further details

The paper provides public code (GitHub), facilitating reproducibility and extension of experiments.

The theoretical analysis part is based on the Feynman dataset, covering 100 equations, enhancing the generality of the conclusions.

The paper discusses the issue of grammar ambiguity (e.g., semantic ambiguity) and handles it through canonical forms, which is important for practical applications.

### Related work

The paper cites and compares symbolic regression methods based on genetic algorithms, sparse regression, and neural networks, as well as equation discovery methods using knowledge like measurement units and grammars, highlighting the innovation of PCFGs in terms of soft constraints.

### Limitations and open questions

The paper primarily focuses on theoretical analysis and simple sampling algorithms, without delving into complex optimization strategies or large-scale experiments. Future work could include: extending PCFGs to handle more complex domain knowledge, developing more efficient Bayesian inference algorithms, and validating the scalability and robustness of the method on a wider range of datasets.

### Research directions

Compare the prior over derivations with the induced prior over simplified expressions. How much apparent preference for short expressions arises from grammar ambiguity?
