---
id: dimensional-grammars
title: Dimensionally-consistent equation discovery through probabilistic attribute grammars
authors:
- Jure Brence
- Sašo Džeroski
- Ljupčo Todorovski
publication_year: 2023
venue: Information Sciences
status: journal
paper_type: method
primary_category: priors
tags:
- dimensional-analysis
- attribute-grammars
llm_roles: []
arxiv: null
preprint_year: null
revised: null
doi: 10.1016/j.ins.2023.03.073
paper_url: https://doi.org/10.1016/j.ins.2023.03.073
code_url: https://github.com/brencej/ProGED
dataset_url: null
---

# Dimensionally-consistent equation discovery through probabilistic attribute grammars

## Overview

Probabilistic attribute grammars attach dimensional information to derivations. They can exclude invalid combinations before numerical optimization.

## Evidence and interpretation

Table 1 compares parse-tree counts at bounded height, not the number of distinct mathematical functions. Dimensionally valid rules require correct units and consistent typing of constants. Logarithms need dimensionless arguments that are also positive over the real domain. Unit consistency is necessary in this setting, not sufficient for correctness.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

1. Existing methods have limitations in combining dimensional consistency with domain knowledge. Many symbolic regression methods (e.g., genetic programming or deep learning) do not utilize background knowledge, leading to large search spaces and low efficiency. Some methods utilizing dimensional analysis (e.g., those based on the Buckingham Π theorem) can constrain the search, but the expression structure is limited (e.g., only polynomials or dimensionless combinations), making it difficult to flexibly incorporate other domain-specific knowledge (e.g., process modeling or complex functions). Furthermore, a few methods using context-free grammars can directly encode dimensional constraints, but the grammar becomes large and obscure, increasing the burden on expert design and making it difficult to extend.

2. The expression and integration of dimensional consistency constraints are not elegant enough. Traditionally, dimensional rules (e.g., unit arithmetic) are often handled through hard-coding or separate modules, lacking a unified formal framework. This leads to fragmented approaches; for example, some works use soft constraints (e.g., evolutionary pressure) but may generate invalid expressions, while others use hard constraints but complicate the grammar. Attribute grammars, as an extension, allow dimensional information to be handled separately as attributes, but their combination with probabilistic grammars for both strict and flexible knowledge expression had not been fully explored in equation discovery before this work.

3. Existing tools are insufficient in supporting multi-dimensional knowledge integration. Although tools like ProGED use probabilistic context-free grammars to express background knowledge, they lack built-in support for dimensional consistency. Other methods (e.g., SINDy extensions or AI Feynman) can handle dimensions but focus on specific techniques (e.g., sparse regression or recursive simplification) and do not provide a general grammar framework to simultaneously accommodate dimensions and other knowledge types. This limits the application of equation discovery in scientific and engineering fields requiring complex background constraints.

### Illustrative example

For motion from rest with constant acceleration and zero initial displacement, $x=at^2/2$. A grammar can allow addition syntactically but require the two children of a sum to share the same dimension vector. The product $at^2$ has dimension length; $a+t^2$ fails the check. Compiling the attributes into nonterminals lets a probabilistic grammar sampler such as ProGED work with the admissible derivations.

### Workflow

1. **Define Attribute Grammar:** Construct a probabilistic attribute grammar where each symbol (non-terminal and terminal) is associated with a unit attribute (vector representation), and dimensional consistency constraints (e.g., equal units for addition/subtraction terms, unit addition/subtraction for multiplication/division) are encoded via attribute rules in the production rules.
2. **Transform Grammar:** Use an algorithm to transform the attribute grammar into an equivalent probabilistic context-free grammar. This algorithm enumerates all possible unit assignment combinations, checks if they satisfy the attribute rule constraints, generates new non-terminals (e.g., symbol-unit pairs) and production rules, and re-normalizes the probabilities.
3. **Generate Candidate Expressions:** Using the transformed probabilistic context-free grammar, generate candidate algebraic expressions via random sampling. These expressions automatically satisfy dimensional consistency.
4. **Parameter Estimation and Evaluation:** For each candidate expression, fit its numerical constants (free parameters) by minimizing the relative mean squared error (ReMSE). Then, filter models based on an error threshold and compare them with the true equation (or domain knowledge) to determine the final result.

### Method details

The core of the proposed method is using probabilistic attribute grammars to ensure dimensional consistency in equation discovery and transforming them into probabilistic context-free grammars via an algorithm to leverage existing tools. The method workflow includes grammar definition, transformation, expression generation, and evaluation.

1. **Design and Encoding of Attribute Grammar:** The authors introduce probabilistic attribute grammars as a formal tool for generating dimensionally consistent expressions. In the attribute grammar, each grammar symbol (non-terminals like P, M, V; terminals like variables a, t) is associated with a unit attribute, represented as a vector (e.g., in the basis {m, s}, the distance unit vector is (1,0), and the time unit vector is (0,1)). Production rules (e.g., P → P + c*M) define the expression structure, while attribute rules (e.g., {P1.u = P2.u = M.u}) encode dimensional constraints, ensuring that additive terms have the same units and that units are added/subtracted for multiplication/division. This separation allows the grammar to remain concise while rigidly enforcing dimensional consistency, and it can easily incorporate other domain knowledge (e.g., by adding specific production rules). For example, the paper provides an example of a polynomial attribute grammar for generating equations of uniformly accelerated motion, where the attribute rules directly reflect unit arithmetic.

2. **Grammar Transformation Algorithm:** Since attribute grammars lack a ready-made random sampling procedure, the authors propose Algorithm 1 (Transform_grammar) to transform the attribute grammar into an equivalent probabilistic context-free grammar. The algorithm takes the attribute grammar and a finite set of units U as input and outputs a PCFG. Key steps include: initializing a new set of non-terminals N' and a set of rules R'; for each production rule r, iterating over all possible unit assignment sequences s (combinations of symbol-unit pairs); using a check function to verify if s satisfies the attribute rules κ (e.g., checking unit vector equalities); if satisfied, creating new non-terminals (e.g., M_(1,0)) and new production rules, and adding them to the sets; finally, re-normalizing probabilities to ensure the sum of probabilities for all rules with the same left-hand side non-terminal equals 1. This algorithm essentially compiles the attribute constraints into the grammar structure, generating an expanded PCFG where non-terminals encode unit information, so derivations respect the encoded unit rules when the annotations and productions are correct.

3. **Unit Set Extension and Optimization:** The paper also discusses the choice of the unit set, pointing out that a minimal unit set might be insufficient to generate all valid expressions. To address this, the authors propose Algorithm 2 (Extend_units), which generates auxiliary units (e.g., m/s) by solving Diophantine equations and extending coefficients to enrich the unit set U, ensuring the grammar can cover a wider expression space. For example, in the uniformly accelerated motion example, the auxiliary unit m/s is needed to construct intermediate expressions. This step enhances the completeness of the method, preventing the omission of potential solutions due to unit set limitations.

Overall, the method unifies the expression of dimensions and other knowledge through attribute grammars, and then leverages the generate-and-test framework of ProGED via transformation, achieving efficient and reliable dimensionally consistent equation discovery.

### Further details

1. The paper provides detailed algorithm descriptions and examples, including the pseudocode for Algorithm 1 and specific transformation steps, which aids in understanding and reproducing the method.
2. The experimental section uses the Feynman benchmark suite for empirical analysis, validating the significant performance improvement from dimensional consistency, but does not provide a code URL, which may affect reproducibility.
3. The method assumes unit information is known, which is common in physical sciences but may be limited in non-physical domains. The authors mention scale types as alternative constraints in related work.

### Related work

The paper reviews various equation discovery methods in related work, including genetic programming and deep learning that do not use background knowledge, as well as methods utilizing dimensional analysis (e.g., COPER, ABACUS, SINDy extensions, AI Feynman). It specifically mentions works using context-free grammars or reinforcement learning to handle dimensional constraints but points out their shortcomings in incorporating other knowledge. This paper is directly related to the ProGED tool, extending its grammar framework.

### Limitations and open questions

Limitations include: the method relies on known unit information, limiting its application in domains where units are unknown; the transformation algorithm may lead to grammar bloat depending on the size of the unit set, affecting efficiency; experiments are primarily based on synthetic benchmarks, and generalization to real-world data requires further validation. Future work could explore automatic unit inference, optimizing grammar transformation for larger unit sets, and extending the method to differential equations or more complex knowledge types.

### Research directions

Use grammar attributes to rule out inconsistent units, then probabilities to express preferences among valid rules. Measure the extra grammar size and the reduction in wasted evaluations.
