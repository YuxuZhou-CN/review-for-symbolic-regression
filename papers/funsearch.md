---
id: funsearch
title: Mathematical discoveries from program search with large language models
authors:
- Bernardino Romera-Paredes
- Mohammadamin Barekatain
- Alexander Novikov
- Matej Balog
- M. Pawan Kumar
- Emilien Dupont
- Francisco J. R. Ruiz
- Jordan S. Ellenberg
- Pengming Wang
- Omar Fawzi
- Pushmeet Kohli
- Alhussein Fawzi
publication_year: 2024
venue: Nature
status: journal
paper_type: method
primary_category: related
tags:
- program-synthesis
- evolutionary-search
llm_roles:
- generator
arxiv: null
preprint_year: null
revised: null
doi: 10.1038/s41586-023-06924-6
paper_url: https://doi.org/10.1038/s41586-023-06924-6
code_url: https://github.com/google-deepmind/funsearch
dataset_url: null
---

# Mathematical discoveries from program search with large language models

## Overview

FunSearch combines program generation with executable evaluation and a population database. The authors study cap sets and online bin packing.

## Evidence and interpretation

A verified construction can improve a lower bound without proving optimality. The connection to equation discovery is the search loop, not the original tasks. The journal issue is dated 2024; online publication was in December 2023.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

1. Fundamental Limitations of Traditional LLMs in Scientific Discovery: Although large language models show strong capabilities in code generation and reasoning tasks, they suffer from "hallucination" or fabrication issues, easily producing statements that seem plausible but are actually incorrect. This makes it very difficult to use existing LLMs directly for scientific discovery (especially open problems requiring verifiable new knowledge). LLMs often struggle to surpass results already present in their training data, lacking true innovative capacity.

2. Shortcomings of Existing Computer Search Methods: Most computer search techniques (e.g., SAT solvers, brute-force enumeration, or traditional evolutionary algorithms) directly output "what the solution is" (e.g., a specific list of cap set vectors). This approach has several drawbacks: First, for complex problems, the search space is enormous, easily leading to combinatorial explosion. Second, the output solution itself is often difficult to interpret, hindering understanding and verification by domain experts. Furthermore, simple solution enumeration lacks scalability and is difficult to deploy directly in practical applications (e.g., a decision process described by a neural network requires specialized hardware and is difficult to verify).

3. Limitations of Existing Work Combining LLMs and Evolutionary Algorithms: Recent research has begun exploring the combination of LLMs with evolutionary algorithms for solving synthesis problems, neural architecture search, or puzzles. However, these works have not yet demonstrated the ability to make verifiable new discoveries on established, long-standing open scientific problems. They typically remain at the level of improving existing benchmarks or solving well-defined synthetic tasks, failing to break through to generating genuinely novel scientific knowledge. FunSearch needed to transcend these "nominal" LLM capabilities, elevating the LLM-guided evolutionary process to a new level: discovering new scientific results and new algorithms for open problems.

### Illustrative example

In the cap set problem, the system searches for a priority function used by a constructive algorithm. The Nature paper describes a program yielding 512 vectors in eight dimensions. Inspecting the construction suggests symmetries that can guide subsequent search. The paper separately reports a lower bound of 2.2202 on cap set capacity (Figure 5a). Neither result proves that the construction is maximal in every dimension.

### Workflow

![funsearch — FunSearch](../images/FunSearch.png)

*Source: [paper](https://doi.org/10.1038/s41586-023-06924-6), Figure 1 (as numbered in the archived illustration).*

1. Problem Specification and Initialization: The user provides a problem specification, including an evaluation function (for scoring candidate solutions) and an initial "solving" program (often provided as a skeleton containing known problem structure, e.g., a greedy algorithm skeleton, leaving only the critical logic function like a priority function for evolution).
2. Program Generation and Prompt Construction: Programs are sampled from a program database (prioritizing high-scoring and concise programs). Using a "best example prompting" strategy, multiple sampled programs (e.g., two) and their version information are combined into a prompt, which is fed to a pre-trained LLM (e.g., Codey) to generate new program variants.
3. Program Evaluation and Filtering: Newly generated programs are executed and evaluated on a set of input instances (e.g., calculating cap set size for different dimensions n). The evaluator verifies program correctness (executes within resource limits and produces valid output), discards erroneous programs, and computes a composite score for correct programs.
4. Program Storage and Diversity Maintenance: Correctly scored programs are stored in a program database. The database uses an island-based evolution model, maintaining multiple independent subpopulations (islands) to encourage exploration and avoid local optima. Periodically, the worst-performing islands are eliminated and repopulated with clones of excellent individuals from surviving islands, enabling information flow.
5. Asynchronous Distributed Iteration: The entire process runs asynchronously in a distributed system, containing three types of worker nodes: the program database, samplers (calling the LLM), and evaluators. This allows parallel sampling and evaluation, scaling to a large number of CPU evaluators, thus efficiently handling computationally intensive problems while controlling experimental costs.

### Method details

The core of the FunSearch method is an evolutionary program that pairs a pre-trained LLM with a systematic evaluator, focusing on searching the function space. Its implementation relies on several key components and design choices, detailed as follows:

1. Problem Specification and Program Skeleton Design: Input includes an evaluation function (measuring candidate solution quality) and an initial "solving" program. For efficiency, the initial program is often provided as a skeleton, containing boilerplate code and known problem structure (e.g., a greedy algorithm framework), leaving only the most critical program logic parts (e.g., priority function, heuristic function) for FunSearch to evolve. This focuses the LLM's creativity on the hardest-to-conceive parts, avoiding errors that might be introduced by having the LLM regenerate known structures. While the skeleton may limit the space of discoverable programs, it overall improves result quality. Users can optionally provide additional information, such as docstrings, relevant primitive functions, or import packages.

2. LLM-based Program Generation and Evolution Mechanism: The pre-trained LLM (Codey, based on PaLM2, is used in the paper) is the creative core, responsible for improving functions based on prompts. A "best example prompting" strategy is used: k programs (typically k=2) are sampled from the program database, sorted by score and assigned version numbers, combined into a prompt, and the LLM is asked to generate a new version (e.g., priority_vk). This multi-program prompting allows the LLM to identify patterns across programs and generalize. The program database uses an island-based evolution model to maintain diversity: multiple subpopulations (islands) evolve independently; sampling first selects an island, then prioritizes high-scoring, short programs within the island; periodically, the worst half of the islands are eliminated and repopulated with clones of excellent individuals from surviving islands, promoting exploration and avoiding premature convergence.

3. Distributed System Architecture and Evaluation Process: FunSearch is implemented as a distributed system with three types of asynchronously communicating worker nodes: the program database (stores and serves programs), samplers (use the LLM to generate new functions), and evaluators (evaluate programs). After a new program is generated, evaluators execute it on a set of input instances and score it (e.g., running cap set construction for different n values, or running heuristics for different bin packing instances). Programs must execute correctly (within time/memory limits, producing valid output) to be stored. This distributed design has multiple advantages: it allows LLM sampling and program evaluation to proceed concurrently; it can scale by running a large number of CPU evaluators in parallel to handle computationally intensive problems (e.g., combinatorial optimization); and because evaluators can run on cheap CPU hardware while samplers require only a few machines with accelerators, overall experimental cost and energy consumption are controlled. A typical configuration uses 15 samplers and 150 CPU evaluators.

### Further details

1. Scalability and Cost Control: The distributed architecture of FunSearch is cleverly designed. By separating samplers (requiring GPU/TPU for fast LLM inference) and evaluators (runnable on a large number of cheap CPUs), it achieves large-scale parallel evaluation, enabling it to handle computationally intensive problems (e.g., combinatorial search) while keeping overall experimental costs relatively low. The paper mentions a typical configuration using 15 samplers and 150 CPU evaluators.

2. Robustness to LLM Choice: The paper notes that as long as the LLM is trained on a sufficiently large code corpus, the results are not very sensitive to the specific LLM chosen. Besides the primary use of Codey, the authors also compared with StarCoder (an advanced open-source code LLM) in the supplementary materials. This suggests that the FunSearch method has a certain generality and does not depend on a specific proprietary model.

3. Iterative Nature of the Discovery Process and Human-Machine Collaboration: FunSearch is not merely a fully automatic system. In the cap set problem, by examining the programs discovered by FunSearch, researchers identified symmetry as a new feature. They then actively adjusted the search specification to directly search for symmetric admissible sets, achieving a greater breakthrough. This highlights an important paradigm: FunSearch can propose candidate solutions, human experts analyze and gain insights, and then provide feedback to refine the search, forming an effective collaborative discovery loop.

### Related work

FunSearch separates proposal from verification. A combinatorial checker can certify a particular construction. In [LLM-SR](llm-sr.md), an executable evaluator typically scores fit on a finite sample instead.

### Limitations and open questions

Despite its success, FunSearch has some limitations: 1) Problem Applicability: It is currently mainly suitable for problems with efficient evaluation functions ("easy to evaluate but hard to solve"). For problems where evaluation itself is extremely costly or difficult to formalize, its applicability may be limited. 2) Dependence on Program Skeletons: Using program skeletons to constrain the search space improves efficiency and correctness but may also limit the types of discoverable programs. If the skeleton is poorly designed, some innovative solutions might be missed. Future work needs to explore more flexible or learnable skeleton generation methods. 3) Computational Resource Requirements: Although the distributed design controls costs, running large-scale experiments (e.g., sampling on the order of 10^6 programs) still requires considerable computational resources. Future work could explore more efficient sampling strategies or model fine-tuning to reduce the required number of samples. 4) Incomplete Immunity to LLM Hallucination: Although the evaluator filters out erroneous programs, LLM hallucination can still lead to a large number of invalid proposals, wasting computational resources. Future work could investigate better prompting techniques or integration with formal verification tools to filter unreasonable proposals early. 5) Generalization Verification: The successful cases demonstrated are concentrated on specific problems like combinatorics and online bin packing. Future work needs to test FunSearch's generalization ability on a wider range of scientific and engineering problems, such as physical law discovery, biological sequence design, or more complex algorithm synthesis.

### Research directions

A program can reveal a pattern that a list of solutions conceals. Compare constructions by how readily a reader can turn their priority rules into independently checkable arguments.
