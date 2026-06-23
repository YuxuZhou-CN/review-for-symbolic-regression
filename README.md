<div align="center">

# LLM for Symbolic Regression

[![Awesome](https://img.shields.io/badge/Awesome-0066CC?style=for-the-badge&logo=awesome-lists&logoColor=white)](https://github.com/sindresorhus/awesome)
[![License](https://img.shields.io/badge/License-Apache%202.0-red?style=for-the-badge&logo=apache&logoColor=white)](http://www.apache.org/licenses/LICENSE-2.0)

</div>

## Table of Contents

- [Traditional SR](#traditional-sr)
- [LLM Priors](#llm-priors)
- [LLM Search](#llm-search)
- [LLM Tool Use](#llm-tool-use)
- [LLM SR Benchmarks](#llm-sr-benchmarks)
- [LLM SR Applications](#llm-sr-applications)
- [LLM Search and Priors](#llm-search-and-priors)

---

## Traditional SR

| Year | Venue / Journal | Paper | Link | Note | Code |
| --- | --- | --- | --- | --- | --- |
| 2026 | arXiv | ViSymRe-Vision-Multimodal-Symbolic-Regression | [Paper](https://doi.org/10.48550/arXiv.2412.11139) | [Note](papers/%5BTraditional%20SR%5D-%5BarXiv%5D-%5B2026%5D-%5BViSymRe-Vision-Multimodal-Symbolic-Regression%5D.md) | [Code](https://github.com/) |
| 2026 | arXiv | Towards-Scaling-Laws-for-Symbolic-Regression | [Paper](https://doi.org/10.48550/arXiv.2510.26064) | [Note](papers/%5BTraditional%20SR%5D-%5BarXiv%5D-%5B2026%5D-%5BTowards-Scaling-Laws-for-Symbolic-Regression%5D.md) | [Code](https://github.com/) |
| 2026 | arXiv | Multi-Modal-Learning-meets-Genetic-Programming-Analyzing-Alignment-in-Latent-Space-Optimization | [Paper](https://doi.org/10.48550/arXiv.2604.08324) | [Note](papers/%5BTraditional%20SR%5D-%5BarXiv%5D-%5B2026%5D-%5BMulti-Modal-Learning-meets-Genetic-Programming-Analyzing-Alignment-in-Latent-Space-Optimization%5D.md) | [Code](https://github.com/) |
| 2026 | ICLR | Robust-Equation-Structure-Learning-with-Adaptive-Refinement | [Paper](https://openreview.net/forum?id=z9TKJhLVKj) | [Note](papers/%5BTraditional%20SR%5D-%5BICLR%5D-%5B2026%5D-%5BRobust-Equation-Structure-Learning-with-Adaptive-Refinement%5D.md) | [Code](https://github.com/Liyunlun/restart) |
| 2025 | arXiv | StruSR-Structure-Aware-Symbolic-Regression-with-Physics-Informed-Taylor-Guidance | [Paper](https://doi.org/10.48550/ARXIV.2510.06635) | [Note](papers/%5BTraditional%20SR%5D-%5BarXiv%5D-%5B2025%5D-%5BStruSR-Structure-Aware-Symbolic-Regression-with-Physics-Informed-Taylor-Guidance%5D.md) | [Code](https://github.com/) |
| 2025 | arXiv | Introduction-to-Symbolic-Regression-in-the-Physical-Sciences | [Paper](https://doi.org/10.48550/ARXIV.2512.15920) | [Note](papers/%5BTraditional%20SR%5D-%5BarXiv%5D-%5B2025%5D-%5BIntroduction-to-Symbolic-Regression-in-the-Physical-Sciences%5D.md) | [Code](https://github.com/) |
| 2025 | arXiv | Improving-Monte-Carlo-Tree-Search-for-Symbolic-Regression | [Paper](https://doi.org/10.48550/arXiv.2509.15929) | [Note](papers/%5BTraditional%20SR%5D-%5BarXiv%5D-%5B2025%5D-%5BImproving-Monte-Carlo-Tree-Search-for-Symbolic-Regression%5D.md) | [Code](https://github.com/PKU-CMEGroup/MCTS-4-SR) |
| 2025 | NeurIPS | Graph-Based-Symbolic-Regression-with-Invariance-and-Constraint-Encoding | [Paper](https://openreview.net/forum?id=JYB6wFcbky) | [Note](papers/%5BTraditional%20SR%5D-%5BNeurIPS%5D-%5B2025%5D-%5BGraph-Based-Symbolic-Regression-with-Invariance-and-Constraint-Encoding%5D.md) | [Code](https://github.com/) |
| 2025 | NeurIPS | Discovering-Symbolic-Partial-Differential-Equation-by-Abductive-Learning | [Paper](https://openreview.net/forum?id=j6vywikodV) | [Note](papers/%5BTraditional%20SR%5D-%5BNeurIPS%5D-%5B2025%5D-%5BDiscovering-Symbolic-Partial-Differential-Equation-by-Abductive-Learning%5D.md) | [Code](https://github.com/AbductiveLearning/ABL-PDE) |
| 2025 | Nat-Comput-Sci | Discovering-Physical-Laws-with-Parallel-Symbolic-Enumeration | [Paper](https://www.nature.com/articles/s43588-025-00904-8) | [Note](papers/%5BTraditional%20SR%5D-%5BNat-Comput-Sci%5D-%5B2025%5D-%5BDiscovering-Physical-Laws-with-Parallel-Symbolic-Enumeration%5D.md) | [Code](https://github.com/x66ccff/PSRN) |
| 2025 | Inf-Fusion | MMSR-Symbolic-regression-is-a-multi-modal-information-fusion-task | [Paper](https://doi.org/10.1016/j.inffus.2024.102681) | [Note](papers/%5BTraditional%20SR%5D-%5BInf-Fusion%5D-%5B2025%5D-%5BMMSR-Symbolic-regression-is-a-multi-modal-information-fusion-task%5D.md) | [Code](https://github.com/1716757342/MMSR) |
| 2025 | IFAC | Experimental-Design-for-Missing-Physics | [Paper](https://doi.org/10.1016/j.ifacol.2025.07.192) | [Note](papers/%5BTraditional%20SR%5D-%5BIFAC%5D-%5B2025%5D-%5BExperimental-Design-for-Missing-Physics%5D.md) | [Code](https://github.com/) |
| 2025 | ICLR | Symbolic-regression-via-MDLformer-guided-search-from-minimizing-prediction-error-to-minimizing-description-length | [Paper](https://openreview.net/forum?id=ljAS7cPAU0) | [Note](papers/%5BTraditional%20SR%5D-%5BICLR%5D-%5B2025%5D-%5BSymbolic-regression-via-MDLformer-guided-search-from-minimizing-prediction-error-to-minimizing-description-length%5D.md) | [Code](https://github.com/tsinghua-fib-lab/SR4MDL) |
| 2025 | ACM-CSUR | Recent-Advances-in-Symbolic-Regression | [Paper](https://doi.org/10.1145/3735634) | [Note](papers/%5BTraditional%20SR%5D-%5BACM-CSUR%5D-%5B2025%5D-%5BRecent-Advances-in-Symbolic-Regression%5D.md) | [Code](https://github.com/) |
| 2024 | ICML | A-Neural-Guided-Dynamic-Symbolic-Network-for-Exploring-Mathematical-Expressions-from-Data | [Paper](https://openreview.net/forum?id=IejxxE9DO2) | [Note](papers/%5BTraditional%20SR%5D-%5BICML%5D-%5B2024%5D-%5BA-Neural-Guided-Dynamic-Symbolic-Network-for-Exploring-Mathematical-Expressions-from-Data%5D.md) | [Code](https://github.com/AILWQ/DySymNet) |
| 2024 | ICLR | SNIP-Bridging-Mathematical-Symbolic-and-Numeric-Realms-with-Unified-Pre-training | [Paper](https://openreview.net/forum?id=KZSEgJGPxu) | [Note](papers/%5BTraditional%20SR%5D-%5BICLR%5D-%5B2024%5D-%5BSNIP-Bridging-Mathematical-Symbolic-and-Numeric-Realms-with-Unified-Pre-training%5D.md) | [Code](https://github.com/deep-symbolic-mathematics/Multimodal-Math-Pretraining) |
| 2024 | ICLR | Reinforcement-Symbolic-Regression-Machine | [Paper](https://openreview.net/forum?id=PJVUWpPnZC) | [Note](papers/%5BTraditional%20SR%5D-%5BICLR%5D-%5B2024%5D-%5BReinforcement-Symbolic-Regression-Machine%5D.md) | [Code](https://github.com/intell-sci-comput/RSRM) |
| 2024 | AIR | Interpretable-Scientific-Discovery-with-Symbolic-Regression-A-Review | [Paper](https://doi.org/10.1007/s10462-023-10622-0) | [Note](papers/%5BTraditional%20SR%5D-%5BAIR%5D-%5B2024%5D-%5BInterpretable-Scientific-Discovery-with-Symbolic-Regression-A-Review%5D.md) | [Code](https://github.com/) |
| 2023 | arXiv | Interpretable-Machine-Learning-for-Science-with-PySR-and-SymbolicRegressionJl | [Paper](https://doi.org/10.48550/arXiv.2305.01582) | [Note](papers/%5BTraditional%20SR%5D-%5BarXiv%5D-%5B2023%5D-%5BInterpretable-Machine-Learning-for-Science-with-PySR-and-SymbolicRegressionJl%5D.md) | [Code](https://github.com/MilesCranmer/pysr_paper/) |
| 2023 | Sci-Rep | A-Computational-Framework-for-Physics-Informed-Symbolic-Regression-with-Straightforward-Integration-of-Domain-Knowledge | [Paper](https://doi.org/10.1038/s41598-023-28328-2) | [Note](papers/%5BTraditional%20SR%5D-%5BSci-Rep%5D-%5B2023%5D-%5BA-Computational-Framework-for-Physics-Informed-Symbolic-Regression-with-Straightforward-Integration-of-Domain-Knowledge%5D.md) | [Code](https://github.com/LironSimon/SciMED) |
| 2023 | NeurIPS | Transformer-Based-Planning-for-Symbolic-Regression | [Paper](https://proceedings.neurips.cc/paper_files/paper/2023/hash/8ffb4e3118280a66b192b6f06e0e2596-Abstract-Conference.html) | [Note](papers/%5BTraditional%20SR%5D-%5BNeurIPS%5D-%5B2023%5D-%5BTransformer-Based-Planning-for-Symbolic-Regression%5D.md) | [Code](https://github.com/deep-symbolic-mathematics/TPSR) |
| 2023 | Inf-Sci | Dimensionally-Consistent-Equation-Discovery-through-Probabilistic-Attribute-Grammars | [Paper](https://doi.org/10.1016/j.ins.2023.03.073) | [Note](papers/%5BTraditional%20SR%5D-%5BInf-Sci%5D-%5B2023%5D-%5BDimensionally-Consistent-Equation-Discovery-through-Probabilistic-Attribute-Grammars%5D.md) | [Code](https://github.com/brencej/ProGED) |
| 2023 | ICLR | Deep-Generative-Symbolic-Regression | [Paper](https://doi.org/10.48550/arXiv.2401.00282) | [Note](papers/%5BTraditional%20SR%5D-%5BICLR%5D-%5B2023%5D-%5BDeep-Generative-Symbolic-Regression%5D.md) | [Code](https://github.com/samholt/DeepGenerativeSymbolicRegression.git) |
| 2022 | Genetic-Programming-and-Evolvable-Machines | Interpretability-in-Symbolic-Regression-A-Benchmark-of-Explanatory-Methods-Using-the-Feynman-Data-Set | [Paper](https://doi.org/10.1007/s10710-022-09435-x) | [Note](papers/%5BTraditional%20SR%5D-%5BGenetic-Programming-and-Evolvable-Machines%5D-%5B2022%5D-%5BInterpretability-in-Symbolic-Regression-A-Benchmark-of-Explanatory-Methods-Using-the-Feynman-Data-Set%5D.md) | [Code](https://github.com/gAldeia/iirsBenchmark) |
| 2021 | KBS | Probabilistic-Grammars-for-Equation-Discovery | [Paper](https://doi.org/10.1016/j.knosys.2021.107077) | [Note](papers/%5BTraditional%20SR%5D-%5BKBS%5D-%5B2021%5D-%5BProbabilistic-Grammars-for-Equation-Discovery%5D.md) | [Code](https://github.com/brencej/ProGED) |
| 2021 | ICLR | Deep-Symbolic-Regression-Recovering-Mathematical-Expressions-from-Data-via-Risk-Seeking-Policy-Gradients | [Paper](https://doi.org/10.48550/arXiv.1912.04871) | [Note](papers/%5BTraditional%20SR%5D-%5BICLR%5D-%5B2021%5D-%5BDeep-Symbolic-Regression-Recovering-Mathematical-Expressions-from-Data-via-Risk-Seeking-Policy-Gradients%5D.md) | [Code](https://github.com/dso-org/deep-symbolic-optimization?utm_source=openai) |
| 2021 | CIS | Genetic-Programming-with-Separability-Detection-for-Symbolic-Regression | [Paper](https://doi.org/10.1007/s40747-020-00240-6) | [Note](papers/%5BTraditional%20SR%5D-%5BCIS%5D-%5B2021%5D-%5BGenetic-Programming-with-Separability-Detection-for-Symbolic-Regression%5D.md) | [Code](https://www.jianguoyun.com/p/DQ5TLQUQrdfiCBj869ED.) |
| 2020 | Sci-Adv | AI-Feynman-A-Physics-Inspired-Method-for-Symbolic-Regression | [Paper](https://doi.org/10.1126/sciadv.aay2631) | [Note](papers/%5BTraditional%20SR%5D-%5BSci-Adv%5D-%5B2020%5D-%5BAI-Feynman-A-Physics-Inspired-Method-for-Symbolic-Regression%5D.md) | [Code](https://github.com/SJ001/AI-Feynman) |
| 2020 | GECCO | Symbolic-Regression-Driven-by-Training-Data-and-Prior-Knowledge | [Paper](https://doi.org/10.1145/3377930.3390152) | [Note](papers/%5BTraditional%20SR%5D-%5BGECCO%5D-%5B2020%5D-%5BSymbolic-Regression-Driven-by-Training-Data-and-Prior-Knowledge%5D.md) | [Code](https://github.com/) |
| 2018 | Proc-R-Soc-A | Sparse-Identification-of-Nonlinear-Dynamics-for-Model-Predictive-Control-in-the-Low-Data-Limit | [Paper](https://doi.org/10.1098/rspa.2018.0335) | [Note](papers/%5BTraditional%20SR%5D-%5BProc-R-Soc-A%5D-%5B2018%5D-%5BSparse-Identification-of-Nonlinear-Dynamics-for-Model-Predictive-Control-in-the-Low-Data-Limit%5D.md) | [Code](https://github.com/eurika-kaiser/SINDY-MPC) |
| - | - | - | - | - | - |

---

## LLM Priors

| Year | Venue / Journal | Paper | Link | Note | Code |
| --- | --- | --- | --- | --- | --- |
| 2026 | arXiv | Prior-Guided-Symbolic-Regression-Towards-Scientific-Consistency-in-Equation-Discovery | [Paper](https://doi.org/10.48550/ARXIV.2602.13021) | [Note](papers/%5BLLM%20Priors%5D-%5BarXiv%5D-%5B2026%5D-%5BPrior-Guided-Symbolic-Regression-Towards-Scientific-Consistency-in-Equation-Discovery%5D.md) | [Code](https://github.com/) |
| 2026 | Scientific-Reports | Knowledge-Integration-for-Physics-Informed-Symbolic-Regression-Using-Pre-Trained-Large-Language-Models | [Paper](https://doi.org/10.1038/s41598-026-35327-6) | [Note](papers/%5BLLM%20Priors%5D-%5BScientific-Reports%5D-%5B2026%5D-%5BKnowledge-Integration-for-Physics-Informed-Symbolic-Regression-Using-Pre-Trained-Large-Language-Models%5D.md) | [Code](https://github.com/bilgesi/SR-LLM-Integration.git) |
| 2025 | arXiv | In-Context-Learning-and-Reasoning-for-Symbolic-Regression-with-Large-Language-Models | [Paper](https://doi.org/10.48550/arXiv.2410.17448) | [Note](papers/%5BLLM%20Priors%5D-%5BarXiv%5D-%5B2025%5D-%5BIn-Context-Learning-and-Reasoning-for-Symbolic-Regression-with-Large-Language-Models%5D.md) | [Code](https://github.com/ATOMSLab/LLMsforSR) |
| 2025 | arXiv | Finetuning-Large-Language-Model-as-an-Effective-Symbolic-Regressor | [Paper](https://doi.org/10.48550/arXiv.2508.09897) | [Note](papers/%5BLLM%20Priors%5D-%5BarXiv%5D-%5B2025%5D-%5BFinetuning-Large-Language-Model-as-an-Effective-Symbolic-Regressor%5D.md) | [Code](https://github.com/) |
| 2025 | arXiv | DrSR-LLM-Based-Scientific-Equation-Discovery-with-Dual-Reasoning-from-Data-and-Experience | [Paper](https://arxiv.org/abs/2506.04282) | [Note](papers/%5BLLM%20Priors%5D-%5BarXiv%5D-%5B2025%5D-%5BDrSR-LLM-Based-Scientific-Equation-Discovery-with-Dual-Reasoning-from-Data-and-Experience%5D.md) | [Code](https://github.com/) |
| 2025 | ICLR | RAG-SR-Retrieval-Augmented-Generation-for-Neural-Symbolic-Regression | [Paper](https://openreview.net/forum?id=NdHka08uWn) | [Note](papers/%5BLLM%20Priors%5D-%5BICLR%5D-%5B2025%5D-%5BRAG-SR-Retrieval-Augmented-Generation-for-Neural-Symbolic-Regression%5D.md) | [Code](https://github.com/hengzhe-zhang/RAG-SR) |
| 2025 | ICLR | LLM-SR-Scientific-Equation-Discovery-via-Programming-with-Large-Language-Models | [Paper](https://doi.org/10.48550/arXiv.2404.18400) | [Note](papers/%5BLLM%20Priors%5D-%5BICLR%5D-%5B2025%5D-%5BLLM-SR-Scientific-Equation-Discovery-via-Programming-with-Large-Language-Models%5D.md) | [Code](https://github.com/deep-symbolic-mathematics/LLM-SR) |
| 2024 | ICML | Automated-Statistical-Model-Discovery-with-Language-Models | [Paper](https://openreview.net/forum?id=B5906M4Wnd) | [Note](papers/%5BLLM%20Priors%5D-%5BICML%5D-%5B2024%5D-%5BAutomated-Statistical-Model-Discovery-with-Language-Models%5D.md) | [Code](https://github.com/) |
| - | - | - | - | - | - |

---

## LLM Search

| Year | Venue / Journal | Paper | Link | Note | Code |
| --- | --- | --- | --- | --- | --- |
| 2026 | arXiv | LLM-Meta-SR-In-Context-Learning-for-Evolving-Selection-Operators-in-Symbolic-Regression | [Paper](https://doi.org/10.48550/arXiv.2505.18602) | [Note](papers/%5BLLM%20Search%5D-%5BarXiv%5D-%5B2026%5D-%5BLLM-Meta-SR-In-Context-Learning-for-Evolving-Selection-Operators-in-Symbolic-Regression%5D.md) | [Code](https://anonymous.4open.science/r/LLM-Meta-SR/README.md) |
| 2026 | arXiv | LLM-Based-Scientific-Equation-Discovery-via-Physics-Informed-Token-Regularized-Policy-Optimization | [Paper](https://doi.org/10.48550/arXiv.2602.10576) | [Note](papers/%5BLLM%20Search%5D-%5BarXiv%5D-%5B2026%5D-%5BLLM-Based-Scientific-Equation-Discovery-via-Physics-Informed-Token-Regularized-Policy-Optimization%5D.md) | [Code](https://github.com/) |
| 2025 | arxiv | DrSR-LLM-based-Scientific-Equation-Discovery-with-Dual-Reasoning-from-Data-and-Experience | [Paper](https://arxiv.org/abs/2506.04282) | [Note](papers/%5BLLM%20Search%5D-%5Barxiv%5D-%5B2025%5D-%5BDrSR-LLM-based-Scientific-Equation-Discovery-with-Dual-Reasoning-from-Data-and-Experience%5D.md) | [Code](https://github.com/) |
| 2025 | arXiv | Iterated-Agent-for-Symbolic-Regression | [Paper](https://doi.org/10.48550/arXiv.2510.08317) | [Note](papers/%5BLLM%20Search%5D-%5BarXiv%5D-%5B2025%5D-%5BIterated-Agent-for-Symbolic-Regression%5D.md) | [Code](https://github.com/IdeaSearch/IdeaSearch-framework) |
| 2025 | ICLR | LLM-SR-Scientific-Equation-Discovery-via-Programming-with-Large-Language-Models | [Paper](https://arxiv.org/abs/2404.18400) | [Note](papers/%5BLLM%20Search%5D-%5BICLR%5D-%5B2025%5D-%5BLLM-SR-Scientific-Equation-Discovery-via-Programming-with-Large-Language-Models%5D.md) | [Code](https://github.com/deep-symbolic-mathematics/LLM-SR) |
| 2025 | AAAI | CoEvo-Continual-Evolution-of-Symbolic-Solutions-Using-Large-Language-Models | [Paper](https://doi.org/10.48550/arXiv.2412.18890) | [Note](papers/%5BLLM%20Search%5D-%5BAAAI%5D-%5B2025%5D-%5BCoEvo-Continual-Evolution-of-Symbolic-Solutions-Using-Large-Language-Models%5D.md) | [Code](https://github.com/pgg3/CoEvo) |
| 2024 | NeurIPS | Symbolic-Regression-with-a-Learned-Concept-Library | [Paper](https://doi.org/10.48550/arXiv.2409.09359) | [Note](papers/%5BLLM%20Search%5D-%5BNeurIPS%5D-%5B2024%5D-%5BSymbolic-Regression-with-a-Learned-Concept-Library%5D.md) | [Code](https://github.com/trishullab/LibraryAugmentedSymbolicRegression.jl) |
| 2024 | NeurIPS | LaSR-Symbolic-Regression-with-a-Learned-Concept-Library | [Paper](https://arxiv.org/abs/2409.09359) | [Note](papers/%5BLLM%20Search%5D-%5BNeurIPS%5D-%5B2024%5D-%5BLaSR-Symbolic-Regression-with-a-Learned-Concept-Library%5D.md) | [Code](https://github.com/trishullab/LibraryAugmentedSymbolicRegression.jl.git) |
| 2024 | Nature | Mathematical-Discoveries-from-Program-Search-with-Large-Language-Models | [Paper](https://doi.org/10.1038/s41586-023-06924-6) | [Note](papers/%5BLLM%20Search%5D-%5BNature%5D-%5B2024%5D-%5BMathematical-Discoveries-from-Program-Search-with-Large-Language-Models%5D.md) | [Code](https://github.com/google-deepmind/funsearch) |
| 2024 | ICLR | Large-Language-Models-as-Optimizers | [Paper](https://openreview.net/forum?id=Bb4VGOWELI) | [Note](papers/%5BLLM%20Search%5D-%5BICLR%5D-%5B2024%5D-%5BLarge-Language-Models-as-Optimizers%5D.md) | [Code](https://github.com/google-deepmind/opro) |
| - | - | - | - | - | - |

---

## LLM Tool Use

| Year | Venue / Journal | Paper | Link | Note | Code |
| --- | --- | --- | --- | --- | --- |
| 2026 | arXiv | Think-like-a-Scientist-Physics-Guided-LLM-Agent-for-Equation-Discovery | [Paper](https://doi.org/10.48550/arXiv.2602.12259) | [Note](papers/%5BLLM%20Tool%20Use%5D-%5BarXiv%5D-%5B2026%5D-%5BThink-like-a-Scientist-Physics-Guided-LLM-Agent-for-Equation-Discovery%5D.md) | [Code](https://github.com/) |
| 2026 | arXiv | Agentic-Exploration-of-Physics-Models | [Paper](https://doi.org/10.48550/arXiv.2509.24978) | [Note](papers/%5BLLM%20Tool%20Use%5D-%5BarXiv%5D-%5B2026%5D-%5BAgentic-Exploration-of-Physics-Models%5D.md) | [Code](https://github.com/MaxNaeg/SciExplorer) |
| 2026 | ICLR | MATHMO-Automated-Mathematical-Modeling-through-Adaptive-Search | [Paper](https://openreview.net/forum?id=t2fZ2GOwAT) | [Note](papers/%5BLLM%20Tool%20Use%5D-%5BICLR%5D-%5B2026%5D-%5BMATHMO-Automated-Mathematical-Modeling-through-Adaptive-Search%5D.md) | [Code](https://github.com/tennisonliu/MATHMO) |
| 2025 | arXiv | Mimicking-the-Physicists-Eye-A-VLM-centric-Approach-for-Physics-Formula-Discovery | [Paper](https://doi.org/10.48550/arXiv.2508.17380) | [Note](papers/%5BLLM%20Tool%20Use%5D-%5BarXiv%5D-%5B2025%5D-%5BMimicking-the-Physicists-Eye-A-VLM-centric-Approach-for-Physics-Formula-Discovery%5D.md) | [Code](https://github.com/Jiaaqiliu/VIPER-R1) |
| 2025 | OpenReview | LLM-Based-Symbolic-Regression-with-Tool-Augmented-Multi-Objective-Optimization | [Paper](https://openreview.net/forum?id=0L4RWQV8Qa) | [Note](papers/%5BLLM%20Tool%20Use%5D-%5BOpenReview%5D-%5B2025%5D-%5BLLM-Based-Symbolic-Regression-with-Tool-Augmented-Multi-Objective-Optimization%5D.md) | [Code](https://github.com/) |
| 2024 | PoF | Large-Language-Models-for-Automatic-Equation-Discovery-of-Nonlinear-Dynamics | [Paper](https://doi.org/10.1063/5.0224297) | [Note](papers/%5BLLM%20Tool%20Use%5D-%5BPoF%5D-%5B2024%5D-%5BLarge-Language-Models-for-Automatic-Equation-Discovery-of-Nonlinear-Dynamics%5D.md) | [Code](https://github.com/menggedu/EDL) |
| - | - | - | - | - | - |

---

## LLM SR Benchmarks

| Year | Venue / Journal | Paper | Link | Note | Code |
| --- | --- | --- | --- | --- | --- |
| 2026 | AAAI | MDBench-Benchmarking-Data-Driven-Methods-for-Model-Discovery | [Paper](https://doi.org/10.48550/arXiv.2509.20529) | [Note](papers/%5BLLM%20SR%20Benchmarks%5D-%5BAAAI%5D-%5B2026%5D-%5BMDBench-Benchmarking-Data-Driven-Methods-for-Model-Discovery%5D.md) | [Code](https://github.com/gryaklab/mdbench) |
| 2025 | arXiv | LLM-SRBench-A-New-Benchmark-for-Scientific-Equation-Discovery-with-Large-Language-Models | [Paper](https://doi.org/10.48550/arXiv.2504.10415) | [Note](papers/%5BLLM%20SR%20Benchmarks%5D-%5BarXiv%5D-%5B2025%5D-%5BLLM-SRBench-A-New-Benchmark-for-Scientific-Equation-Discovery-with-Large-Language-Models%5D.md) | [Code](https://github.com/deep-symbolic-mathematics/llm-srbench) |
| 2025 | ICML | LLM-SRBench-A-New-Benchmark-for-Scientific-Equation-Discovery-with-Large-Language-Models | [Paper](http://arxiv.org/abs/2504.10415) | [Note](papers/%5BLLM%20SR%20Benchmarks%5D-%5BICML%5D-%5B2025%5D-%5BLLM-SRBench-A-New-Benchmark-for-Scientific-Equation-Discovery-with-Large-Language-Models%5D.md) | [Code](https://huggingface.co/datasets/nnheui/llm-srbench) |
| 2025 | ICLR | NewtonBench-Benchmarking-Generalizable-Scientific-Law-Discovery-in-LLM-Agents | [Paper](https://doi.org/10.48550/arXiv.2510.07172) | [Note](papers/%5BLLM%20SR%20Benchmarks%5D-%5BICLR%5D-%5B2025%5D-%5BNewtonBench-Benchmarking-Generalizable-Scientific-Law-Discovery-in-LLM-Agents%5D.md) | [Code](https://github.com/HKUST-KnowComp/NewtonBench) |
| - | - | - | - | - | - |

---

## LLM SR Applications

| Year | Venue / Journal | Paper | Link | Note | Code |
| --- | --- | --- | --- | --- | --- |
| 2026 | NeurIPS | AutoSciDACT-Automated-Scientific-Discovery-through-Contrastive-Embedding-and-Hypothesis-Testing | [Paper](https://doi.org/10.48550/arXiv.2510.21935) | [Note](papers/%5BLLM%20SR%20Applications%5D-%5BNeurIPS%5D-%5B2026%5D-%5BAutoSciDACT-Automated-Scientific-Discovery-through-Contrastive-Embedding-and-Hypothesis-Testing%5D.md) | [Code](https://github.com/) |
| 2025 | Nat-Comput-Sci | Discovering-Network-Dynamics-with-Neural-Symbolic-Regression | [Paper](https://doi.org/10.1038/s43588-025-00893-8) | [Note](papers/%5BLLM%20SR%20Applications%5D-%5BNat-Comput-Sci%5D-%5B2025%5D-%5BDiscovering-Network-Dynamics-with-Neural-Symbolic-Regression%5D.md) | [Code](https://github.com/tsinghua-fib-lab/ND2) |
| 2024 | arXiv | Combining-Neural-Networks-and-Symbolic-Regression-for-Analytical-Lyapunov-Function-Discovery | [Paper](https://doi.org/10.48550/arXiv.2406.15675) | [Note](papers/%5BLLM%20SR%20Applications%5D-%5BarXiv%5D-%5B2024%5D-%5BCombining-Neural-Networks-and-Symbolic-Regression-for-Analytical-Lyapunov-Function-Discovery%5D.md) | [Code](https://github.com/HaohanZou/CoNSAL) |
| - | - | - | - | - | - |

---

## LLM Search and Priors

| Year | Venue / Journal | Paper | Link | Note | Code |
| --- | --- | --- | --- | --- | --- |
| 2026 | AAAI | CoEvo-Continual-Evolution-of-Symbolic-Solutions-Using-Large-Language-Models | [Paper](http://arxiv.org/abs/2412.18890) | [Note](papers/%5BLLM%20Search%20and%20Priors%5D-%5BAAAI%5D-%5B2026%5D-%5BCoEvo-Continual-Evolution-of-Symbolic-Solutions-Using-Large-Language-Models%5D.md) | [Code](https://github.com/pgg3/CoEvo) |
| - | - | - | - | - | - |

---

## Repository Structure

```text
review-for-symbolic-regression/
|-- images/             # Figures used by paper notes
|-- papers/             # English paper notes
|-- Example.md          # Paper note template
|-- README.md           # English index
```
