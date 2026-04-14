# [传统的符号回归]-[ACM CSUR]-[2025]-[Recent Advances in Symbolic Regression]

*论文下载地址：[https://doi.org/10.1145/3735634](https://doi.org/10.1145/3735634)*

*代码是否开源：[综述论文，无统一官方代码](https://github.com/)*

## 一句话总结内容
> 这篇论文系统综述了符号回归的近期进展，从问题定义、benchmark 数据集和评估指标出发，将现有方法归纳为 deterministic methods、GP-based methods 和 NN-based methods 三大类，并进一步总结了先进方法、应用场景、软件工具和未来研究方向。

## 一句话总结创新贡献
> 文章的主要贡献在于构建了一套较完整的符号回归方法框架：不仅整理了常用数据集和评价体系，还系统梳理了三大类主流方法及其代表性工作、技术特点、适用场景和局限性。

## 举一个例子说明这篇文章的创新点
> 本文的创新点体现在对符号回归方法的系统性分类框架上。例如，作者没有沿用传统的时间线或技术细节分类，而是根据表达式搜索与生成的核心机制，将方法划分为确定性方法、基于遗传编程（GP）的方法和基于神经网络（NN）的方法三大类。这种分类方式突出了不同范式的根本区别：确定性方法依赖规则和枚举进行系统搜索，GP方法利用随机符号搜索和进化机制，而NN方法则整合了结构学习与基于梯度的参数优化。这种分类不仅清晰反映了技术路线的演进（从规则驱动到数据驱动），还为读者理解各类方法的适用场景和局限提供了结构化视角。例如，在讨论GP方法时，综述进一步细分为染色体表示、增强进化和适应度评估等核心要素的创新，以及语义驱动、知识驱动等利用额外信息的策略，这种多层次梳理帮助读者快速把握GP领域的关键进展与挑战。

## 框架图
> ![framework](../images/recent_advances_in_SR.png)

**框架工作流描述**：

1. **背景部分**：介绍 SR 的问题定义、benchmark 数据集和 evaluation metrics，为后续方法讨论建立统一语境

2. **方法部分**：将 SR 方法分为 deterministic methods、GP-based methods 和 NN-based methods 三大类，并逐类梳理代表性算法、技术特点、适用场景和局限

3. **方法深化部分**：在三大类之下进一步细分子方向，例如 deterministic methods 下的 brute-force search、mathematical programming、FFX；GP-based methods 下的 chromosome representation、semantic-based approaches、knowledge-driven approaches；NN-based methods 下的 DRL、Transformer、Equation Learners、Neuro-GP integration 等

4. **扩展部分**：总结 advanced methods、典型应用场景以及常用软件工具，形成较完整的 SR 方法与实践地图

5. **未来方向部分**：最后概括 SR 在高维、可解释性、计算效率、并行化和与现代 AI 结合方面的潜在发展方向

## 本文挑战及已有工作不足
> 作者指出，尽管 SR 近年发展很快，但现有文献整体较为分散，缺少一篇能够同时覆盖“问题定义—benchmark—评价指标—方法分类—工具—应用—未来方向”的完整综述。已有综述往往偏向某一视角，例如只强调物理应用、只讨论 GP，或者只关注某些具体技术路线，因此难以帮助读者建立全局性的 SR 知识框架。

## SR方法部分重点整理
> 本文最核心的内容是对 SR 方法进行了系统梳理。作者将 SR 方法分为三大类：**deterministic methods、GP-based methods、NN-based methods**。这种分类方式的核心不在于时间先后，而在于表达式搜索与生成机制的不同。

> **1. Deterministic Methods**  
> 这类方法强调基于规则、枚举或数学规划进行系统搜索，优点是过程稳定、约束明确、便于分析，缺点是计算复杂度较高，容易受到搜索空间爆炸的限制。作者进一步将 deterministic methods 分为三类：  
> - **Brute-force Search**：通过穷举或近似穷举表达式空间搜索最优模型。代表思路包括 Priority Grammar Enumeration、AI Feynman 中的暴力枚举子表达式，以及基于固定长度表达式与 grammar 约束的系统搜索。这类方法逻辑直接，但在高维和复杂表达式场景下成本迅速增加。  
> - **Mathematical Programming**：利用 mixed-integer programming、MINLP 等数学规划框架，将表达式搜索写成显式优化问题。其优点是形式严格、容易融入显式约束，缺点是求解代价高，扩展性受限。  
> - **Fast Function Extraction (FFX)**：代表一类更强调效率与可扩展性的确定性方法，通常结合 elastic-net regression、稀疏优化和特征构造，目标是在速度、简洁性和拟合能力之间取得平衡。  
> 总体来看，deterministic methods 的优势在于全局性、稳定性和数学可解释性，劣势在于高维时计算代价高、对问题结构依赖强。

> **2. GP-based Methods**  
> 这是 SR 的经典主线。其核心思想是把表达式看作可进化个体，通过选择、交叉、变异和适应度评估，在表达式空间中进行启发式搜索。作者指出，GP-based methods 的研究主要集中在三个方面：  
> - **Basic Elements Innovation**：即对 GP 的基本组成部分进行改进，包括 chromosome representation、genetic operators 和 fitness evaluation 等。文中讨论了 tree-based、linear、graph-based、grammar-based 四类染色体表示方式，并分析了它们在表达能力、冗余控制和复杂任务适配上的差异。  
> - **Information-driven Strategies**：即利用额外信息辅助搜索，代表方向包括 semantic-based approaches 和 knowledge-driven approaches。前者利用语义信息来保持种群多样性、改进 crossover/mutation 或直接在语义空间中搜索；后者利用先验知识、物理约束、单调性、对称性、迁移学习和 surrogate model 等提高搜索效率与解的质量。  
> - **Emerging Research Directions**：包括 interpretability improvement 与 parallel and distributed GP。前者关注如何让 GP 生成的表达式更简洁、更符合维度一致性，并借助 feature importance 和 visualization 提高可理解性；后者关注如何通过 GPU、并行化、分布式框架提升 GP 在大规模问题中的可用性。  
> 总体来看，GP-based methods 表达能力强、适用范围广、可解释性天然较好，但容易过拟合，超参数较敏感，在高维问题上受到搜索空间和计算复杂度的限制。

> **3. NN-based Methods**  
> 这是近年来 SR 中增长较快的一条路线。与 deterministic methods 和 GP-based methods 不同，这类方法不再主要依赖显式规则搜索或演化算子，而是通过神经网络学习表达式生成过程、结构偏好或参数优化机制。文中主要将 NN-based methods 分为几类：  
> - **Deep Reinforcement Learning (DRL)**：把表达式生成看作 sequential decision process，状态通常表示当前部分表达式或数据表示，动作对应采样算子、变量或 token，reward 由拟合误差或其他目标构成。代表工作如 DSR、uDSR 以及 grammar-guided SR 等。这类方法的优点是能够学习搜索策略，缺点是 reward 设计较敏感，自由参数处理和训练稳定性仍然是难点。  
> - **Transformers**：把表达式建模为 token sequence，利用 encoder-decoder 或预训练生成模型完成 expression generation。文中指出，这类方法通常结合 beam search、BFGS 常数优化、Monte Carlo search 或结构先验来提高生成质量。相比 RL-based 方法，Transformer 类方法在大规模预训练和推理效率方面更有优势，但表达式有效性、结构约束和泛化能力仍然需要额外设计。  
> - **Equation Learners (EQL)**：通过将加、减、乘、除、sin、cos 等符号操作嵌入神经网络激活函数或模块结构中，使网络在训练后能够直接读出解析表达式。文中提到的相关扩展包括 EQL÷、OccamNet、MathONet、DeepSymNet、eEQL 等。这类方法的优势是训练过程可微、便于与梯度优化结合，但表达空间通常受到网络结构和预定义算子集合的限制。  
> - **Neuro-GP Integration / Other NN Models**：此外，文章还提到将神经网络与 GP 结合的混合方法，例如利用神经模型提供初始化、引导搜索，或与演化算法联合优化；同时也讨论了其他神经网络模型在 SR 中的应用潜力。  
> 总体来看，NN-based methods 更灵活，也更容易与现代 AI 框架结合，在高维建模、预训练和复杂模式表示方面具有优势；但在表达式可解释性保持、稳定 recovery、结构有效性和外推能力方面，仍然存在较多挑战。

## 印象最深刻的点
> 这篇论文最值得注意的地方在于，它不是简单罗列方法名称，而是把 SR 方法的发展逻辑梳理得较为清楚：从 deterministic methods 的规则搜索，到 GP-based methods 的演化搜索，再到 NN-based methods 中利用可学习模型进行表达式生成，体现了 SR 领域从启发式搜索向现代数据驱动方法逐渐扩展的过程。

## 是否有开创性
> 这篇论文的贡献主要体现在综述组织和方法谱系梳理上，而不是提出新的 SR 算法。它更像是一篇“领域地图型”综述，为读者系统理解当前 SR 方法框架提供了较完整的参考。

## 是否属于热点
> 该论文本身属于综述型工作，但所讨论的 SR 方向近年来持续升温，尤其是在 interpretable AI、scientific discovery 和 neural-symbolic methods 交叉背景下，相关研究热度较高。论文中也通过文献发表量和引用量趋势图说明了这一点。

## 其他需要补充的点（可选）
> 1. 文中将 benchmark 数据集分为 classic、physical、implicit、ODE、synthetic/real-world 等类型，并列出其适用性与局限性  
> 2. 文中把评估指标归纳为 accuracy、interpretability 和 cost 三大类，而不仅仅是拟合误差  
> 3. 文章还总结了 advanced methods、应用场景和软件工具，因此既可以作为入门综述，也可以作为方法地图式参考

## 与其他论文的关联（可选）
> - 与 **Interpretable Scientific Discovery with Symbolic Regression: A Review** 相比，这篇覆盖面更广，更偏向“SR 全景图”  
> - 与 **Interpretability in Symbolic Regression: A Benchmark of Explanatory Methods Using the Feynman Data Set** 不同，那篇更偏 interpretability benchmark，这篇更偏方法谱系综述  
> - 如果后续要单独写 LLM for SR、physics-informed SR 或 concept-library 方向，这篇可以作为总述性背景论文，用于交代整个 SR 领域的基本结构

## 还有哪些不足的地方（未来工作）
> 1. 作为 2025 年的综述，它对后续更活跃的 LLM-based SR、agent-based equation discovery 等方向覆盖有限  
> 2. 虽然分类清晰，但对某些具体算法的技术细节展开仍然有限，更适合做全景式参考，而不是逐篇精读的替代  
> 3. 它更多解决“如何系统理解已有 SR 方法”，而不是提出新的统一理论框架