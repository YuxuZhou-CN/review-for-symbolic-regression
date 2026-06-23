# [LLM-Based Symbolic Regression Benchmark] - [ICML] - [2025] - [LLM-SRBench: A New Benchmark for Scientific Equation Discovery with Large Language Models]

*Paper download link: [https://doi.org/10.48550/arXiv.2504.10415](https://doi.org/10.48550/arXiv.2504.10415)*

*Code open-source: [https://github.com/deep-symbolic-mathematics/llm-srbench](https://github.com/deep-symbolic-mathematics/llm-srbench)*

## One-Sentence Summary
> This paper proposes LLM-SRBench, a benchmark containing 239 challenging problems specifically designed to evaluate LLM-based scientific equation discovery methods, aiming to prevent LLMs from achieving falsely high performance by memorizing known equations.

## One-Sentence Summary of Innovation
> This work constructs the first comprehensive benchmark for evaluating LLMs' scientific equation discovery capabilities by designing two dataset categories, LSR-Transform (transforming mathematical representations of known equations) and LSR-Synth (synthesizing novel discovery-driven problems), and reveals that the performance ceiling of current methods is only 31.5%.

## Example Illustrating the Innovation
> Taking LSR-Transform as an example, its innovation lies in transforming classical physics equations from the Feynman benchmark (e.g., the energy storage equation E_n = 1/4 * m * x^2 * (ω^2 + ω_0^2)) into uncommon mathematical forms via symbolic transformation (e.g., solving for mass m = 4E_n / (x^2 * (ω^2 + ω_0^2)) as the new target variable).
>
> This transformation alters the input-output mapping, requiring the LLM to discover the equation based on data-driven reasoning rather than relying on memorizing common textbook forms. For instance, in an oscillatory system problem, the original task of predicting energy E_n is transformed into predicting mass m. Although the physical context remains the same, the mathematical representation differs, effectively testing the LLM's genuine discovery ability beyond memorization.
>
> The design motivation stems from research on the fragility of LLM reasoning, where LLMs often perform poorly on unfamiliar representations of familiar problems. By systematically generating 111 such transformed problems, the benchmark forces methods to demonstrate verification capabilities under non-trivial data transformations, rather than simply reciting known equations.

## Framework Diagram
> ![framework](../images/LLM-SRBench.png)

**Framework Workflow Description**:

1. Problem Definition and Data Preparation: Given a scientific background description, variable definitions, and a numerical dataset, define a data-driven scientific equation discovery task, aiming to derive a highly accurate and scientifically plausible mathematical relationship hypothesis.
2. Hypothesis Generation and Iterative Optimization: The LLM acts as an optimizer, leveraging its embedded scientific knowledge and observational data to iteratively propose and refine equation hypotheses, simulating the search and improvement process of a human scientist.
3. Multi-Dimensional Evaluation: Using data fidelity metrics (e.g., Accτ and NMSE) and symbolic accuracy (model-based evaluation using GPT-4o), comprehensively evaluate the quality of discovered equations on both in-distribution and out-of-distribution data.
4. Benchmark Dataset Construction: Through two pipelines, LSR-Transform (transforming Feynman equation representations) and LSR-Synth (synthesizing novel terms combined with known terms), generate 239 problems spanning chemistry, biology, physics, and materials science.

## Challenges and Limitations of Existing Work
> 1) Existing benchmarks are susceptible to LLM memorization, leading to distorted evaluations: Current scientific equation discovery benchmarks (e.g., SRBench and SRSD) are primarily based on known physics equations from textbooks (e.g., Feynman equations). This allows LLMs to "solve" problems by simply reciting variable names and problem descriptions, rather than engaging in genuine data-driven discovery. Figure 1 of the paper shows that on Feynman problems, the numerical error curve of LLMs drops sharply within the first few iterations with low symbolic error, indicating memorization rather than gradual discovery. This memorization leads to inflated performance metrics that do not reflect true discovery ability.
>
> 2) Previous anti-memorization efforts are limited in scale and diversity: To mitigate the memorization problem, prior work (e.g., Shojaee et al. 2024b and Ma et al. 2024) introduced a small number of hand-crafted custom problems by modifying known physical models. However, these problem sets are small in scale (only 5) and limited in diversity, insufficient as a comprehensive evaluation framework for emerging LLM methods. The lack of a systematic, large-scale benchmark hinders standardized evaluation and methodological innovation in this field.
>
> 3) Traditional GP methods face computational and knowledge integration bottlenecks: Standard equation discovery methods primarily rely on genetic programming and evolutionary algorithms. These methods face computational explosion challenges due to the NP-hard nature of the problem and are often purely data-driven, making it difficult to leverage domain knowledge to guide hypothesis formation like human scientists. Although LLMs offer a new paradigm for incorporating scientific priors, how to build a benchmark that can effectively evaluate genuine discovery capabilities based on them remains an open problem.

## Key Points of the Method Section
> The core method of this paper is the construction of the LLM-SRBench benchmark, whose design revolves around two main dataset categories: LSR-Transform and LSR-Synth, aimed at systematically evaluating LLM-based scientific equation discovery methods, preventing memorization, and testing genuine reasoning ability.
>
> 1) LSR-Transform: Challenges memorization dependence by transforming the mathematical representation of known equations. This category is based on 100 physics equations from the Feynman benchmark and generates 111 transformed problems through a seven-step pipeline. Key steps include: equation collection, pivot variable selection, feature-target transformation, symbolic transformation using SymPy to solve for the new output variable, solvability check, dataset refinement to ensure data points are valid within the new equation's domain, and problem description rephrasing using GPT-4o. For example, the energy storage equation E_n = 1/4 * m * x^2 * (ω^2 + ω_0^2) is transformed into a new form with mass m as the target. The design constrains the complexity of the transformed equations (number of expression tree nodes) to be consistent with the distribution of the original Feynman dataset, focusing on semantic discovery rather than syntactic complexity. The goal is not to discover new equations, but to evaluate whether LLM systems can verify discoveries from non-trivial data-driven transformations.
>
> 2) LSR-Synth: Tests data-driven reasoning by synthesizing novel discovery-driven problems. This category extends the hand-crafted design of Shojaee et al. 2024b, systematically generating 128 problems across chemistry, biology, physics, and materials science. The pipeline includes: selecting scientific problems, generating known terms and synthetic terms using an LLM, solvability check (verifying expression feasibility with a numerical solver), novelty check (evaluating the novelty of synthetic terms in context using GPT-4o), data point generation, and expert validation. For example, in chemical reaction kinetics, known terms might include first-order or second-order kinetic terms, while synthetic terms could represent non-linear higher-order saturation effects. By combining known and synthetic terms, LLMs are challenged to demonstrate discovery ability in unobserved contexts while leveraging their knowledge.
>
> 3) Evaluation Strategy: Addressing the challenges of the openness of LLM methods and the diversity of hypothesis representations, the benchmark adopts a dual-perspective evaluation. Data fidelity uses Accτ and NMSE metrics to measure equation fit and generalization on both in-distribution and out-of-distribution data. Symbolic accuracy employs a GPT-4o-based model evaluation strategy, assessing mathematical equivalence by comparing the symbolic form of the predicted hypothesis with the ground truth equation (removing parameters and constants). This method achieves a 94.6% agreement rate with human validation, overcoming the issue of traditional symbolic regression recovery rates being overly sensitive to exact matches.

## Most Impressive Point
> The most impressive point is the benchmark's dual design of LSR-Transform and LSR-Synth, which systematically addresses the evaluation distortion caused by LLM memorization in scientific equation discovery. LSR-Transform cleverly converts familiar problems into unfamiliar mathematical representations, forcing methods to rely on data reasoning rather than memorization; LSR-Synth synthesizes novel yet plausible terms to test genuine discovery ability. This design is not only large in scale (239 problems) but also spans multiple scientific domains, providing a solid evaluation foundation for future research.

## Inspiration for Us
> The inspiration for us is that the design of evaluation benchmarks needs to closely integrate method characteristics (e.g., LLMs' memorization tendency) to prevent evaluation bias. When constructing similar benchmarks, one should consider transforming problem representations or introducing synthetic novelty to test core capabilities, rather than relying on known patterns. Additionally, evaluation metrics need to adapt to open-ended tasks, such as using LLMs for symbolic equivalence evaluation to handle diverse hypothesis representations.

## Ease of Idea Generation
> The idea is moderately difficult. While anti-memorization is a common challenge in LLM evaluation, systematically applying it to scientific equation discovery benchmarks and constructing large-scale datasets through transforming mathematical representations and synthesizing novel terms requires deep domain insight and engineering implementation, and is not obvious.

## Degree of Novelty
> It has high novelty. This is the first comprehensive benchmark specifically designed for LLM-based scientific equation discovery methods. Through innovative dataset categories and evaluation strategies, it fills the gap in existing benchmarks regarding anti-memorization and genuine discovery capability evaluation, potentially driving standardized research in this field.

## Relevance to Current Hot Topics
> It is a hot topic. LLM-based scientific discovery is a popular direction at the intersection of AI and science, with equation discovery as a sub-task receiving significant attention. This benchmark directly responds to the urgent need for evaluating LLMs' genuine reasoning abilities, aligning with the development trend of the field.

## Other Points to Add (Optional)
> 1) The benchmark covers four scientific domains (36 chemistry, 24 biology, 43 physics, 25 materials science problems), enhancing diversity and representativeness, which helps evaluate the cross-domain generalization ability of methods.
> 2) Experiments used both open-source and closed-source LLM backbones (e.g., Llama-3.1-8B, GPT-4o-mini) and compared multiple advanced methods (e.g., LLM-SR, LaSR, SGA), providing a comprehensive performance analysis.
> 3) The benchmark makes its website and code publicly available, promoting reproducibility and follow-up research, although the metadata does not provide the code URL, the main text mentions the GitHub repository.

## Connections to Other Papers (Optional)
> It is related to existing equation discovery benchmarks like SRBench (La Cava et al. 2021) and SRSD (Matsubara et al. 2022), but points out their reliance on known equations makes them susceptible to LLM memorization. It directly builds upon the preliminary anti-memorization work of Shojaee et al. 2024b and Ma et al. 2024, but significantly expands the scale and systematic nature.

## Remaining Limitations (Future Work)
> 1) The benchmark is primarily based on Feynman equation transformations and synthetic problems, which may not cover all scientific discovery scenarios, such as more complex or real-world data. Future work could incorporate more diverse problem sources.
> 2) The evaluation relies on GPT-4o for symbolic accuracy assessment. Although validated by humans, it may still introduce model bias; future work could explore more robust evaluation protocols or multi-evaluator consensus.
> 3) The current performance ceiling of methods is relatively low (approximately 31.5%), indicating that the equation discovery task itself is highly challenging. Future work could focus on developing more efficient LLM methods or combining them with traditional symbolic regression techniques to improve discovery ability.
