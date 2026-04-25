<div align="center">

# LLM for Symbolic Regression

[![Awesome](https://img.shields.io/badge/Awesome-0066CC?style=for-the-badge&logo=awesome-lists&logoColor=white)](https://github.com/sindresorhus/awesome)
[![License](https://img.shields.io/badge/License-Apache%202.0-red?style=for-the-badge&logo=apache&logoColor=white)](http://www.apache.org/licenses/LICENSE-2.0)

</div>

## 目录

- [传统的符号回归](#传统的符号回归)
- [大模型增强先验](#大模型增强先验)
- [大模型改进搜索算法](#大模型改进搜索算法)
- [大模型调用外部工具](#大模型调用外部工具)
- [基于大模型的符号回归测试基准](#基于大模型的符号回归测试基准)
- [基于大模型的符号回归的应用](#基于大模型的符号回归的应用)

---

## 传统的符号回归

| 年份 | 会议/期刊 | 论文 | 链接 | 摘要 | 代码 |
| --- | --- | --- | --- | --- | --- |
| 2023 | Sci-Rep | A-Computational-Framework-for-Physics-Informed-Symbolic-Regression-with-Straightforward-Integration-of-Domain-Knowledge | [论文](https://doi.org/10.1038/s41598-023-28328-2) | [笔记](papers/[传统的符号回归]-[Sci-Rep]-[2023]-[A-Computational-Framework-for-Physics-Informed-Symbolic-Regression-with-Straightforward-Integration-of-Domain-Knowledge].md) | [代码](https://github.com/LironSimon/SciMED) |
| 2020 | Sci-Adv | AI-Feynman-A-Physics-Inspired-Method-for-Symbolic-Regression | [论文](https://doi.org/10.1126/sciadv.aay2631) | [笔记](papers/[传统的符号回归]-[Sci-Adv]-[2020]-[AI-Feynman-A-Physics-Inspired-Method-for-Symbolic-Regression].md) | [代码](https://github.com/SJ001/AI-Feynman) |
| 2018 | Proc-R-Soc-A | Sparse-Identification-of-Nonlinear-Dynamics-for-Model-Predictive-Control-in-the-Low-Data-Limit | [论文](https://doi.org/10.1098/rspa.2018.0335) | [笔记](papers/[传统的符号回归]-[Proc-R-Soc-A]-[2018]-[Sparse-Identification-of-Nonlinear-Dynamics-for-Model-Predictive-Control-in-the-Low-Data-Limit].md) | [代码](https://github.com/eurika-kaiser/SINDY-MPC) |
| 2025 | NeurIPS | Graph-Based-Symbolic-Regression-with-Invariance-and-Constraint-Encoding | [论文](https://openreview.net/forum?id=JYB6wFcbky) | [笔记](papers/[传统的符号回归]-[NeurIPS]-[2025]-[Graph-Based-Symbolic-Regression-with-Invariance-and-Constraint-Encoding].md) | [代码](https://github.com/) |
| 2025 | NeurIPS | Discovering-Symbolic-Partial-Differential-Equation-by-Abductive-Learning | [论文](https://openreview.net/forum?id=j6vywikodV) | [笔记](papers/[传统的符号回归]-[NeurIPS]-[2025]-[Discovering-Symbolic-Partial-Differential-Equation-by-Abductive-Learning].md) | [代码](https://github.com/AbductiveLearning/ABL-PDE) |
| 2023 | NeurIPS | Transformer-Based-Planning-for-Symbolic-Regression | [论文](https://proceedings.neurips.cc/paper_files/paper/2023/hash/8ffb4e3118280a66b192b6f06e0e2596-Abstract-Conference.html) | [笔记](papers/[传统的符号回归]-[NeurIPS]-[2023]-[Transformer-Based-Planning-for-Symbolic-Regression].md) | [代码](https://github.com/deep-symbolic-mathematics/TPSR) |
| 2025 | Nat-Comput-Sci | Discovering-Physical-Laws-with-Parallel-Symbolic-Enumeration | [论文](https://www.nature.com/articles/s43588-025-00904-8) | [笔记](papers/[传统的符号回归]-[Nat-Comput-Sci]-[2025]-[Discovering-Physical-Laws-with-Parallel-Symbolic-Enumeration].md) | [代码](https://github.com/x66ccff/PSRN) |
| 2021 | KBS | Probabilistic-Grammars-for-Equation-Discovery | [论文](https://doi.org/10.1016/j.knosys.2021.107077) | [笔记](papers/[传统的符号回归]-[KBS]-[2021]-[Probabilistic-Grammars-for-Equation-Discovery].md) | [代码](https://github.com/brencej/ProGED) |
| 2023 | Inf-Sci | Dimensionally-Consistent-Equation-Discovery-through-Probabilistic-Attribute-Grammars | [论文](https://doi.org/10.1016/j.ins.2023.03.073) | [笔记](papers/[传统的符号回归]-[Inf-Sci]-[2023]-[Dimensionally-Consistent-Equation-Discovery-through-Probabilistic-Attribute-Grammars].md) | [代码](https://github.com/brencej/ProGED) |
| 2025 | Inf-Fusion | MMSR-Symbolic-regression-is-a-multi-modal-information-fusion-task | [论文](https://doi.org/10.1016/j.inffus.2024.102681) | [笔记](papers/[传统的符号回归]-[Inf-Fusion]-[2025]-[MMSR-Symbolic-regression-is-a-multi-modal-information-fusion-task].md) | [代码](https://github.com/1716757342/MMSR) |
| 2025 | IFAC | Experimental-Design-for-Missing-Physics | [论文](https://doi.org/10.1016/j.ifacol.2025.07.192) | [笔记](papers/[传统的符号回归]-[IFAC]-[2025]-[Experimental-Design-for-Missing-Physics].md) | [代码](https://github.com/) |
| 2024 | ICML | A-Neural-Guided-Dynamic-Symbolic-Network-for-Exploring-Mathematical-Expressions-from-Data | [论文](https://openreview.net/forum?id=IejxxE9DO2) | [笔记](papers/[传统的符号回归]-[ICML]-[2024]-[A-Neural-Guided-Dynamic-Symbolic-Network-for-Exploring-Mathematical-Expressions-from-Data].md) | [代码](https://github.com/AILWQ/DySymNet) |
| 2026 | ICLR | Robust-Equation-Structure-Learning-with-Adaptive-Refinement | [论文](https://openreview.net/forum?id=z9TKJhLVKj) | [笔记](papers/[传统的符号回归]-[ICLR]-[2026]-[Robust-Equation-Structure-Learning-with-Adaptive-Refinement].md) | [代码](https://github.com/Liyunlun/restart) |
| 2025 | ICLR | Symbolic-regression-via-MDLformer-guided-search-from-minimizing-prediction-error-to-minimizing-description-length | [论文](https://openreview.net/forum?id=ljAS7cPAU0) | [笔记](papers/[传统的符号回归]-[ICLR]-[2025]-[Symbolic-regression-via-MDLformer-guided-search-from-minimizing-prediction-error-to-minimizing-description-length].md) | [代码](https://github.com/tsinghua-fib-lab/SR4MDL) |
| 2024 | ICLR | SNIP-Bridging-Mathematical-Symbolic-and-Numeric-Realms-with-Unified-Pre-training | [论文](https://openreview.net/forum?id=KZSEgJGPxu) | [笔记](papers/[传统的符号回归]-[ICLR]-[2024]-[SNIP-Bridging-Mathematical-Symbolic-and-Numeric-Realms-with-Unified-Pre-training].md) | [代码](https://github.com/deep-symbolic-mathematics/Multimodal-Math-Pretraining) |
| 2024 | ICLR | Reinforcement-Symbolic-Regression-Machine | [论文](https://openreview.net/forum?id=PJVUWpPnZC) | [笔记](papers/[传统的符号回归]-[ICLR]-[2024]-[Reinforcement-Symbolic-Regression-Machine].md) | [代码](https://github.com/intell-sci-comput/RSRM) |
| 2023 | ICLR | Deep-Generative-Symbolic-Regression | [论文](https://doi.org/10.48550/arXiv.2401.00282) | [笔记](papers/[传统的符号回归]-[ICLR]-[2023]-[Deep-Generative-Symbolic-Regression].md) | [代码](https://github.com/samholt/DeepGenerativeSymbolicRegression.git) |
| 2021 | ICLR | Deep-Symbolic-Regression-Recovering-Mathematical-Expressions-from-Data-via-Risk-Seeking-Policy-Gradients | [论文](https://doi.org/10.48550/arXiv.1912.04871) | [笔记](papers/[传统的符号回归]-[ICLR]-[2021]-[Deep-Symbolic-Regression-Recovering-Mathematical-Expressions-from-Data-via-Risk-Seeking-Policy-Gradients].md) | [代码](https://github.com/dso-org/deep-symbolic-optimization?utm_source=openai) |
| 2022 | Genetic-Programming-and-Evolvable-Machines | Interpretability-in-Symbolic-Regression-A-Benchmark-of-Explanatory-Methods-Using-the-Feynman-Data-Set | [论文](https://doi.org/10.1007/s10710-022-09435-x) | [笔记](papers/[传统的符号回归]-[Genetic-Programming-and-Evolvable-Machines]-[2022]-[Interpretability-in-Symbolic-Regression-A-Benchmark-of-Explanatory-Methods-Using-the-Feynman-Data-Set].md) | [代码](https://github.com/gAldeia/iirsBenchmark) |
| 2020 | GECCO | Symbolic-Regression-Driven-by-Training-Data-and-Prior-Knowledge | [论文](https://doi.org/10.1145/3377930.3390152) | [笔记](papers/[传统的符号回归]-[GECCO]-[2020]-[Symbolic-Regression-Driven-by-Training-Data-and-Prior-Knowledge].md) | [代码](https://github.com/) |
| 2021 | CIS | Genetic-Programming-with-Separability-Detection-for-Symbolic-Regression | [论文](https://doi.org/10.1007/s40747-020-00240-6) | [笔记](papers/[传统的符号回归]-[CIS]-[2021]-[Genetic-Programming-with-Separability-Detection-for-Symbolic-Regression].md) | [代码](https://www.jianguoyun.com/p/DQ5TLQUQrdfiCBj869ED.) |
| 2026 | arXiv | ViSymRe-Vision-Multimodal-Symbolic-Regression | [论文](https://doi.org/10.48550/arXiv.2412.11139) | [笔记](papers/[传统的符号回归]-[arXiv]-[2026]-[ViSymRe-Vision-Multimodal-Symbolic-Regression].md) | [代码](https://github.com/) |
| 2026 | arXiv | Towards-Scaling-Laws-for-Symbolic-Regression | [论文](https://doi.org/10.48550/arXiv.2510.26064) | [笔记](papers/[传统的符号回归]-[arXiv]-[2026]-[Towards-Scaling-Laws-for-Symbolic-Regression].md) | [代码](https://github.com/) |
| 2026 | arXiv | Multi-Modal-Learning-meets-Genetic-Programming-Analyzing-Alignment-in-Latent-Space-Optimization | [论文](https://doi.org/10.48550/arXiv.2604.08324) | [笔记](papers/[传统的符号回归]-[arXiv]-[2026]-[Multi-Modal-Learning-meets-Genetic-Programming-Analyzing-Alignment-in-Latent-Space-Optimization].md) | [代码](https://github.com/) |
| 2025 | arXiv | StruSR-Structure-Aware-Symbolic-Regression-with-Physics-Informed-Taylor-Guidance | [论文](https://doi.org/10.48550/ARXIV.2510.06635) | [笔记](papers/[传统的符号回归]-[arXiv]-[2025]-[StruSR-Structure-Aware-Symbolic-Regression-with-Physics-Informed-Taylor-Guidance].md) | [代码](https://github.com/) |
| 2025 | arXiv | Introduction-to-Symbolic-Regression-in-the-Physical-Sciences | [论文](https://doi.org/10.48550/ARXIV.2512.15920) | [笔记](papers/[传统的符号回归]-[arXiv]-[2025]-[Introduction-to-Symbolic-Regression-in-the-Physical-Sciences].md) | [代码](https://github.com/) |
| 2025 | arXiv | Improving-Monte-Carlo-Tree-Search-for-Symbolic-Regression | [论文](https://doi.org/10.48550/arXiv.2509.15929) | [笔记](papers/[传统的符号回归]-[arXiv]-[2025]-[Improving-Monte-Carlo-Tree-Search-for-Symbolic-Regression].md) | [代码](https://github.com/PKU-CMEGroup/MCTS-4-SR) |
| 2023 | arXiv | Interpretable-Machine-Learning-for-Science-with-PySR-and-SymbolicRegressionJl | [论文](https://doi.org/10.48550/arXiv.2305.01582) | [笔记](papers/[传统的符号回归]-[arXiv]-[2023]-[Interpretable-Machine-Learning-for-Science-with-PySR-and-SymbolicRegressionJl].md) | [代码](https://github.com/MilesCranmer/pysr_paper/) |
| 2024 | AIR | Interpretable-Scientific-Discovery-with-Symbolic-Regression-A-Review | [论文](https://doi.org/10.1007/s10462-023-10622-0) | [笔记](papers/[传统的符号回归]-[AIR]-[2024]-[Interpretable-Scientific-Discovery-with-Symbolic-Regression-A-Review].md) | [代码](https://github.com/) |
| 2025 | ACM-CSUR | Recent-Advances-in-Symbolic-Regression | [论文](https://doi.org/10.1145/3735634) | [笔记](papers/[传统的符号回归]-[ACM-CSUR]-[2025]-[Recent-Advances-in-Symbolic-Regression].md) | [代码](https://github.com/) |
| - | - | - | - | - | - |

---

## 大模型增强先验

| 年份 | 会议/期刊 | 论文 | 链接 | 摘要 | 代码 |
| --- | --- | --- | --- | --- | --- |
| 2026 | AAAI | CoEvo-Continual-Evolution-of-Symbolic-Solutions-Using-Large-Language-Models | [论文](http://arxiv.org/abs/2412.18890) | [笔记](papers/[大模型改进搜索算法｜大模型增强先验]-[AAAI]-[2026]-[CoEvo-Continual-Evolution-of-Symbolic-Solutions-Using-Large-Language-Models].md) | [代码](https://github.com/pgg3/CoEvo) |
| 2026 | Scientific-Reports | Knowledge-Integration-for-Physics-Informed-Symbolic-Regression-Using-Pre-Trained-Large-Language-Models | [论文](https://doi.org/10.1038/s41598-026-35327-6) | [笔记](papers/[大模型增强先验]-[Scientific-Reports]-[2026]-[Knowledge-Integration-for-Physics-Informed-Symbolic-Regression-Using-Pre-Trained-Large-Language-Models].md) | [代码](https://github.com/bilgesi/SR-LLM-Integration.git) |
| 2024 | ICML | Automated-Statistical-Model-Discovery-with-Language-Models | [论文](https://openreview.net/forum?id=B5906M4Wnd) | [笔记](papers/[大模型增强先验]-[ICML]-[2024]-[Automated-Statistical-Model-Discovery-with-Language-Models].md) | [代码](https://github.com/) |
| 2025 | ICLR | RAG-SR-Retrieval-Augmented-Generation-for-Neural-Symbolic-Regression | [论文](https://openreview.net/forum?id=NdHka08uWn) | [笔记](papers/[大模型增强先验]-[ICLR]-[2025]-[RAG-SR-Retrieval-Augmented-Generation-for-Neural-Symbolic-Regression].md) | [代码](https://github.com/hengzhe-zhang/RAG-SR) |
| 2026 | arXiv | Prior-Guided-Symbolic-Regression-Towards-Scientific-Consistency-in-Equation-Discovery | [论文](https://doi.org/10.48550/ARXIV.2602.13021) | [笔记](papers/[大模型增强先验]-[arXiv]-[2026]-[Prior-Guided-Symbolic-Regression-Towards-Scientific-Consistency-in-Equation-Discovery].md) | [代码](https://github.com/) |
| 2025 | arXiv | In-Context-Learning-and-Reasoning-for-Symbolic-Regression-with-Large-Language-Models | [论文](https://doi.org/10.48550/arXiv.2410.17448) | [笔记](papers/[大模型增强先验]-[arXiv]-[2025]-[In-Context-Learning-and-Reasoning-for-Symbolic-Regression-with-Large-Language-Models].md) | [代码](https://github.com/ATOMSLab/LLMsforSR) |
| 2025 | arXiv | Finetuning-Large-Language-Model-as-an-Effective-Symbolic-Regressor | [论文](https://doi.org/10.48550/arXiv.2508.09897) | [笔记](papers/[大模型增强先验]-[arXiv]-[2025]-[Finetuning-Large-Language-Model-as-an-Effective-Symbolic-Regressor].md) | [代码](https://github.com/) |
| 2025 | arXiv | DrSR-LLM-Based-Scientific-Equation-Discovery-with-Dual-Reasoning-from-Data-and-Experience | [论文](https://arxiv.org/abs/2506.04282) | [笔记](papers/[大模型增强先验]-[arXiv]-[2025]-[DrSR-LLM-Based-Scientific-Equation-Discovery-with-Dual-Reasoning-from-Data-and-Experience].md) | [代码](https://github.com/) |
| - | - | - | - | - | - |

---

## 大模型改进搜索算法

| 年份 | 会议/期刊 | 论文 | 链接 | 摘要 | 代码 |
| --- | --- | --- | --- | --- | --- |
| 2026 | AAAI | CoEvo-Continual-Evolution-of-Symbolic-Solutions-Using-Large-Language-Models | [论文](http://arxiv.org/abs/2412.18890) | [笔记](papers/[大模型改进搜索算法｜大模型增强先验]-[AAAI]-[2026]-[CoEvo-Continual-Evolution-of-Symbolic-Solutions-Using-Large-Language-Models].md) | [代码](https://github.com/pgg3/CoEvo) |
| 2024 | NeurIPS | Symbolic-Regression-with-a-Learned-Concept-Library | [论文](https://doi.org/10.48550/arXiv.2409.09359) | [笔记](papers/[大模型改进搜索算法]-[NeurIPS]-[2024]-[Symbolic-Regression-with-a-Learned-Concept-Library].md) | [代码](https://github.com/trishullab/LibraryAugmentedSymbolicRegression.jl) |
| 2024 | NeurIPS | LaSR-Symbolic-Regression-with-a-Learned-Concept-Library | [论文](https://arxiv.org/abs/2409.09359) | [笔记](papers/[大模型改进搜索算法]-[NeurIPS]-[2024]-[LaSR-Symbolic-Regression-with-a-Learned-Concept-Library].md) | [代码](https://github.com/trishullab/LibraryAugmentedSymbolicRegression.jl.git) |
| 2024 | Nature | Mathematical-Discoveries-from-Program-Search-with-Large-Language-Models | [论文](https://doi.org/10.1038/s41586-023-06924-6) | [笔记](papers/[大模型改进搜索算法]-[Nature]-[2024]-[Mathematical-Discoveries-from-Program-Search-with-Large-Language-Models].md) | [代码](https://github.com/google-deepmind/funsearch) |
| 2025 | ICLR | LLM-SR-Scientific-Equation-Discovery-via-Programming-with-Large-Language-Models | [论文](https://arxiv.org/abs/2404.18400) | [笔记](papers/[大模型改进搜索算法]-[ICLR]-[2025]-[LLM-SR-Scientific-Equation-Discovery-via-Programming-with-Large-Language-Models].md) | [代码](https://github.com/deep-symbolic-mathematics/LLM-SR) |
| 2024 | ICLR | Large-Language-Models-as-Optimizers | [论文](https://openreview.net/forum?id=Bb4VGOWELI) | [笔记](papers/[大模型改进搜索算法]-[ICLR]-[2024]-[Large-Language-Models-as-Optimizers].md) | [代码](https://github.com/google-deepmind/opro) |
| 2026 | arXiv | LLM-Meta-SR-In-Context-Learning-for-Evolving-Selection-Operators-in-Symbolic-Regression | [论文](https://doi.org/10.48550/arXiv.2505.18602) | [笔记](papers/[大模型改进搜索算法]-[arXiv]-[2026]-[LLM-Meta-SR-In-Context-Learning-for-Evolving-Selection-Operators-in-Symbolic-Regression].md) | [代码](https://anonymous.4open.science/r/LLM-Meta-SR/README.md) |
| 2026 | arXiv | LLM-Based-Scientific-Equation-Discovery-via-Physics-Informed-Token-Regularized-Policy-Optimization | [论文](https://doi.org/10.48550/arXiv.2602.10576) | [笔记](papers/[大模型改进搜索算法]-[arXiv]-[2026]-[LLM-Based-Scientific-Equation-Discovery-via-Physics-Informed-Token-Regularized-Policy-Optimization].md) | [代码](https://github.com/) |
| 2025 | arXiv | Iterated-Agent-for-Symbolic-Regression | [论文](https://doi.org/10.48550/arXiv.2510.08317) | [笔记](papers/[大模型改进搜索算法]-[arXiv]-[2025]-[Iterated-Agent-for-Symbolic-Regression].md) | [代码](https://github.com/IdeaSearch/IdeaSearch-framework) |
| 2025 | arxiv | DrSR-LLM-based-Scientific-Equation-Discovery-with-Dual-Reasoning-from-Data-and-Experience | [论文](https://arxiv.org/abs/2506.04282) | [笔记](papers/[大模型改进搜索算法]-[arxiv]-[2025]-[DrSR-LLM-based-Scientific-Equation-Discovery-with-Dual-Reasoning-from-Data-and-Experience].md) | [代码](https://github.com/) |
| - | - | - | - | - | - |

---

## 大模型调用外部工具

| 年份 | 会议/期刊 | 论文 | 链接 | 摘要 | 代码 |
| --- | --- | --- | --- | --- | --- |
| 2024 | PoF | Large-Language-Models-for-Automatic-Equation-Discovery-of-Nonlinear-Dynamics | [论文](https://doi.org/10.1063/5.0224297) | [笔记](papers/[大模型调用外部工具]-[PoF]-[2024]-[Large-Language-Models-for-Automatic-Equation-Discovery-of-Nonlinear-Dynamics].md) | [代码](https://github.com/menggedu/EDL) |
| 2025 | OpenReview | LLM-Based-Symbolic-Regression-with-Tool-Augmented-Multi-Objective-Optimization | [论文](https://openreview.net/forum?id=0L4RWQV8Qa) | [笔记](papers/[大模型调用外部工具]-[OpenReview]-[2025]-[LLM-Based-Symbolic-Regression-with-Tool-Augmented-Multi-Objective-Optimization].md) | [代码](https://github.com/) |
| 2026 | ICLR | MATHMO-Automated-Mathematical-Modeling-through-Adaptive-Search | [论文](https://openreview.net/forum?id=t2fZ2GOwAT) | [笔记](papers/[大模型调用外部工具]-[ICLR]-[2026]-[MATHMO-Automated-Mathematical-Modeling-through-Adaptive-Search].md) | [代码](https://github.com/tennisonliu/MATHMO) |
| 2026 | arXiv | Think-like-a-Scientist-Physics-Guided-LLM-Agent-for-Equation-Discovery | [论文](https://doi.org/10.48550/arXiv.2602.12259) | [笔记](papers/[大模型调用外部工具]-[arXiv]-[2026]-[Think-like-a-Scientist-Physics-Guided-LLM-Agent-for-Equation-Discovery].md) | [代码](https://github.com/) |
| 2026 | arXiv | Agentic-Exploration-of-Physics-Models | [论文](https://doi.org/10.48550/arXiv.2509.24978) | [笔记](papers/[大模型调用外部工具]-[arXiv]-[2026]-[Agentic-Exploration-of-Physics-Models].md) | [代码](https://github.com/MaxNaeg/SciExplorer) |
| 2025 | arXiv | Mimicking-the-Physicists-Eye-A-VLM-centric-Approach-for-Physics-Formula-Discovery | [论文](https://doi.org/10.48550/arXiv.2508.17380) | [笔记](papers/[大模型调用外部工具]-[arXiv]-[2025]-[Mimicking-the-Physicists-Eye-A-VLM-centric-Approach-for-Physics-Formula-Discovery].md) | [代码](https://github.com/Jiaaqiliu/VIPER-R1) |
| - | - | - | - | - | - |

---

## 基于大模型的符号回归测试基准

| 年份 | 会议/期刊 | 论文 | 链接 | 摘要 | 代码 |
| --- | --- | --- | --- | --- | --- |
| 2025 | ICML | LLM-SRBench-A-New-Benchmark-for-Scientific-Equation-Discovery-with-Large-Language-Models | [论文](http://arxiv.org/abs/2504.10415) | [笔记](papers/[基于大模型的符号回归测试基准]-[ICML]-[2025]-[LLM-SRBench-A-New-Benchmark-for-Scientific-Equation-Discovery-with-Large-Language-Models].md) | [代码](https://huggingface.co/datasets/nnheui/llm-srbench) |
| 2025 | ICLR | NewtonBench-Benchmarking-Generalizable-Scientific-Law-Discovery-in-LLM-Agents | [论文](https://doi.org/10.48550/arXiv.2510.07172) | [笔记](papers/[基于大模型的符号回归测试基准]-[ICLR]-[2025]-[NewtonBench-Benchmarking-Generalizable-Scientific-Law-Discovery-in-LLM-Agents].md) | [代码](https://github.com/HKUST-KnowComp/NewtonBench) |
| 2026 | AAAI | MDBench-Benchmarking-Data-Driven-Methods-for-Model-Discovery | [论文](https://doi.org/10.48550/arXiv.2509.20529) | [笔记](papers/[基于大模型的符号回归测试基准]-[AAAI]-[2026]-[MDBench-Benchmarking-Data-Driven-Methods-for-Model-Discovery].md) | [代码](https://github.com/gryaklab/mdbench) |
| - | - | - | - | - | - |

---

## 基于大模型的符号回归的应用

| 年份 | 会议/期刊 | 论文 | 链接 | 摘要 | 代码 |
| --- | --- | --- | --- | --- | --- |
| 2026 | NeurIPS | AutoSciDACT-Automated-Scientific-Discovery-through-Contrastive-Embedding-and-Hypothesis-Testing | [论文](https://doi.org/10.48550/arXiv.2510.21935) | [笔记](papers/[基于大模型的符号回归的应用]-[NeurIPS]-[2026]-[AutoSciDACT-Automated-Scientific-Discovery-through-Contrastive-Embedding-and-Hypothesis-Testing].md) | [代码](https://github.com/) |
| 2025 | Nat-Comput-Sci | Discovering-Network-Dynamics-with-Neural-Symbolic-Regression | [论文](https://doi.org/10.1038/s43588-025-00893-8) | [笔记](papers/[基于大模型的符号回归的应用]-[Nat-Comput-Sci]-[2025]-[Discovering-Network-Dynamics-with-Neural-Symbolic-Regression].md) | [代码](https://github.com/tsinghua-fib-lab/ND2) |
| 2024 | arXiv | Combining-Neural-Networks-and-Symbolic-Regression-for-Analytical-Lyapunov-Function-Discovery | [论文](https://doi.org/10.48550/arXiv.2406.15675) | [笔记](papers/[基于大模型的符号回归的应用]-[arXiv]-[2024]-[Combining-Neural-Networks-and-Symbolic-Regression-for-Analytical-Lyapunov-Function-Discovery].md) | [代码](https://github.com/HaohanZou/CoNSAL) |
| - | - | - | - | - | - |

---

## 仓库结构

```text
review-for-symbolic-regression/
├── image/              # 存放论文相关的图片、图表等
├── paper/              # 论文摘要
├── Example.md          # 论文摘要的撰写范例
└── README.md           # 本说明文件
```

---

## 工具使用

本项目提供 `main.py` 脚本用于自动解析论文文件并更新 README.md 表格。

### 环境要求

```bash
pip install -r requirements.txt
# 或使用 uv
uv sync
```

### 命令行参数

| 参数 | 说明 |
| --- | --- |
| `--all`, `-a` | 扫描 `papers/` 目录，处理所有论文文件 |
| `--paper`, `-p` | 指定单个论文文件路径 |
| `--force`, `-f` | 强制覆盖已存在的论文条目（先删除旧条目再插入新条目） |
| `--check`, `-c` | 仅检查，不写入文件（仅在 `--all` 模式下生效） |
| `--rename`, `-r` | 重命名 `papers/` 目录下所有 `.md` 文件为标准格式 |
| `--dry-run`, `-n` | 预览重命名结果，不实际执行（需配合 `--rename` 使用） |

### 使用示例

```bash
# ========== 论文添加与更新 ==========

# 添加单篇论文（自动跳过已存在的）
uv run main.py --paper "papers/[方向]-[会议]-[年份]-[论文名].md"

# 更新已存在的论文（使用 --force 先删旧再插新）
uv run main.py --paper "papers/[方向]-[会议]-[年份]-[论文名].md" --force

# 扫描并处理 papers/ 目录下所有论文（自动跳过已存在的）
uv run main.py --all

# 检查 papers/ 目录下有哪些论文会被添加（不写入）
uv run main.py --all --check

# 强制重新添加所有论文（会删除旧条目后重新插入，用于更新修改过的论文）
uv run main.py --all --force

# ========== 文件重命名 ==========

# 预览要重命名的文件（不会实际执行）
uv run main.py --rename --dry-run

# 将 papers/ 目录下所有文件重命名为标准格式
# 格式：[方向]-[会议/期刊名]-[年份]-[论文名].md
# 多方向用 ｜ 分隔，如：[方向1｜方向2]-[会议]-[年份]-[论文名].md
uv run main.py --rename

# 强制重命名（包括已是标准格式的文件）
uv run main.py --rename --force
```

### 文件命名规范

文件名格式：`[方向]-[会议/期刊名]-[年份]-[论文名].md`

示例：

- 单方向：`[搜索算法]-[NeurIPS]-[2024]-[LaSR-Symbolic-Regression-with-a-Learned-Concept-Library].md`
- 多方向：`[搜索算法｜增强先验]-[AAAI]-[2026]-[CoEvo-Continual-Evolution-of-Symbolic-Solutions].md`

方向请使用 README.md 表格中的分类，多个方向用 `｜` 分隔。

---

## 如何贡献

我们鼓励所有成员积极贡献自己阅读的论文摘要，请严格遵循以下步骤：

### 1. Fork & Clone

Fork 本仓库到你的 GitHub 账户，然后克隆到本地。

```
git clone https://github.com/你的用户名/review-for-symbolic-regression.git && cd review-for-symbolic-regression
```

### 2. 添加原始仓库为 upstream

```
git remote add upstream https://github.com/你的用户名/review-for-symbolic-regression.git
```

### 3. 每次准备撰写新摘要前，请先同步主分支并创建一个独立分支

a) 切换回主分支并拉取上游最新代码

```
git checkout main
git pull upstream main
```

b) 创建并切换到一个新分支 (分支名建议反映论文内容)

```
git checkout -b 分支名
```

### 4. 命名规范

`paper/` 下的文件名请严格按照以下格式命名：

```
[方向]-[会议/期刊名]-[年份]-[论文名(完整的名字而不是缩写)].md
```

示例: `LLM-S-NeurIPS-2023-Symbolic-Regression-with-LLM.md`

研究方向请参考本 README.md 中的分类，倘若是其中没有的，请手动添加，并在命名时使用新增的方向名称。

论文正文第一行的标题格式同样支持多个方向，写法为 `[方向1｜方向2]-[会议/期刊名]-[年份]-[论文名]`。

`image/` 下的文件命名为 `[年]-[月]-[日]-[编号]-[姓名缩写].png`

示例：`2024010101mmh.png`

### 5. 填写内容

参照 Example.md 中的模板，填写论文的各项信息，确保内容精炼、准确。

### 6. 修改 README.md

参照 README.md 中的表格，增加新论文的链接、摘要和代码。

### 7. 提交、同步与推送

1) 暂存并提交本地更改

```
git add .
git commit -m "你的提交信息，例如：Add summary for [论文名]"
```

2) 推送当前功能分支到你个人的 GitHub (origin)

```
git push origin 分支名
```

### 8. 发起 Pull Request

向本仓库的主分支发起一个 Pull Request (PR)，并等待审核合并。
