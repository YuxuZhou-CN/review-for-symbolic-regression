---
id: llm-srbench
title: 'LLM-SRBench: A New Benchmark for Scientific Equation Discovery with Large Language Models'
authors:
- Parshin Shojaee
- Ngoc-Hieu Nguyen
- Kazem Meidani
- Amir Barati Farimani
- Khoa D Doan
- Chandan K. Reddy
publication_year: 2025
venue: ICML
status: conference
paper_type: benchmark
primary_category: evaluation
tags:
- benchmark
- symbolic-recovery
llm_roles:
- evaluated-system
- judge
arxiv: '2504.10415'
preprint_year: 2025
revised: '2025-06-07'
doi: null
paper_url: https://proceedings.mlr.press/v267/shojaee25a.html
code_url: https://github.com/deep-symbolic-mathematics/llm-srbench
dataset_url: https://huggingface.co/datasets/nnheui/llm-srbench
---

# LLM-SRBench: A New Benchmark for Scientific Equation Discovery with Large Language Models

## Scope and construction

LLM-SRBench evaluates equation discovery with language models. Its 239 problems comprise **111 LSR-Transform** tasks derived from familiar Feynman equations and **128 LSR-Synth** tasks combining scientific templates with additional terms across chemistry, biology, physics and materials science. Transformations change the prediction target; they reduce opportunities for verbatim recall but cannot exclude training contamination.

![llm-srbench — LLM-SRBench](../images/LLM-SRBench.png)

[Alternate capture of the same figure](../images/llm-sr-bench.png)

*Source: [paper](https://proceedings.mlr.press/v267/shojaee25a.html), Figure 3.*

## Illustrative transformations

These algebraic examples explain the protocol; they are not independent benchmark results.

- From $E=mv^2/2$, infer speed $v=\sqrt{2E/m}$ for $m>0$ and $E\geq0$. Signed velocity would require a branch choice.
- From $E_n=mx^2(\omega^2+\omega_0^2)/4$, infer $m=4E_n/[x^2(\omega^2+\omega_0^2)]$ only where the denominator is nonzero. A valid inversion need not define an informative physical experiment.

## Evaluation and results

The [ICML paper](https://proceedings.mlr.press/v267/shojaee25a.html) distinguishes symbolic accuracy (SA), thresholded numerical accuracy and normalized mean squared error (NMSE). Appendix C specifies 1,000 LLM calls per problem for the compared discovery frameworks. Equal call counts need not imply equal token, execution or optimization costs.

- **Table 1:** [LLM-SR](llm-sr.md) with GPT-4o-mini achieved 31.53% SA on **LSR-Transform**, versus 30.63% with Llama-3.1-8B-Instruct. The often quoted 31.5% is the best observed score in that comparison, not a theoretical ceiling or an aggregate over 239 problems. LSR-Synth is broken down by domain.
- **Appendix B, Figure 11:** GPT-4o judges symbolic equivalence. The authors report 94.6% agreement with human evaluators on 130 sampled problems. This is agreement, not the judge's accuracy against a formal oracle. The generator and judge must be distinguished.
- **Figures 5–6:** In-domain and out-of-domain errors measure prediction on sampled points. Numerical success and judge agreement do not prove equality over a domain.

## Research notes and open questions

Unlike a generic fitting benchmark such as SRBench, this design probes sensitivity to problem reformulation. Inspect generated terms for physical plausibility and audit evaluator dependence separately. For close calls, record domain restrictions and compare the judge with symbolic checks and independent human assessments. Evaluation cost and limited coverage of noisy experimental data matter when transferring the protocol.
