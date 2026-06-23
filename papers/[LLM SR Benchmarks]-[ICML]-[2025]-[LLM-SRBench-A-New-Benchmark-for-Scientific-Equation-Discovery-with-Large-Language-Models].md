# [LLM-Based Symbolic Regression Benchmark] - [ICML] - [2025] - [LLM-SRBench: A New Benchmark for Scientific Equation Discovery with Large Language Models]

*Paper download link: [http://arxiv.org/abs/2504.10415](http://arxiv.org/abs/2504.10415)

*Code open source: [https://huggingface.co/datasets/nnheui/llm-srbench](https://huggingface.co/datasets/nnheui/llm-srbench)

## One-sentence Summary

> LLM-SRBench is a scientific equation discovery benchmark containing 239 problems. Through two types of problems, LSR-Transform (mathematically transforming known equations) and LSR-Synth (synthesizing new equations), it evaluates whether LLMs truly possess data-driven scientific discovery capabilities, rather than relying on memorization shortcuts.

## One-sentence Summary of Innovation

> It proposes the first memorization-resistant benchmark for scientific equation discovery, designs an LLM-as-a-Judge symbolic equivalence evaluation method, and reveals that the best current LLM methods achieve only approximately 31% symbolic accuracy, indicating a performance ceiling.

## Example Illustrating the Innovation

> Traditional benchmarks (e.g., Feynman equations) contain classic textbook formulas that LLMs can "recite" via pre-training memorization. In LLM-SRBench, LSR-Transform converts "Energy = ½mv²" into "v = √(2E/m)", forcing LLMs to engage in data-driven reasoning when faced with unfamiliar mathematical forms, rather than recalling training data.

## Framework Diagram

> ![framework](../images/llm-sr-bench.png)

## Challenges and Limitations of Existing Work

> - **Challenge**: How to scientifically and rigorously evaluate LLM-based scientific equation discovery methods? Existing benchmarks contain common equations that LLMs may have memorized, leading to inflated performance evaluations.
> - **Limitations of Existing Work**: Existing benchmarks like SRBench have high overlap with training corpora, making it impossible to distinguish "memorization ability" from "discovery ability"; they lack systematic anti-memorization design.

## Most Impressive Point

> Using GPT-4o as a symbolic equivalence judge (LLM-as-a-Judge), and validating its agreement with human experts at 94.6% through human evaluation, is an ingenious practice of "using AI to evaluate AI."

## Inspiration for Us

> 1. **Constructing Adversarial Benchmarks**: "Transform" or "synthesize" existing datasets to build test sets that truly test a model's understanding and reasoning capabilities.
> 2. **Multi-dimensional Evaluation**: Distinguish between data fidelity and symbolic accuracy, incorporate OOD generalization tests, and build a more comprehensive evaluation metric system.
> 3. **Lightweight Evaluator**: Use smaller, fine-tuned models instead of GPT-4o for equivalence evaluation to reduce evaluation costs.

## Ease of Idea Conception

> Moderate. The design concept of memorization-resistant benchmarks has precedents in NLP (e.g., GSM-Symbolic), but applying it to scientific equation discovery and designing two types of adversarial problems, LSR-Transform and LSR-Synth, requires a deep understanding of the symbolic regression task.

## Novelty

> Yes. It is the first to systematically propose a memorization-resistant benchmark for scientific equation discovery, providing a standardized test platform for evaluating the true discovery capabilities of LLMs.

## Relevance to Current Hot Topics

> Yes. LLM evaluation, symbolic regression, and scientific discovery are all current research hotspots; this work also provides a benchmark and reference framework for subsequent research.

## Other Points to Add (Optional)

> - The novelty of synthesized terms in LSR-Synth relies on GPT-4o self-evaluation, which may pose a risk of circular reasoning.
> - The physical meaning of some LSR-Transform mathematical transformations is not sufficiently clear.
> - Stronger closed-source models like GPT-4, Claude-3.5, and Gemini-1.5 were not tested.

## Connections to Other Papers (Optional)

> - **SRBench (La Cava et al., 2021)**: The existing standard benchmark; this paper is an improved version.
> - **GSM-Symbolic (Mirzadeh et al., 2024)**: A study on the fragility of LLM reasoning with unfamiliar representations, providing theoretical support for the LSR-Transform design.
> - **LLM-SR (Shojaee et al., 2024b)**: One of the methods evaluated in this paper.

## Remaining Limitations (Future Work)

> - Some transformations in LSR-Transform lack clear physical meaning and require domain expert screening.
> - High evaluation cost: Relies on GPT-4o for symbolic evaluation.
> - Statistical significance tests (mean ± standard deviation over multiple runs) were not performed.
> - Can be extended to more complex equation types such as partial differential equations and stochastic differential equations.
