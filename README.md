# Symbolic Regression and Equation Discovery

*Methods, Representations, Search, and LLM-Assisted Discovery*

## Project Overview

This reading collection examines how algorithms turn observations into mathematical expressions. Each paper has a single English note with bibliographic metadata, a discussion of the method or study, and research questions. The notes are interpretations, not independent replications.

## Scope

We cover symbolic regression, structured equation discovery, and computational tools that inform these tasks. Numerical fit, agreement with a reference expression, mathematical equivalence and extrapolation are different outcomes. A low prediction error alone does not identify a law.

## Table of Contents

- [Taxonomy](#taxonomy)
- [Paper Statistics](#paper-statistics)
- [Paper Index by Research Topic](#paper-index-by-research-topic)
- [LLM for Symbolic Regression](#llm-for-symbolic-regression)
- [Benchmarks and Datasets](#benchmarks-and-datasets)
- [Repository Structure](#repository-structure)
- [How to Add a Paper](#how-to-add-a-paper)
- [Contribution Guidelines](#contribution-guidelines)

## Taxonomy

Choose one primary topic by the question the paper answers. Tags describe techniques, problem settings and other contributions independently of that choice.

| Topic key | Organizing question |
| --- | --- |
| `representation` | How are expressions encoded, compared or simplified? |
| `search` | How are candidate structures generated and explored? |
| `priors` | How do constraints, tools or experimental choices inform discovery? |
| `selection` | How are parameters fitted and alternative models ranked? |
| `evaluation` | What do benchmarks, theoretical analyses and surveys establish? |
| `structured` | Which special mathematical structure must be recovered, such as a PDE or network dynamics? |
| `related` | Which ideas transfer from other tasks, such as general program synthesis? |

The cross-cutting tables reuse the same notes. Years refer to publication or workshop presentation when available, otherwise to the initial preprint or submission. A dash means no link is recorded, not that a resource does not exist. Code links may point to research software used by a paper, not necessarily a complete reproduction package.

<!-- catalog:start -->

## Paper Statistics

**57 unique papers** · 38 with code links · 10 with data links.

| Primary topic | Papers |
| --- | ---: |
| [Expression Representation and Equivalence](#expression-representation-and-equivalence) | 5 |
| [Expression Generation and Search](#expression-generation-and-search) | 21 |
| [Prior Knowledge, Constraints and Interaction](#prior-knowledge-constraints-and-interaction) | 10 |
| [Parameter Estimation and Model Selection](#parameter-estimation-and-model-selection) | 2 |
| [Benchmarks, Theory and Surveys](#benchmarks-theory-and-surveys) | 8 |
| [Structured Equation Discovery](#structured-equation-discovery) | 6 |
| [Related Work](#related-work) | 5 |

## Paper Index by Research Topic

### Expression Representation and Equivalence

| Year | Venue | Paper | Method / Tags | Note | Code | Data |
| ---: | --- | --- | --- | --- | --- | --- |
| 2026 | PPSN | [Multi-modal Learning Meets Genetic Programming: Analyzing Alignment in Latent Space Optimization](https://doi.org/10.1007/978-3-032-36229-2_10) | latent-space, contrastive-learning, alignment | [Note](papers/snip-alignment.md) | - | - |
| 2026 | Neural Networks | [ViSymRe: Vision multimodal symbolic regression](https://doi.org/10.1016/j.neunet.2026.109017) | visual-representation, multimodal-learning | [Note](papers/visymre.md) | - | - |
| 2025 | NeurIPS | [Graph-based Symbolic Regression with Invariance and Constraint Encoding](https://proceedings.neurips.cc/paper_files/paper/2025/hash/0a4e065fb5ee13441c90bb4b4d6072d0-Abstract-Conference.html) | expression-graphs, rewriting, tree-search | [Note](papers/gsr.md) | - | - |
| 2025 | Information Fusion | [MMSR: Symbolic regression is a multi-modal information fusion task](https://doi.org/10.1016/j.inffus.2024.102681) | multimodal-learning, contrastive-learning | [Note](papers/mmsr.md) | [Code](https://github.com/1716757342/MMSR) | - |
| 2024 | ICLR | [SNIP: Bridging Mathematical Symbolic and Numeric Realms with Unified Pre-training](https://proceedings.iclr.cc/paper_files/paper/2024/hash/b935d7193defab655b5f5d5b6f07ad41-Abstract-Conference.html) | contrastive-learning, latent-space | [Note](papers/snip.md) | [Code](https://github.com/deep-symbolic-mathematics/Multimodal-Symbolic-Regression) | - |

### Expression Generation and Search

| Year | Venue | Paper | Method / Tags | Note | Code | Data |
| ---: | --- | --- | --- | --- | --- | --- |
| 2026 | AAAI | [CoEvo: Continual Evolution of Symbolic Solutions Using Large Language Models](https://doi.org/10.1609/aaai.v40i3.37160) | evolutionary-search, knowledge-reuse | [Note](papers/coevo.md) | [Code](https://github.com/pgg3/CoEvo) | [Data](https://github.com/pgg3/CoEvo/tree/master/data) |
| 2026 | Communications in Theoretical Physics | [Iterated agent for symbolic regression](https://ctp.itp.ac.cn/EN/10.1088/1572-9494/aea105) | evolutionary-search, program-search | [Note](papers/ideasearchfitter.md) | [Code](https://github.com/IdeaSearch/IdeaSearch-framework) | - |
| 2026 | KDD | [LLM-Based Scientific Equation Discovery via Physics-Informed Token-Regularized Policy Optimization](https://doi.org/10.1145/3770855.3818869) | reinforcement-learning, physics-informed | [Note](papers/pit-po.md) | [Code](https://github.com/CAS-CLab/PiT-PO) | - |
| 2026 | IEEE Transactions on Evolutionary Computation | [LLM-Meta-SR: In-Context Learning for Evolving Selection Operators in Symbolic Regression](https://doi.org/10.1109/TEVC.2026.3696253) | genetic-programming, algorithm-design | [Note](papers/llm-meta-sr.md) | - | - |
| 2026 | ICLR | [Robust Equation Structure Learning with Adaptive Refinement](https://proceedings.iclr.cc/paper_files/paper/2026/hash/72416ded78a439907ff72165ac9c56e0-Abstract-Conference.html) | structural-refinement, boosting | [Note](papers/restart.md) | [Code](https://github.com/Liyunlun/restart) | - |
| 2025 | Nature Computational Science | [Discovering physical laws with parallel symbolic enumeration](https://doi.org/10.1038/s43588-025-00904-8) | enumeration, parallel-computing | [Note](papers/pse.md) | [Code](https://github.com/intell-sci-comput/PSE) | - |
| 2025 | arXiv | [DrSR: LLM based Scientific Equation Discovery with Dual Reasoning from Data and Experience](https://arxiv.org/abs/2506.04282) | reflection, program-search | [Note](papers/drsr.md) | - | - |
| 2025 | arXiv | [Finetuning Large Language Model as an Effective Symbolic Regressor](https://arxiv.org/abs/2508.09897) | fine-tuning, formula-generation | [Note](papers/symbolic-r1.md) | - | - |
| 2025 | NeurIPS | [Improving Monte Carlo Tree Search for Symbolic Regression](https://proceedings.neurips.cc/paper_files/paper/2025/hash/3a28dd36daed2e3d66a3a143ab8b53cc-Abstract-Conference.html) | monte-carlo-tree-search, extreme-bandits | [Note](papers/imcts.md) | [Code](https://github.com/PKU-CMEGroup/MCTS-4-SR) | - |
| 2025 | ICLR | [LLM-SR: Scientific Equation Discovery via Programming with Large Language Models](https://proceedings.iclr.cc/paper_files/paper/2025/hash/28df8e730c054c5331855fd4d5403ba9-Abstract-Conference.html) | program-search, constant-fitting | [Note](papers/llm-sr.md) | [Code](https://github.com/deep-symbolic-mathematics/LLM-SR) | [Data](https://github.com/deep-symbolic-mathematics/LLM-SR/tree/main/data) |
| 2025 | arXiv | [Mimicking the Physicist's Eye: A VLM-centric Approach for Physics Formula Discovery](https://arxiv.org/abs/2508.17380) | vision-language, formula-generation | [Note](papers/viper-r1.md) | [Code](https://github.com/Jiaaqiliu/VIPER-R1) | - |
| 2025 | ICLR | [RAG-SR: Retrieval-Augmented Generation for Neural Symbolic Regression](https://proceedings.iclr.cc/paper_files/paper/2025/hash/19a8e70828c01059631f913442ae31e6-Abstract-Conference.html) | retrieval, genetic-programming, neural-generation | [Note](papers/rag-sr.md) | [Code](https://github.com/hengzhe-zhang/RAG-SR) | - |
| 2024 | ICML | [A Neural-Guided Dynamic Symbolic Network for Exploring Mathematical Expressions from Data](https://proceedings.mlr.press/v235/li24ap.html) | reinforcement-learning, symbolic-networks | [Note](papers/dysymnet.md) | [Code](https://github.com/AILWQ/DySymNet) | [Data](https://github.com/AILWQ/DySymNet/tree/main/data) |
| 2024 | arXiv | [In Context Learning and Reasoning for Symbolic Regression with Large Language Models](https://arxiv.org/abs/2410.17448) | in-context-learning, prompting | [Note](papers/in-context-sr.md) | [Code](https://github.com/ATOMSLab/LLMsforSR) | [Data](https://github.com/ATOMSLab/LLMsforSR/tree/master/datasets) |
| 2024 | ICLR | [Reinforcement Symbolic Regression Machine](https://proceedings.iclr.cc/paper_files/paper/2024/hash/ef3a55fa15aa5fe39b7a2617b3a5d06e-Abstract-Conference.html) | reinforcement-learning, tree-search | [Note](papers/rsrm.md) | [Code](https://github.com/intell-sci-comput/RSRM) | - |
| 2024 | NeurIPS | [Symbolic Regression with a Learned Concept Library](https://proceedings.neurips.cc/paper_files/paper/2024/hash/4ec3ddc465c6d650c9c419fb91f1c00a-Abstract-Conference.html) | genetic-programming, concept-library | [Note](papers/lasr.md) | [Code](https://github.com/trishullab/LibraryAugmentedSymbolicRegression.jl) | - |
| 2023 | ICLR | [Deep Generative Symbolic Regression](https://iclr.cc/virtual/2023/poster/11782) | generative-models, neural-generation | [Note](papers/dgsr.md) | [Code](https://github.com/samholt/DeepGenerativeSymbolicRegression) | - |
| 2023 | arXiv | [Interpretable Machine Learning for Science with PySR and SymbolicRegression.jl](https://arxiv.org/abs/2305.01582) | genetic-programming, software | [Note](papers/pysr.md) | [Code](https://github.com/astroautomata/PySR) | - |
| 2023 | NeurIPS | [Transformer-based Planning for Symbolic Regression](https://proceedings.neurips.cc/paper_files/paper/2023/hash/8ffb4e3118280a66b192b6f06e0e2596-Abstract-Conference.html) | transformer, tree-search | [Note](papers/tpsr.md) | [Code](https://github.com/deep-symbolic-mathematics/TPSR) | - |
| 2021 | ICLR | [Deep symbolic regression: Recovering mathematical expressions from data via risk-seeking policy gradients](https://iclr.cc/virtual/2021/poster/2578) | reinforcement-learning, risk-seeking | [Note](papers/deep-symbolic-regression.md) | [Code](https://github.com/dso-org/deep-symbolic-optimization) | - |
| 2021 | Complex & Intelligent Systems | [Genetic programming with separability detection for symbolic regression](https://doi.org/10.1007/s40747-020-00240-6) | genetic-programming, separability | [Note](papers/sd-gp.md) | - | - |

### Prior Knowledge, Constraints and Interaction

| Year | Venue | Paper | Method / Tags | Note | Code | Data |
| ---: | --- | --- | --- | --- | --- | --- |
| 2026 | Physical Review X | [Agentic Exploration of Physics Models](https://doi.org/10.1103/xnqc-q6nt) | tool-use, experimental-design | [Note](papers/sciexplorer.md) | [Code](https://github.com/MaxNaeg/SciExplorer) | - |
| 2026 | Scientific Reports | [Knowledge integration for physics-informed symbolic regression using pre-trained large language models](https://doi.org/10.1038/s41598-026-35327-6) | domain-knowledge, physics-informed | [Note](papers/llm-pisr.md) | [Code](https://github.com/bilgesi/SR-LLM-Integration) | - |
| 2026 | arXiv | [Prior-Guided Symbolic Regression: Towards Scientific Consistency in Equation Discovery](https://arxiv.org/abs/2602.13021) | executable-priors, constraints | [Note](papers/pg-sr.md) | - | - |
| 2026 | arXiv | [Think like a Scientist: Physics-guided LLM Agent for Equation Discovery](https://arxiv.org/abs/2602.12259) | physics-informed, tool-use | [Note](papers/kepleragent.md) | - | - |
| 2025 | IFAC-PapersOnLine | [Experimental Design for Missing Physics](https://doi.org/10.1016/j.ifacol.2025.07.192) | experimental-design, universal-differential-equations | [Note](papers/missing-physics.md) | - | - |
| 2023 | Scientific Reports | [A computational framework for physics-informed symbolic regression with straightforward integration of domain knowledge](https://doi.org/10.1038/s41598-023-28328-2) | domain-knowledge, feature-selection | [Note](papers/scimed.md) | [Code](https://github.com/LironSimon/SciMED) | - |
| 2023 | Information Sciences | [Dimensionally-consistent equation discovery through probabilistic attribute grammars](https://doi.org/10.1016/j.ins.2023.03.073) | dimensional-analysis, attribute-grammars | [Note](papers/dimensional-grammars.md) | [Code](https://github.com/brencej/ProGED) | - |
| 2021 | Knowledge-Based Systems | [Probabilistic grammars for equation discovery](https://doi.org/10.1016/j.knosys.2021.107077) | probabilistic-grammars, prior-knowledge | [Note](papers/probabilistic-grammars.md) | [Code](https://github.com/brencej/ProGED) | - |
| 2020 | Science Advances | [AI Feynman: A physics-inspired method for symbolic regression](https://doi.org/10.1126/sciadv.aay2631) | symmetry, dimensional-analysis, recursion | [Note](papers/ai-feynman.md) | [Code](https://github.com/SJ001/AI-Feynman) | - |
| 2020 | GECCO | [Symbolic regression driven by training data and prior knowledge](https://doi.org/10.1145/3377930.3390152) | prior-knowledge, multi-objective-optimization | [Note](papers/prior-guided-gp.md) | - | - |

### Parameter Estimation and Model Selection

| Year | Venue | Paper | Method / Tags | Note | Code | Data |
| ---: | --- | --- | --- | --- | --- | --- |
| 2026 | arXiv | [MOT-SR: Multi-Objective Tool-Augmented Scientific Equation Discovery with Large Language Models](https://arxiv.org/abs/2607.29561) | tamosr, multi-objective-optimization, tool-use, pareto-front | [Note](papers/tamosr.md) | [Code](https://github.com/wswbx/KDD2027-MOT-SR) | [Data](https://github.com/wswbx/KDD2027-MOT-SR/tree/main/data) |
| 2025 | ICLR | [Symbolic regression via MDLformer-guided search: from minimizing prediction error to minimizing description length](https://proceedings.iclr.cc/paper_files/paper/2025/hash/a402493de088886740b5939f666a6e56-Abstract-Conference.html) | description-length, model-selection | [Note](papers/sr4mdl.md) | [Code](https://github.com/tsinghua-fib-lab/SR4MDL) | - |

### Benchmarks, Theory and Surveys

| Year | Venue | Paper | Method / Tags | Note | Code | Data |
| ---: | --- | --- | --- | --- | --- | --- |
| 2026 | Philosophical Transactions of the Royal Society A | [Introduction to the Special issue on symbolic regression in the physical sciences](https://doi.org/10.1098/rsta.2024.0600) | survey, physics | [Note](papers/physical-sciences.md) | - | - |
| 2026 | AAAI | [MDBench: Benchmarking Data-Driven Methods for Model Discovery](https://doi.org/10.1609/aaai.v40i24.39056) | benchmark, dynamical-systems | [Note](papers/mdbench.md) | [Code](https://github.com/gryaklab/mdbench) | [Data](https://doi.org/10.5281/zenodo.17611099) |
| 2026 | ICLR | [NewtonBench: Benchmarking Generalizable Scientific Law Discovery in LLM Agents](https://proceedings.iclr.cc/paper_files/paper/2026/hash/a0e1c2c40fc245b5fe7251ea33fbb045-Abstract-Conference.html) | benchmark, experimental-design | [Note](papers/newtonbench.md) | [Code](https://github.com/HKUST-KnowComp/NewtonBench) | - |
| 2025 | ICML | [LLM-SRBench: A New Benchmark for Scientific Equation Discovery with Large Language Models](https://proceedings.mlr.press/v267/shojaee25a.html) | benchmark, symbolic-recovery | [Note](papers/llm-srbench.md) | [Code](https://github.com/deep-symbolic-mathematics/llm-srbench) | [Data](https://huggingface.co/datasets/nnheui/llm-srbench) |
| 2025 | ACM Computing Surveys | [Recent Advances in Symbolic Regression](https://doi.org/10.1145/3735634) | survey, symbolic-regression | [Note](papers/recent-advances.md) | - | - |
| 2025 | NeurIPS Math-AI Workshop / EurIPS AITD Workshop | [Towards Scaling Laws for Symbolic Regression](https://arxiv.org/abs/2510.26064) | scaling-laws, transformer | [Note](papers/scaling-laws.md) | - | - |
| 2024 | Artificial Intelligence Review | [Interpretable scientific discovery with symbolic regression: a review](https://doi.org/10.1007/s10462-023-10622-0) | survey, interpretability | [Note](papers/interpretable-discovery.md) | - | - |
| 2022 | Genetic Programming and Evolvable Machines | [Interpretability in symbolic regression: a benchmark of explanatory methods using the Feynman data set](https://doi.org/10.1007/s10710-022-09435-x) | benchmark, interpretability | [Note](papers/iirs-benchmark.md) | [Code](https://github.com/gAldeia/iirsBenchmark) | [Data](https://github.com/gAldeia/iirsBenchmark/tree/main/datasets) |

### Structured Equation Discovery

| Year | Venue | Paper | Method / Tags | Note | Code | Data |
| ---: | --- | --- | --- | --- | --- | --- |
| 2025 | Nature Computational Science | [Discovering network dynamics with neural symbolic regression](https://doi.org/10.1038/s43588-025-00893-8) | network-dynamics, tree-search | [Note](papers/nd2.md) | [Code](https://github.com/tsinghua-fib-lab/ND2) | [Data](https://github.com/tsinghua-fib-lab/ND2/tree/main/data) |
| 2025 | NeurIPS | [Discovering Symbolic Partial Differential Equation by Abductive Learning](https://proceedings.neurips.cc/paper_files/paper/2025/hash/52ec5b595a8cf66afee8cfae352b3c5c-Abstract-Conference.html) | partial-differential-equations, abductive-learning | [Note](papers/abl-pde.md) | [Code](https://github.com/AbductiveLearning/ABL-PDE) | [Data](https://github.com/AbductiveLearning/ABL-PDE/tree/main/data) |
| 2025 | arXiv | [StruSR: Structure-Aware Symbolic Regression with Physics-Informed Taylor Guidance](https://arxiv.org/abs/2510.06635) | partial-differential-equations, taylor-expansion | [Note](papers/strusr.md) | - | - |
| 2024 | ICML Workshop on Foundations of Reinforcement Learning and Control | [Combining Neural Networks and Symbolic Regression for Analytical Lyapunov Function Discovery](https://arxiv.org/abs/2406.15675) | lyapunov-functions, verification | [Note](papers/consal.md) | [Code](https://github.com/HaohanZou/CoNSAL) | - |
| 2024 | Physics of Fluids | [Large language models for automatic equation discovery of nonlinear dynamics](https://doi.org/10.1063/5.0224297) | nonlinear-dynamics, differential-equations | [Note](papers/edl.md) | [Code](https://github.com/menggedu/EDL) | - |
| 2018 | Proceedings of the Royal Society A | [Sparse identification of nonlinear dynamics for model predictive control in the low-data limit](https://doi.org/10.1098/rspa.2018.0335) | sparse-identification, model-predictive-control | [Note](papers/sindy-mpc.md) | [Code](https://github.com/eurika-kaiser/SINDY-MPC) | - |

### Related Work

| Year | Venue | Paper | Method / Tags | Note | Code | Data |
| ---: | --- | --- | --- | --- | --- | --- |
| 2026 | ICLR | [MATHMO: Automated Mathematical Modeling Through Adaptive Search](https://proceedings.iclr.cc/paper_files/paper/2026/hash/ebada9442de260501b3305a489a3cc2b-Abstract-Conference.html) | mathematical-modeling, adaptive-search | [Note](papers/mathmo.md) | - | - |
| 2025 | NeurIPS | [AutoSciDACT: Automated Scientific Discovery through Contrastive Embedding and Hypothesis Testing](https://proceedings.neurips.cc/paper_files/paper/2025/hash/7ffd1ef4fc66ae446e77af9be997f158-Abstract-Conference.html) | anomaly-detection, hypothesis-testing | [Note](papers/autoscidact.md) | - | - |
| 2024 | ICML | [Automated Statistical Model Discovery with Language Models](https://proceedings.mlr.press/v235/li24v.html) | statistical-modeling, model-criticism | [Note](papers/boxlm.md) | - | - |
| 2024 | ICLR | [Large Language Models as Optimizers](https://proceedings.iclr.cc/paper_files/paper/2024/hash/3339f19c5fcee3ad74502947a32be9e6-Abstract-Conference.html) | optimization, prompting | [Note](papers/opro.md) | [Code](https://github.com/google-deepmind/opro) | - |
| 2024 | Nature | [Mathematical discoveries from program search with large language models](https://doi.org/10.1038/s41586-023-06924-6) | program-synthesis, evolutionary-search | [Note](papers/funsearch.md) | [Code](https://github.com/google-deepmind/funsearch) | - |

## LLM for Symbolic Regression

Roles refer to the discovery or evaluation protocol, including explicitly labeled vision-language generation. General-purpose LLM frameworks are listed under Related Work.

| Year | Venue | Paper | LLM role | Note | Code | Data |
| ---: | --- | --- | --- | --- | --- | --- |
| 2026 | Physical Review X | [Agentic Exploration of Physics Models](https://doi.org/10.1103/xnqc-q6nt) | agent | [Note](papers/sciexplorer.md) | [Code](https://github.com/MaxNaeg/SciExplorer) | - |
| 2026 | AAAI | [CoEvo: Continual Evolution of Symbolic Solutions Using Large Language Models](https://doi.org/10.1609/aaai.v40i3.37160) | generator, prior | [Note](papers/coevo.md) | [Code](https://github.com/pgg3/CoEvo) | [Data](https://github.com/pgg3/CoEvo/tree/master/data) |
| 2026 | Communications in Theoretical Physics | [Iterated agent for symbolic regression](https://ctp.itp.ac.cn/EN/10.1088/1572-9494/aea105) | generator | [Note](papers/ideasearchfitter.md) | [Code](https://github.com/IdeaSearch/IdeaSearch-framework) | - |
| 2026 | Scientific Reports | [Knowledge integration for physics-informed symbolic regression using pre-trained large language models](https://doi.org/10.1038/s41598-026-35327-6) | prior | [Note](papers/llm-pisr.md) | [Code](https://github.com/bilgesi/SR-LLM-Integration) | - |
| 2026 | KDD | [LLM-Based Scientific Equation Discovery via Physics-Informed Token-Regularized Policy Optimization](https://doi.org/10.1145/3770855.3818869) | generator | [Note](papers/pit-po.md) | [Code](https://github.com/CAS-CLab/PiT-PO) | - |
| 2026 | IEEE Transactions on Evolutionary Computation | [LLM-Meta-SR: In-Context Learning for Evolving Selection Operators in Symbolic Regression](https://doi.org/10.1109/TEVC.2026.3696253) | operator-design | [Note](papers/llm-meta-sr.md) | - | - |
| 2026 | arXiv | [MOT-SR: Multi-Objective Tool-Augmented Scientific Equation Discovery with Large Language Models](https://arxiv.org/abs/2607.29561) | agent, generator | [Note](papers/tamosr.md) | [Code](https://github.com/wswbx/KDD2027-MOT-SR) | [Data](https://github.com/wswbx/KDD2027-MOT-SR/tree/main/data) |
| 2026 | ICLR | [NewtonBench: Benchmarking Generalizable Scientific Law Discovery in LLM Agents](https://proceedings.iclr.cc/paper_files/paper/2026/hash/a0e1c2c40fc245b5fe7251ea33fbb045-Abstract-Conference.html) | agent, evaluated-system, judge | [Note](papers/newtonbench.md) | [Code](https://github.com/HKUST-KnowComp/NewtonBench) | - |
| 2026 | arXiv | [Prior-Guided Symbolic Regression: Towards Scientific Consistency in Equation Discovery](https://arxiv.org/abs/2602.13021) | prior, generator | [Note](papers/pg-sr.md) | - | - |
| 2026 | ICLR | [Robust Equation Structure Learning with Adaptive Refinement](https://proceedings.iclr.cc/paper_files/paper/2026/hash/72416ded78a439907ff72165ac9c56e0-Abstract-Conference.html) | generator, prior | [Note](papers/restart.md) | [Code](https://github.com/Liyunlun/restart) | - |
| 2026 | arXiv | [Think like a Scientist: Physics-guided LLM Agent for Equation Discovery](https://arxiv.org/abs/2602.12259) | agent, prior | [Note](papers/kepleragent.md) | - | - |
| 2025 | arXiv | [DrSR: LLM based Scientific Equation Discovery with Dual Reasoning from Data and Experience](https://arxiv.org/abs/2506.04282) | generator, critic | [Note](papers/drsr.md) | - | - |
| 2025 | arXiv | [Finetuning Large Language Model as an Effective Symbolic Regressor](https://arxiv.org/abs/2508.09897) | generator | [Note](papers/symbolic-r1.md) | - | - |
| 2025 | ICLR | [LLM-SR: Scientific Equation Discovery via Programming with Large Language Models](https://proceedings.iclr.cc/paper_files/paper/2025/hash/28df8e730c054c5331855fd4d5403ba9-Abstract-Conference.html) | generator, prior | [Note](papers/llm-sr.md) | [Code](https://github.com/deep-symbolic-mathematics/LLM-SR) | [Data](https://github.com/deep-symbolic-mathematics/LLM-SR/tree/main/data) |
| 2025 | ICML | [LLM-SRBench: A New Benchmark for Scientific Equation Discovery with Large Language Models](https://proceedings.mlr.press/v267/shojaee25a.html) | evaluated-system, judge | [Note](papers/llm-srbench.md) | [Code](https://github.com/deep-symbolic-mathematics/llm-srbench) | [Data](https://huggingface.co/datasets/nnheui/llm-srbench) |
| 2025 | arXiv | [Mimicking the Physicist's Eye: A VLM-centric Approach for Physics Formula Discovery](https://arxiv.org/abs/2508.17380) | vision-language-generator | [Note](papers/viper-r1.md) | [Code](https://github.com/Jiaaqiliu/VIPER-R1) | - |
| 2024 | arXiv | [In Context Learning and Reasoning for Symbolic Regression with Large Language Models](https://arxiv.org/abs/2410.17448) | generator | [Note](papers/in-context-sr.md) | [Code](https://github.com/ATOMSLab/LLMsforSR) | [Data](https://github.com/ATOMSLab/LLMsforSR/tree/master/datasets) |
| 2024 | Physics of Fluids | [Large language models for automatic equation discovery of nonlinear dynamics](https://doi.org/10.1063/5.0224297) | generator | [Note](papers/edl.md) | [Code](https://github.com/menggedu/EDL) | - |
| 2024 | NeurIPS | [Symbolic Regression with a Learned Concept Library](https://proceedings.neurips.cc/paper_files/paper/2024/hash/4ec3ddc465c6d650c9c419fb91f1c00a-Abstract-Conference.html) | prior, generator | [Note](papers/lasr.md) | [Code](https://github.com/trishullab/LibraryAugmentedSymbolicRegression.jl) | - |

## Benchmarks and Datasets

Benchmark papers and other studies with linked data. A data directory may contain only the examples used by that study.

| Year | Venue | Paper | Method / Tags | Note | Code | Data |
| ---: | --- | --- | --- | --- | --- | --- |
| 2026 | AAAI | [CoEvo: Continual Evolution of Symbolic Solutions Using Large Language Models](https://doi.org/10.1609/aaai.v40i3.37160) | evolutionary-search, knowledge-reuse | [Note](papers/coevo.md) | [Code](https://github.com/pgg3/CoEvo) | [Data](https://github.com/pgg3/CoEvo/tree/master/data) |
| 2026 | AAAI | [MDBench: Benchmarking Data-Driven Methods for Model Discovery](https://doi.org/10.1609/aaai.v40i24.39056) | benchmark, dynamical-systems | [Note](papers/mdbench.md) | [Code](https://github.com/gryaklab/mdbench) | [Data](https://doi.org/10.5281/zenodo.17611099) |
| 2026 | arXiv | [MOT-SR: Multi-Objective Tool-Augmented Scientific Equation Discovery with Large Language Models](https://arxiv.org/abs/2607.29561) | tamosr, multi-objective-optimization, tool-use, pareto-front | [Note](papers/tamosr.md) | [Code](https://github.com/wswbx/KDD2027-MOT-SR) | [Data](https://github.com/wswbx/KDD2027-MOT-SR/tree/main/data) |
| 2026 | ICLR | [NewtonBench: Benchmarking Generalizable Scientific Law Discovery in LLM Agents](https://proceedings.iclr.cc/paper_files/paper/2026/hash/a0e1c2c40fc245b5fe7251ea33fbb045-Abstract-Conference.html) | benchmark, experimental-design | [Note](papers/newtonbench.md) | [Code](https://github.com/HKUST-KnowComp/NewtonBench) | - |
| 2025 | Nature Computational Science | [Discovering network dynamics with neural symbolic regression](https://doi.org/10.1038/s43588-025-00893-8) | network-dynamics, tree-search | [Note](papers/nd2.md) | [Code](https://github.com/tsinghua-fib-lab/ND2) | [Data](https://github.com/tsinghua-fib-lab/ND2/tree/main/data) |
| 2025 | NeurIPS | [Discovering Symbolic Partial Differential Equation by Abductive Learning](https://proceedings.neurips.cc/paper_files/paper/2025/hash/52ec5b595a8cf66afee8cfae352b3c5c-Abstract-Conference.html) | partial-differential-equations, abductive-learning | [Note](papers/abl-pde.md) | [Code](https://github.com/AbductiveLearning/ABL-PDE) | [Data](https://github.com/AbductiveLearning/ABL-PDE/tree/main/data) |
| 2025 | ICLR | [LLM-SR: Scientific Equation Discovery via Programming with Large Language Models](https://proceedings.iclr.cc/paper_files/paper/2025/hash/28df8e730c054c5331855fd4d5403ba9-Abstract-Conference.html) | program-search, constant-fitting | [Note](papers/llm-sr.md) | [Code](https://github.com/deep-symbolic-mathematics/LLM-SR) | [Data](https://github.com/deep-symbolic-mathematics/LLM-SR/tree/main/data) |
| 2025 | ICML | [LLM-SRBench: A New Benchmark for Scientific Equation Discovery with Large Language Models](https://proceedings.mlr.press/v267/shojaee25a.html) | benchmark, symbolic-recovery | [Note](papers/llm-srbench.md) | [Code](https://github.com/deep-symbolic-mathematics/llm-srbench) | [Data](https://huggingface.co/datasets/nnheui/llm-srbench) |
| 2024 | ICML | [A Neural-Guided Dynamic Symbolic Network for Exploring Mathematical Expressions from Data](https://proceedings.mlr.press/v235/li24ap.html) | reinforcement-learning, symbolic-networks | [Note](papers/dysymnet.md) | [Code](https://github.com/AILWQ/DySymNet) | [Data](https://github.com/AILWQ/DySymNet/tree/main/data) |
| 2024 | arXiv | [In Context Learning and Reasoning for Symbolic Regression with Large Language Models](https://arxiv.org/abs/2410.17448) | in-context-learning, prompting | [Note](papers/in-context-sr.md) | [Code](https://github.com/ATOMSLab/LLMsforSR) | [Data](https://github.com/ATOMSLab/LLMsforSR/tree/master/datasets) |
| 2022 | Genetic Programming and Evolvable Machines | [Interpretability in symbolic regression: a benchmark of explanatory methods using the Feynman data set](https://doi.org/10.1007/s10710-022-09435-x) | benchmark, interpretability | [Note](papers/iirs-benchmark.md) | [Code](https://github.com/gAldeia/iirsBenchmark) | [Data](https://github.com/gAldeia/iirsBenchmark/tree/main/datasets) |

<!-- catalog:end -->

## Repository Structure

- [papers](papers/) — one note per work, with YAML front matter.
- [images](images/) — local illustrations referenced from notes.
- [Example.md](Example.md) — schema, template and review guidance.
- [catalog.py](catalog.py) — metadata, duplicate detection and offline link validation.
- [main.py](main.py) and [generate_readme_en.py](generate_readme_en.py) — CLI and index rendering.
- [tests](tests/) — offline regression tests.

## How to Add a Paper

From the repository root, use Python 3.10+ in a virtual environment:

```sh
python -m pip install "PyYAML>=6,<7" "markdown-it-py>=2.2,<5"
python main.py --check
```

1. Search the catalog by DOI, arXiv ID, title variants and authors. Update the existing note when a preprint is published.
2. Copy the applicable parts of [Example.md](Example.md) into `papers/<id>.md`. Choose a permanent ID. Change metadata, not the path, when revising the classification.
3. Check the source, add the note and review the generated diff:

```sh
python main.py --all --dry-run
python main.py --all
python main.py --check
python -m unittest discover -s tests
git diff --check
```

Use `--stats` for counts, `--check-links` for offline link checks, or `--paper "papers/llm-sr.md"` to validate a specific path and rebuild the complete index. The generator only replaces the section between the catalog markers. The optional translation utility uses an external service unless called with `--dry-run`; it is not part of indexing.

## Contribution Guidelines

Prefer published records and author repositories. Distinguish a workshop from the main conference and initial posting from revision. Cite the version, section, table or figure behind a specific result. Label teaching examples and group interpretations; record unresolved questions rather than inferring missing facts. Check image provenance and reuse terms before including figures. Keep credentials, downloaded papers and generated translation drafts out of changes.
