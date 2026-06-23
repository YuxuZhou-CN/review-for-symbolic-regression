# [Large Model-Based Symbolic Regression Benchmark] - [ICLR] - [2025] - [NewtonBench: Benchmarking Generalizable Scientific Law Discovery in LLM Agents]

*Paper download link: [https://doi.org/10.48550/arXiv.2510.07172](https://doi.org/10.48550/arXiv.2510.07172)*

*Code open-source link: [https://github.com/HKUST-KnowComp/NewtonBench](https://github.com/HKUST-KnowComp/NewtonBench)*

## Summary in One Sentence
> This paper proposes NewtonBench, a benchmark comprising 324 tasks for evaluating the ability of LLM agents to discover generalizable scientific laws in interactive complex model systems. Its design addresses the trade-off dilemma among scientific relevance, scalability, and memorization resistance in existing benchmarks through counterfactual law shifts.

## Summary of Innovation and Contribution in One Sentence
> The main contribution of this paper is the introduction of counterfactual law shifts and an interactive model discovery framework, creating a scalable, scientifically relevant, and memorization-resistant benchmark. This elevates the evaluation of scientific law discovery from static function fitting to active exploration of complex systems for the first time.

## An Example Illustrating the Innovation of This Paper
> A key innovation of this paper is the counterfactual law shift technique. For example, starting from Newton's law of universal gravitation F = G * m1 * m2 / r^2, by applying mutation operations to its expression tree, a new law such as F = (8e-8 * m1 * m2) / (r^3) can be generated. This mutation might change operators (e.g., changing the exponent from 2 to 3) or adjust numerical constants.
>
> To maintain physical consistency, when a mutation breaks dimensional homogeneity, the system adjusts the units of embedded physical constants (e.g., G) to compensate. This method generates a large number of problems that are conceptually based on real principles but physically novel, preventing agents from solving them by memorizing known laws and forcing them to reason from first principles. This simultaneously achieves scalability, scientific relevance, and memorization resistance, resolving the methodological trilemma of traditional benchmarks.

## Framework Diagram
> ![framework](../images/NewtonBench.png)

**Framework Workflow Description**:

1. Physical Law Curation: Collect foundational seed laws from 12 physics domains, then apply counterfactual law shifts by mutating operators or constants in the expression tree to generate novel variants. Define three difficulty levels (Easy, Medium, Hard) based on the number of mutations.
2. Task Instantiation: Instantiate each shifted law in three model systems: Pure Equation (target law only), Simple System (target law embedded with a few auxiliary equations), and Complex System (target law embedded with more auxiliary equations and confounding variables), generating a total of 324 tasks.
3. Interactive Exploration: The agent actively designs experiments using the <run_experiment> tool, specifying model input variables (e.g., mass, distance), receiving outputs from a virtual environment, and interactively probing the system to collect data for inferring the hidden target law.
4. Computational Assistance: In an optional code-assisted setting, the agent can use the <python> tool to execute Python code for numerical computation, regression, or hypothesis testing, shifting the evaluation focus from computational ability to scientific discovery capability.
5. Performance Evaluation: Use two metrics to evaluate the correctness and data fit of the law discovered by the agent: Symbolic Accuracy (checking equation structural equivalence via an LLM-as-a-judge) and RMSLE (evaluating predictive fidelity).

## Challenges Addressed and Limitations of Existing Work
> 1) Methodological Trilemma: Existing benchmarks face a forced trade-off among scientific relevance, scalability, and memorization resistance. For example, the Out-of-Distribution Law paradigm uses complex, less-known principles to ensure relevance and memorization resistance, but scarcity makes it hard to scale; the Transformed Law paradigm offers scalability by rewriting known principles but is susceptible to memorization, as models might recall the original law rather than reason from data; the Synthetic Law paradigm achieves maximum scalability and is inherently memorization-resistant but lacks alignment with real-world phenomena, sacrificing scientific relevance.
>
> 2) Limitations of Static Function Discovery: Existing benchmarks frame scientific discovery as a static function discovery problem, i.e., simply fitting mathematical formulas to variables in tabular datasets. This starkly contrasts with the real scientific process, which relies on interactive exploration of complex model systems (e.g., J.J. Thomson inferring the e/m ratio through cathode ray manipulation). This static framework fails to capture the essence of scientific discovery, leading to less realistic evaluations.
>
> 3) Single Evaluation Dimension: Previous work often lacks fine-grained control over task difficulty, preventing systematic analysis of model collapse points in complex environments. For instance, they might focus only on the complexity of the equation itself, ignoring the extrinsic complexity of the experimental system, thus limiting a deep understanding of the boundaries of LLM scientific reasoning capabilities.

## Key Points of the Method Section
> The core of the NewtonBench method revolves around two design principles: counterfactual law shifts and interactive model discovery, addressing the limitations of existing benchmarks.
>
> 1) Counterfactual Law Shift: This method generates novel problems by systematically altering the mathematical structure of classical physical laws. Operationally, this involves mutation operations on the expression tree of the law. These mutations can change mathematical operators (e.g., addition to multiplication) or the values of numerical constants (e.g., modifying an exponent to change a quadratic relationship to a cubic one). Mutations may break dimensional homogeneity, so this is compensated for by systematically adjusting the units of embedded physical constants to maintain physical coherence. Each target law must contain at least one such constant for compensation. Based on the cumulative number of mutations, three difficulty levels are defined: Easy (1-2 mutations), Medium (1-2 more mutations from an Easy law), and Hard (1-2 more mutations from a Medium law). 108 shifted laws were curated from 12 classical laws, ensuring scientific plausibility.
>
> 2) Interactive Model Discovery Environment: The benchmark elevates evaluation from static function fitting to interactive model discovery. The agent must actively explore a complex model system within a virtual environment. Model M is defined as an ordered sequence of equations, where the target equation f_target is hidden. The agent needs to infer it by designing experiments using the <run_experiment> tool. In Simple and Complex system settings, the target equation is embedded within a larger model containing auxiliary equations and confounding variables. The agent must use the auxiliary equations to decouple confounding variables and discover the target law. This simulates the real scientific process, requiring the agent to perform hypothesis formulation, experimental design, and data synthesis.
>
> 3) Difficulty Control and Evaluation Protocol: The benchmark controls difficulty through two independent dimensions: the intrinsic complexity of the target law (adjusted via counterfactual shifts) and the extrinsic complexity of the experimental system (adjusted via the model system setting). Evaluation uses two metrics: Symbolic Accuracy and RMSLE. Symbolic Accuracy checks the structural equivalence of equations via an LLM-as-a-judge protocol, ignoring physical constant values. This protocol achieves 98.3% agreement with human experts. RMSLE quantifies data fidelity, preferred for its logarithmic scale suitable for physical quantities spanning multiple orders of magnitude. Additionally, the benchmark provides an optional code interpreter tool, allowing the agent to execute Python code to shift the bottleneck from computation to discovery, thereby better isolating scientific reasoning ability.

## Most Impressive Point
> The most impressive point is the ingenious design of the counterfactual law shift. By systematically mutating the expression trees of classical physical laws, it generates a large number of new problems that are both scientifically relevant and resistant to memorization, while maintaining physical consistency (compensating for dimensional breaks by adjusting constant units). This elegantly resolves the trilemma among relevance, scalability, and memorization resistance faced by existing benchmarks.

## Inspiration for Us
> The inspiration for us is that when constructing evaluation benchmarks, we should focus on simulating the complexity and interactivity of the real world, not just static tasks. Furthermore, through techniques like counterfactual shifts, we can create datasets that are both challenging and avoid memorization bias, which is crucial for advancing AI in fields like scientific discovery.

## Ease of Idea Generation
> The idea is moderately difficult. The concepts of counterfactual law shifts and interactive model discovery have a certain novelty, but based on an in-depth analysis of the limitations of existing benchmarks, the logical derivation is relatively straightforward. However, implementing it concretely as an operational benchmark involves details like physical law curation, mutation operation design, and dimensional compensation, requiring interdisciplinary expertise, which increases the execution difficulty.

## Degree of Pioneering
> Highly pioneering. This is the first benchmark to comprehensively shift the evaluation of scientific law discovery from static function fitting to interactive model discovery. It introduces the core innovation of counterfactual law shifts to systematically resolve the methodological trilemma, setting a new standard for evaluating LLMs in the field of scientific discovery.

## Relevance to Current Hot Topics
> Belongs to a current hot topic. The capability of LLMs in scientific discovery and reasoning is a frontier area of AI research. Building reliable and scalable benchmarks to evaluate these capabilities is an urgent need for the community. Therefore, this work closely aligns with research trends and practical demands.

## Other Points to Add (Optional)
> 1) The benchmark contains 324 tasks covering 12 physics domains (e.g., gravity, Coulomb's law, Fourier's law). Each shifted law is instantiated in three model systems, providing a rich set of evaluation scenarios.
>
> 2) Experiments revealed a paradoxical effect: code assistance improves weaker models but leads to performance degradation for stronger models (e.g., GPT-5). This is because these models prematurely shift from exploration to exploitation, over-relying on the tool for local optimization at the expense of discovering the globally correct law.
>
> 3) The benchmark is extremely sensitive to observational noise. Even introducing minimal Gaussian noise of 0.0001 leads to a significant drop in symbolic accuracy (12-16% decrease), highlighting the challenge of robust LLM reasoning in noisy environments.

## Connections to Other Papers (Optional)
> This paper compares with existing benchmarks such as AI Feynman, EmpiricalBench, LLM-SR, EvoSLD, LSR-Transform, LSR-Synth, and PhysSymbol (see Table 1), pointing out their limitations in scientific relevance, scalability, memorization resistance, and task framework, thereby highlighting the innovations of NewtonBench.

## Remaining Limitations (Future Work)
> 1) The benchmark currently focuses primarily on the physics domain. Future work could extend to other scientific disciplines like chemistry and biology to evaluate LLM scientific discovery capabilities in broader fields.
>
> 2) Counterfactual law shifts rely on mutating the expression trees of classical laws, which may not cover all types of scientific principle variations. Future work could explore more complex mutation strategies or incorporate more diverse sources of laws.
>
> 3) While the interactive environment enhances realism, it increases the computational cost and complexity of evaluation. Future work could optimize the experimental protocol or develop more efficient simulation tools to reduce overhead.
>
> 4) The benchmark's sensitivity to noise indicates insufficient LLM reasoning ability under noisy data. Future research could focus on improving model robustness or developing better denoising and error-handling techniques.
