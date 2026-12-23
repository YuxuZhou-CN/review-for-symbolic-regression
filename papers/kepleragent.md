---
id: kepleragent
title: 'Think like a Scientist: Physics-guided LLM Agent for Equation Discovery'
authors:
- Jianke Yang
- Ohm Venkatachalam
- Mohammad Kianezhad
- Sharvaree Vadgama
- Rose Yu
publication_year: null
venue: arXiv
status: preprint
paper_type: method
primary_category: priors
tags:
- physics-informed
- tool-use
llm_roles:
- agent
- prior
arxiv: '2602.12259'
preprint_year: 2026
revised: '2026-02-24'
doi: null
paper_url: https://arxiv.org/abs/2602.12259
code_url: null
dataset_url: null
---

# Think like a Scientist: Physics-guided LLM Agent for Equation Discovery

## Overview

KeplerAgent uses physics-based tools to extract structure before configuring symbolic regression engines such as PySR and PySINDy.

## Evidence and interpretation

The manuscript's stopping instruction refers to test MAPE below 0.1%. If a split is inspected during search, reserve a separate untouched test split for independent evaluation. MAPE also needs a convention near zero targets.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

1. **Limitations of Direct Mapping in Existing LLM-based Equation Discovery Methods**:
Most current LLM-based symbolic regression methods (e.g., LLM-SR, ICSR) treat equation discovery as a relatively direct mapping from data (and possibly natural language descriptions) to expressions or programs. They typically perform a brute-force search by iteratively scoring candidate expressions proposed by the LLM. This approach lacks explicit modeling of the multi-step reasoning process typical of human scientists: scientists do not jump directly from raw data to a final equation. Instead, they first probe the system to reveal structural properties (e.g., symmetries, conserved quantities, dimensional constraints), then use these properties to reformulate the problem, selecting variables, coordinates, and candidate function families that respect the identified constraints, thereby substantially narrowing the space of plausible hypotheses before searching for the specific equation. Existing methods fail to follow these intermediate steps, making the discovery process brittle, opaque, and failing to fully leverage the rich domain knowledge of pre-trained LLMs and the physics-based numerical and algorithmic tools that can reveal structure from data.

2. **Heavy Configuration Burden and Domain Knowledge Dependence of Algorithmic Symbolic Regression**:
Traditional algorithmic symbolic regression methods (e.g., genetic programming-based PySR or sparse regression-based PySINDy) impose a heavy configuration burden on users. To obtain correct and interpretable equations, practitioners must make many intertwined design choices: the function library (polynomial degree, inclusion of rational or transcendental functions), sparsity regularization and thresholds, allowed mathematical operators, and stopping criteria. If the configuration is too restrictive (e.g., a low-degree polynomial library), the true equation may not be in the hypothesis space and cannot be recovered; if it is too flexible (e.g., a very rich function set with many operators), the hypothesis space becomes enormous, making equation search intractable. In practice, experts mitigate these issues by injecting prior knowledge (e.g., dimensional analysis, symmetries, conserved quantities, or qualitative behaviors like saturation or periodicity), but this requires deep domain expertise and many manual iterations (from configuration, running, checking, to refining), limiting the usability and scalability of algorithmic SR-based equation discovery. Existing software (e.g., PySINDy and PySR) typically assumes such configuration decisions are provided a priori, rather than inferred from data.

3. **Limitations of Evaluation Benchmarks and Insufficient Coverage of Complex Systems**:
Existing LLM-based evaluations (e.g., LLM-SRBench) remain narrow in experimental scope. Many benchmarks focus on scalar algebraic relations or one-dimensional ordinary differential equations, with few comprehensive tests on richer dynamical systems (e.g., those governed by coupled ODEs and PDEs). These systems often possess additional physical structures (e.g., spatial and phase space symmetries, conservation laws), which provide powerful leverage for reducing the search space and thus create a natural scenario for testing whether an LLM can behave more like a human scientist (i.e., first infer and then exploit such structures to constrain hypotheses, rather than guessing equations directly from data). The lack of evaluation on these more complex, structurally richer systems limits a comprehensive understanding of the effectiveness of current methods in real-world scientific discovery scenarios.

### Illustrative example

Suppose a surrogate suggests the infinitesimal generator $A=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$. It generates rotations $R_\theta=\exp(\theta A)$. For the vector field $f$, test $f(R_\theta x)=R_\theta f(x)$ on held-out trajectories before restricting PySINDy coefficients to an equivariant subspace. Evidence about the surrogate is not a symmetry proof for the physical system.

### Workflow

![kepleragent — Kepler-agent](../images/Kepler-agent.png)

*Source: [paper](https://arxiv.org/abs/2602.12259), Figure 2 (as numbered in the archived illustration).*

1. **Initial Analysis and State Assessment**: After receiving the task description and dataset, the agent first checks the workspace and experience log to understand existing information, and calls the Python code interpreter tool for preliminary data analysis (e.g., computing statistical summaries, visualizing data trajectories) to gain basic insights into the system's behavior.
2. **Physical Structure Inference**: Based on the preliminary analysis, the agent decides to call specialized physics tools, such as the 'symmetry discovery' tool, to infer deeper structural properties (e.g., conserved quantities, symmetries) from the data. The outputs of these tools (e.g., matrices representing symmetry groups) are recorded as structured intermediate results.
3. **Symbolic Regression Configuration and Execution**: The agent integrates all information obtained from previous steps (including data characteristics and inferred physical constraints) and translates them into specific configuration decisions for the symbolic regression backend (PySINDy or PySR). For example, specifying a function library and equivariant constraints for PySINDy, or proposing a template expression (e.g., `sin(f(x))`) for PySR to constrain its search space.
4. **Iterative Refinement and Termination**: The agent executes the configured symbolic regression tool call and receives the returned candidate equations and their error metrics. These results are updated in the experience log and workspace. The agent evaluates whether the results meet the stopping criteria (e.g., test set MAPE < 0.1%). If not, it decides on the next action based on new information (e.g., discovered equation structure, residual patterns), potentially returning to step 2 or step 3 for further structure inference or configuration adjustment, until the maximum number of tool calls is reached or a satisfactory equation is discovered.

### Method details

The core of this paper is KeplerAgent, a physics-aware equation discovery agent framework. Instead of using the LLM as a single equation guesser, it positions the LLM as a coordinating agent that simulates the multi-step reasoning workflow of a human scientist by iteratively calling a set of tools to analyze data, infer physical structures, and configure symbolic regression backends.

1. **Agent Architecture and Decision Process**:
The framework adopts a ReAct-style agent design. At each interaction step, the agent receives a system prompt, available tool specifications, a user query (describing the SR objective and dataset), a workspace file list, and an experience log summarizing previous tool calls and their results. The agent first checks the workspace and experience log to understand existing knowledge and avoid redundant analysis. Then, it reasons about the next useful action: for example, calling the Python code interpreter for basic statistics or data visualization; calling physics-based tools to infer properties that can serve as SR constraints; once sufficient dataset knowledge is gathered, configuring and running the symbolic regression backend. The agent invokes a tool by outputting a structured JSON object specifying the chosen tool and its necessary parameters. Each tool executes independently, writing its output (e.g., numerical summaries, discovered equations, error metrics, diagnostic plots) to the experience log and workspace. In the next step, the agent observes the updated state, incorporates new information into its reasoning, and decides whether to propose another tool call or terminate and report the best-discovered equation when the existing results meet the stopping criteria.

2. **Key Tool Set and Their Roles**:
The tool set is divided into two categories: tools for discovering intermediate structures and tools for performing symbolic regression.
- **Python Code Interpreter**: Allows the agent to write its own code for preliminary analysis of the dataset (e.g., computing summary statistics, data visualization), providing basic information for the SR strategy.
- **Vision Sub-agent**: When the main agent generates data plots, this sub-agent can be called to analyze the image and output findings in natural language, which the main agent can then translate into structural constraints for SR.
- **Symmetry Discovery Tool**: This is a purely algorithmic tool based on methods by Yang et al. (2023; 2024) and Ko et al. (2024). It trains a tiny neural network as a surrogate model to predict derivatives, then fixes this predictor and optimizes an infinitesimal generator that characterizes the symmetry group of the trained predictor. The result is presented as a q×q matrix A (where q is the number of variables in the differential equation system), indicating that the surrogate predictor is equivariant with respect to the infinitesimal action of the linear vector field v_A = (Ax)·∇. For example, A = [[0, -1], [1, 0]] represents two-dimensional rotational symmetry. This result can be directly input as a symmetry constraint into subsequent SR programs.
- **PySINDy Tool**: Implements a sparse regression algorithm. It assumes the target variable can be written as a linear combination of some predefined functions. In addition to regular configuration, it integrates an equivariant SINDy option, which, given a symmetry group generator, solves for the equivariant subspace of the SINDy parameter space and optimizes within it. This is particularly effective when combined with the symmetry discovery tool, as it can translate detected symmetries into concrete constraints for the PySINDy call.
- **PySR Tool**: A genetic programming-based symbolic regression package. It represents each symbolic expression as a tree and uses genetic programming to mutate a population of expressions. To accelerate convergence, the framework provides an interface allowing the agent to propose a **template expression** (e.g., `f(x1, x2) + g(x3)` or `sin(f(x))`) and pass it to PySR as a parameter, thereby restricting PySR's search to equations with the specified template structure. The agent reasons about the plausible functional form for a specific dataset based on its prior knowledge and the results of previous tool calls (e.g., visualization and statistical analysis), and translates this into a template for PySR.

3. **Implementation Details and Optimization Strategies**:
- **Experience Log**: Records the parameters of each tool call and a textual summary of its results (e.g., loss, discovered equation/structure). It includes not only discovered equations and associated data loss but also inputs/outputs of other tools, enabling the agent to explicitly reason step-by-step about intermediate results.
- **Workspace**: A shared directory containing files generated during the agent's interaction with the dataset and tools (e.g., transformed datasets, visualizations). The workspace file list and their descriptions are inserted into the agent's input at each step, allowing the agent to pass relevant files to specific tool calls.
- **Stopping Criteria and Loop Prevention**: The primary success criterion is that the equation produced by any SR tool call achieves a Mean Absolute Percentage Error (MAPE) on the test set below 0.1%. However, for noisy real-world datasets, even the prediction error of the true equation may exceed this threshold. Therefore, to avoid infinite loops, a maximum number of tool calls is set in the implementation. The agent is prompted to prioritize reasoning about template expressions when calling PySR, as this is crucial for reducing PySR's hypothesis space and accelerating its convergence.

### Further details

1. **Construction of Evaluation Benchmarks**: Besides using the standard LLM-SRBench (LSR-Transform subset), the paper specifically creates a 'DiffEq' benchmark containing 10 systems governed by ordinary and partial differential equations. The value of this benchmark lies in its involvement of coupled differential equation dynamical systems, which often possess rich physical structures (e.g., symmetries), thus better testing the agent's ability to infer and utilize intermediate physical structures, addressing the limitation of existing benchmarks that mostly focus on scalar equations or 1D ODEs.

2. **Robustness to Noisy Data**: Experimental results show that KeplerAgent exhibits greater robustness under noisy data compared to direct LLM baselines and independently configured standard SR tools. This is attributed to its workflow: structural information extracted by physics tools (e.g., symmetry discovery) is often somewhat robust to noise, and these structural constraints can help the SR backend find the correct equation form more stably in noise, rather than overfitting the noise.

3. **Clear Distinction from Related Work**: The paper clearly points out the difference from the recent similar work SR-Scientist. SR-Scientist also adopts an agent framework, but its main tool is a data analyzer that lets the LLM write code to analyze the dataset. The paper argues that this approach may, in practice, remain at the level of superficial analysis (e.g., computing basic statistics) rather than precisely searching for high-level structural information that can effectively reduce SR search complexity. In contrast, KeplerAgent integrates specialized, physics-based algorithmic tools to directly output structural constraints, which is considered more effective.

### Related work

The paper's 'Related Work' section provides a detailed review of Symbolic Regression (SR) and LLM-based SR. Traditional SR includes genetic programming-based methods (e.g., PySR), sparse regression methods (e.g., SINDy/PySINDy), and neural variants. The paper notes that these methods heavily rely on manual configuration and domain knowledge injection. LLM-based SR works include LLM-SR (using LLMs to generate program skeletons), ICSR (In-Context Symbolic Regression), and LaSR (LLM-assisted evolutionary SR). The paper points out that most of these existing LLM methods treat equation discovery as a direct mapping, lacking multi-step reasoning. It specifically mentions SR-Scientist as a similar agent framework but argues that its main tool (a general data analyzer) may be less effective at extracting useful structural constraints compared to KeplerAgent's specialized physics tools.

### Limitations and open questions

The limitations and future work directions mentioned in the paper include: 1) **Computational Cost**: The iterative tool calls of the agent (especially multiple runs of PySR) can be computationally expensive. Future work could explore more efficient search strategies or early termination mechanisms. 2) **Tool Set Expansion**: The current tool set mainly focuses on symmetry discovery and configuring PySINDy/PySR. Future work could integrate more types of physics reasoning tools, such as dimensional analysis tools, conserved quantity detection tools, or tools for handling more advanced structures of PDEs. 3) **Further Testing on Complexity and Noise**: Although the paper tests on multiple benchmarks, the effectiveness of the framework for higher-dimensional, noisier systems, or those with more obscure physical structures, still needs further validation. 4) **Reliability of Agent Reasoning**: Relying on the LLM agent to make correct tool calls and configuration decisions presents a continuous challenge in terms of reliability and stability, potentially requiring more sophisticated prompt engineering, verification mechanisms, or training. 5) **Improvement of Stopping Criteria**: The current stopping criteria based on a fixed MAPE threshold and maximum number of calls may not be optimal. Future work could investigate more adaptive, learning-based, or probabilistic stopping strategies.

### Research directions

Compare an agent that selects physical tests before calling an SR solver with an agent that proposes equations directly. Keep the solver, validation budget and data access fixed.
