# [传统的符号回归]-[Genetic Programming and Evolvable Machines]-[2022]-[Interpretability in Symbolic Regression: A Benchmark of Explanatory Methods Using the Feynman Data Set]

*论文下载地址：[https://doi.org/10.1007/s10710-022-09435-x](https://doi.org/10.1007/s10710-022-09435-x)*

*代码是否开源：[https://github.com/gAldeia/iirsBenchmark](https://github.com/gAldeia/iirsBenchmark)*

## 一句话总结内容
> 这篇论文从可解释性评测的角度重新审视符号回归，构建了一个基于 Feynman 数据集的 benchmark，用统一框架比较不同回归模型和不同 explanatory methods 的解释质量与稳健性。

## 一句话总结创新贡献
> 文章的核心创新不在于提出新的符号回归算法，而在于提出了一个统一的 explanation benchmark：将两种符号回归方法与多种白盒/黑盒回归模型、多个局部/全局解释器放到同一实验框架中，用系统化指标评估 explanation 的质量、稳定性与鲁棒性。

## 举一个例子说明这篇文章的创新点
> 过去很多工作说“符号回归更可解释”，但通常只是用表达式长度来衡量 interpretability。本文进一步追问：如果不同模型都可以搭配 explanatory methods，那么 SR 的“可解释”到底体现在哪里？于是作者在 100 个有真值物理方程的 Feynman benchmark 上统一比较各种模型与解释器，让“谁更可解释”不再停留在直觉判断，而变成一个可以量化分析的问题。

## 框架图
> ![framework](../images/benchmark-4-explanatory-feyman-data-set.png)

**框架工作流描述**：

1. **基准数据构造**：作者从 Feynman benchmark 中选取已知物理方程生成合成数据，因为真实生成函数已知，所以可以为 explanation evaluation 提供 ground-truth 参照

2. **模型训练阶段**：在同一批数据上训练两类符号回归方法以及多种白盒、灰盒和黑盒回归模型，形成统一比较对象

3. **解释生成阶段**：对每个训练好的模型应用不同 explanatory methods，生成局部或全局的 feature-importance explanations

4. **解释质量评测阶段**：通过 stability、infidelity、Jaccard stability、cosine similarity、NMSE 等指标，系统比较 explanations 的稳健性、方向一致性和与真值的接近程度

5. **综合分析阶段**：比较不同“模型—解释器”组合的表现，分析符号回归在 accuracy 与 interpretability 之间是否取得更好的平衡

## 本文挑战及已有工作不足
> 现有工作虽然普遍认为符号回归比黑盒模型更可解释，但这种判断往往建立在“表达式更短、更像公式”这种相当粗糙的标准上，缺乏统一、严格、可重复的 explanation benchmark。与此同时，已有 explanatory methods 本身也存在不稳定、对输入扰动敏感、不同方法相互矛盾等问题，因此不仅要比较模型，还要比较 explanation 方法本身。

## 印象最深刻的点
> 这篇论文最有意思的地方在于，它没有把“符号回归天生更可解释”当作一个理所当然的结论，而是反过来把它变成一个需要实验验证的问题：如果解释器不同、模型不同、质量指标不同，那么 SR 的 interpretability 到底表现如何？

## 对我们的启发
> 这篇论文对综述写作很有启发。第一，它提醒我们，综述不能只按“谁 recovery 方程更强”来组织，还应该专门拿出一部分讨论 symbolic regression 的 interpretability 与 evaluation。第二，它提供了一种很好的结构：把“模型类型”和“解释器类型”分开，再分析二者组合后的 explanation quality，这种组织方式非常适合写 benchmark / evaluation 相关章节。

## Idea是否好想
> **思路不算特别难想到，但真正做成系统 benchmark 并不容易**：很多人都能意识到“SR 更可解释”“解释器需要评测”，但要把不同模型、不同 explainers、不同 quality metrics 统一到一个可复现框架里，并在大规模物理 benchmark 上系统实验，这一步其实很有门槛。

## 是否有开创性
> **偏 benchmark / evaluation 型的开创性工作**：它不是新的 SR 搜索方法，也不是新的 explanation algorithm，而是在“符号回归的可解释性如何被量化、比较、报告”这个问题上，给出了一个比较完整的评测框架和实验范式。

## 是否属于热点
> **属于 SR 与 XAI 交叉方向的重要工作**：它不像 LLM-SR 那样属于当前最热门的“LLM for equation discovery”，但在 symbolic regression 的 interpretability、explanation benchmarking 和 scientific discovery 可信性讨论中，非常有代表性。

## 其他需要补充的点（可选）
> 1. 作者开源了 iirsBenchmark，用来统一回归模型与 explanatory methods 的接口  
> 2. 除了 100 个 Feynman 问题外，论文还额外分析了 4 个 GP 社区常见 benchmark  
> 3. 结论上，Partial Effects 和 SHAP 表现最稳健，而 Integrated Gradients 在树模型上容易不稳定

## 与其他论文的关联（可选）
> - 与 AI Feynman、Deep Symbolic Regression 这类论文不同：后者更关心“怎么发现公式”，本文更关心“发现之后如何评价解释性”
> - 与后续的 symbolic regression survey 很适合联动：这篇可以作为 interpretability / benchmark 专节中的核心代表文献
> - 如果后面要写“LLM for SR”综述，这篇也可以作为前史背景，说明在引入 LLM 之前，SR 社区已经很关心解释性与评测标准

## 还有哪些不足的地方（未来工作）
> 1. 本文主要聚焦 feature-importance explanation，而 interpretability 本身远不止这一种形式  
> 2. 评测以量化指标为主，没有引入太多 human-centered evaluation 或领域专家视角  
> 3. benchmark 主要围绕 physics/Feynman 场景展开，跨领域泛化仍有限  
> 4. 它更多解决“如何比较 explanation”而不是“如何直接设计 explanation-aware SR 算法”