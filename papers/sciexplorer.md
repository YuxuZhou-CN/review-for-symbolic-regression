---
id: sciexplorer
title: Agentic Exploration of Physics Models
authors:
- Maximilian Nägele
- Florian Marquardt
publication_year: 2026
venue: Physical Review X
status: journal
paper_type: method
primary_category: priors
tags:
- tool-use
- experimental-design
llm_roles:
- agent
arxiv: '2509.24978'
preprint_year: 2025
revised: '2026-07-08'
doi: 10.1103/xnqc-q6nt
paper_url: https://doi.org/10.1103/xnqc-q6nt
code_url: https://github.com/MaxNaeg/SciExplorer
dataset_url: null
---

# Agentic Exploration of Physics Models

## Overview

SciExplorer uses language-model tool calls to plan analyses of physics models, including inferring dynamics and Hamiltonians from observations.

## Evidence and interpretation

Multiple Hamiltonians may agree on a limited set of observables. To judge identifiability, record what the agent can query as well as its final equation.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

1. Limitations of existing work lie in overspecialization and lack of general exploration capability: Previous research has mostly built expert agents for specific tasks, such as density functional theory calculations, cosmological simulations, or superconducting quantum processor calibration. These agents rely on structured blueprints and domain-specific tools. While adaptable, they cannot handle unknown systems requiring open-ended, heuristic exploration. They often require extensive task-specific instructions or fine-tuning, limiting their generalization to new domains or unforeseen tasks. Although non-agent LLMs can solve well-defined problems in physics (e.g., calculating Hamiltonians or answering exam questions), they lack the ability for autonomous experiment selection and iterative analysis, thus failing to automate the complete scientific discovery cycle.

2. The core challenge is achieving autonomous scientific exploration without domain-specific blueprints: The key challenge in automating scientific discovery is to simulate the heuristic, iterative cycle of a human scientist—including observation, analysis, and hypothesis generation—without customizing methods for each task. This requires an agent to autonomously decide on experiments, analyze results, and form testable theories based solely on minimal prior information (e.g., system topology) using general-purpose tools (e.g., code execution), while overcoming the LLM's tendency for hallucination and working reliably in self-correctable scenarios.

3. Deficiencies of existing methods in generalization and validation: Traditional machine learning methods can handle individual aspects of scientific discovery (e.g., suggesting experiments or recovering symbolic equations), but they are task-specific and lack the zero-shot capability and multi-task flexibility of LLMs. Furthermore, these methods typically cannot integrate open-ended reasoning and creative hypothesis generation. SciExplorer aims to fill this gap by combining the heuristic knowledge of LLMs with the reliability of tools, but its performance is still limited by the LLM's reasoning ability and the generality of the toolset, potentially leading to failures in atypical systems or complex models.

### Illustrative example

When exploring an unknown complex field system (e.g., the discrete nonlinear Schrödinger equation), SciExplorer can adapt its subsequent queries to earlier observations. For example, the agent first runs multiple numerical experiments with different initial conditions, qualitatively observes the dynamical behavior (e.g., mass conservation, linear dispersion) using plotting tools, and then performs quantitative analyses such as Fourier analysis and calculation of growth/decay rates using coding tools. Based on these observations, the agent hypothesizes that the system might follow a nonlinear Schrödinger-type model, further fits coefficients using linear regression, and even infers the existence of a spatially periodic on-site potential. Subsequently, it autonomously writes a split-step integrator to simulate the hypothesized model and compares the simulation results with experimental data to verify model accuracy. The entire process requires no human pre-definition of exploration steps or provision of domain-specific blueprints, relying entirely on the LLM's reasoning and tool-calling capabilities to dynamically adjust strategies, ultimately outputting an executable Python function as a testable final answer. This demonstrates how the agent mimics the heuristic exploration cycle of a human scientist to discover complex physical laws with minimal prior information.

### Workflow

![sciexplorer — SciExplorer](../images/SciExplorer.png)

*Source: [paper](https://arxiv.org/abs/2509.24978), Figure 2 (as numbered in the archived illustration).*

1. Task Initialization and Tool Configuration: The user provides a general task description (e.g., "find the model that reproduces the experimental results") and minimal system information (e.g., dimensionality, topology). The agent gains access to general-purpose tools (coding, plotting, experiment execution), and an external memory is used for persistent storage of results.
2. Autonomous Exploration Loop Execution: The agent operates fully autonomously for a maximum of N steps (100 steps in the paper). Each step involves language reasoning to decide the next action, potentially calling tools to execute numerical experiments, analyze data, or visualize results. Tool results are returned to the agent and stored in memory for reference in subsequent steps.
3. Adaptive Analysis and Hypothesis Generation: Based on previous experimental results, the agent dynamically selects subsequent experiments and analysis methods. For example, it may qualitatively identify features (e.g., linearity, symmetry) through visualization, then generate and execute Python code for quantitative analysis (e.g., sparse linear regression, energy conservation tests), gradually forming and refining a hypothetical model.
4. Model Validation and Result Saving: When the agent believes it has gathered sufficient information, it implements a simulator for the hypothesized model (e.g., a differential equation solver) using coding tools, compares simulation with experimental data to validate the model, and finally calls the `save_result` tool to save an executable Python function as a testable answer, along with a textual summary of the exploration process.

### Method details

The core of the method in this paper is the SciExplorer agent, which leverages the tool-calling capability of large language models (LLMs) to explore unknown physical systems through autonomous selection and analysis of numerical experiments. The method flow is based on a general, minimally instructive framework, emphasizing open-ended exploration over task-specific optimization.

1. Agent Architecture and Tool Integration: SciExplorer is built upon an LLM backbone (e.g., GPT-5), equipped with a general-purpose toolset, including tools for running numerical experiments, a coding tool for executing arbitrary Python code, and a code-based plotting tool. These tools use external memory to persistently store experimental results, allowing results to be inspected later. The agent receives a task description and minimal system information (e.g., dimensionality, number of particles) from the user, but no domain-specific blueprint (e.g., the type of equation of motion is not provided). At each step, the agent performs language reasoning to decide which tools to call. Tool results are returned in the form of text or array descriptions, driving subsequent exploration. This design maximizes flexibility, allowing the agent to dynamically create analysis tools at runtime.

2. Exploration Strategy and Adaptive Analysis: The agent's exploration strategy is entirely autonomous, relying on the LLM's reasoning and physics knowledge. A typical flow includes: first, qualitatively observing system dynamics (e.g., identifying oscillations, decay, or symmetries) using plotting tools to extract features such as linearity, conserved quantities, or attractors. Then, performing quantitative analysis using coding tools, e.g., generating candidate differential equation terms and fitting coefficients to observed accelerations using sparse linear regression, or directly fitting numerical solutions to experimental data. The agent also implements various advanced strategies, such as locating attractor centers in 2D systems by maximizing radial acceleration, testing angular momentum and energy conservation, and using Fourier transforms to infer hidden particle numbers. These strategies are adaptively adjusted, selecting subsequent experiments based on previous results, forming an iterative hypothesis generation-validation cycle.

3. Task Scenarios and Evaluation Methods: The method is applied to two types of tasks: first, the program discovery scenario, where the agent is asked to implement a Python function that reproduces experimental results, involving model discovery and simulator coding; second, the model identification scenario, where the agent determines the system model within a predefined model class, improving interpretability but requiring limited prior knowledge. Evaluation quantifies the consistency between prediction and true dynamics using the coefficient of determination R², and tests are conducted on mechanical systems, wave/field systems, and quantum systems. Ablation studies show that plotting and coding tools are crucial for performance.

### Further details

1. Appendix E of the manuscript ablates tools and model choices on a damped driven oscillator and a particle in off-center gravity. The observed advantage of GPT-5 over Gemini 2.5 Pro in those tests is task-specific. Compare backbones with matched tools and query limits before attributing differences to reasoning alone.
2. Failure modes and self-critique: The agent may fail in complex or atypical systems, e.g., prematurely committing to an incorrect model or ignoring qualitative clues in plots. Interestingly, it can use self-critique to select the best dialogue among multiple attempts, prioritizing qualitative over quantitative consistency.
3. Runtime and scalability: A single exploration session takes from a few minutes to 1.5 hours, with the main bottleneck being LLM response time rather than simulation. This may limit scalability in practical applications, but the authors estimate it is already less than the time required for a human expert, providing a practical starting point for automation.

### Related work

This paper is closely related to prior work: it cites applications of LLMs in scientific tasks (e.g., chemical reaction optimization, biological gene editing) and expert agents in physics (e.g., density functional theory calculations, superconducting calibration), but notes that these works rely on structured blueprints. Simultaneously, it builds upon research in symbolic regression (e.g., sparse linear regression) and LLM coding capabilities, extending the scope of automated scientific discovery.

### Limitations and open questions

Limitations of this paper include: decreased performance in atypical or complex systems (e.g., arbitrary 2D potentials), potential bias due to reliance on the LLM's knowledge base; failure modes such as premature model commitment and ignoring qualitative clues require further improvement; long runtime may limit real-time applications. Future work could explore more efficient exploration strategies, integrate more tools (e.g., symbolic computation libraries), extend to higher-dimensional systems or experimental data, and investigate the agent's generalization ability in interdisciplinary scientific discovery.

### Research directions

Does a failed execution lead to a better physical hypothesis or just executable code? Log discrepancies between checks on observed and newly queried trajectories.
