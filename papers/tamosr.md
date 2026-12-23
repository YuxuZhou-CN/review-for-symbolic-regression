---
id: tamosr
title: 'MOT-SR: Multi-Objective Tool-Augmented Scientific Equation Discovery with Large Language Models'
authors:
- Boxiao Wang
- Runxiang Wang
- Kai Li
- Chongming Li
- Zhiwei Chen
- Yifan Zhang
- Jian Cheng
publication_year: null
venue: arXiv
status: preprint
paper_type: method
primary_category: selection
tags:
- tamosr
- multi-objective-optimization
- tool-use
- pareto-front
llm_roles:
- agent
- generator
arxiv: '2607.29561'
preprint_year: 2026
revised: '2026-12-10'
doi: null
paper_url: https://arxiv.org/abs/2607.29561
code_url: https://github.com/wswbx/KDD2027-MOT-SR
dataset_url: https://github.com/wswbx/KDD2027-MOT-SR/tree/main/data
---

# MOT-SR: Multi-Objective Tool-Augmented Scientific Equation Discovery with Large Language Models

## Versions and scope

We index the [signed manuscript, v2](https://arxiv.org/abs/2607.29561v2) under the stable ID `tamosr`. The earlier [TAMOSR submission](https://openreview.net/forum?id=0L4RWQV8Qa) was titled *LLM-based Symbolic Regression with Tool-Augmented Multi-Objective Optimization*. [Paper Copilot](https://github.com/papercopilot/paperlists/blob/main/iclr/iclr2026.json) records a rejection at ICLR 2026 for that forum ID. Its five listed authors also appear on the seven-author MOT-SR manuscript. The shared algorithm and matching results in Tables 1–2 support treating these as versions of one work.

The [authors](https://github.com/wswbx/KDD2027-MOT-SR#news) report acceptance for an oral presentation at KDD 2027. As of 23 December 2026, we could verify the preprint but not a registered proceedings record. The two decisions concern different submissions. The signed version clarifies the data split and adds an orbital dynamics study.

## Search and selection

Given observations, the method searches for executable candidate equations with fitted constants. Instead of returning only the lowest-error expression, it maintains an approximate Pareto front. The two LLM roles need not use different backbones.

![TAMOSR: analysis tools, equation generation and Pareto selection](../images/TAMOSR.png)

*Source: [original TAMOSR manuscript](https://openreview.net/pdf?id=0L4RWQV8Qa), Figure 1. The diagram uses the earlier name.*

1. **Plan.** The strategy generator selects three analysis tools per round. It combines variable relationships with patterns shared by current candidates, residuals and missing structures. The tool library covers linear and nonlinear dependence, frequency, causality, dynamical complexity and distributional comparisons.
2. **Propose.** The equation generator receives the strategy and parent examples. For subtree sets $S_i$, the paper scores candidate $i$ against $j$ by $-|S_i\cap S_j|/|S_i|$. This is directional, not a symmetric distance. The paper averages over other candidates and samples with a softmax; less overlap gives more weight (§3.3).
3. **Fit and retain.** Fit constants on the central training region, then minimize the vector below. A candidate dominates another if it is no worse in every component and better in at least one. The algorithm filters candidates and updates the nondominated set (Algorithm 1).

$$
\left(\operatorname{NMSE}_{\mathrm{train,ID}}(f),\;\operatorname{NMSE}_{\mathrm{train,OOD}}(f),\;\operatorname{ASTLen}(f)\right).
$$

**Which OOD data?** In [v2, Appendix C](https://arxiv.org/pdf/2607.29561v2#page=13), a training row is central if every coordinate falls between its training percentiles $p$ and $100-p$. For integer $p$ from 10 through 49, choose the split maximizing the smaller region's size. The complement supplies selection feedback, **not** an independent generalization estimate. Section 5.2 reserves benchmark test data for reporting. The [released entry point](https://github.com/wswbx/KDD2027-MOT-SR/blob/d7785df9cff2808d2f03f7c999c6e6b9cb0e8da8/main.py#L117-L155) reads `train.csv` for search; the [evaluator](https://github.com/wswbx/KDD2027-MOT-SR/blob/d7785df9cff2808d2f03f7c999c6e6b9cb0e8da8/mot_sr/evaluator.py#L129-L144) fits on the central subset. The [scoring routine](https://github.com/wswbx/KDD2027-MOT-SR/blob/d7785df9cff2808d2f03f7c999c6e6b9cb0e8da8/mot_sr/evaluate_on_problems.py#L102-L169) uses single-start BFGS and divides evaluation MSE by target variance when positive. These checks support the distinction but do not reconstruct the authors' runs.

## Evidence and limits

The paper specifies four proposals per round, up to 2,000 rounds per standard problem and 1,000 per chemistry problem. The backbones are Llama-3.1-8B-Instruct and GPT-4o-mini (§4.4; v2 Appendix D). These limits are not matched token or wall-clock budgets.

| Evidence | Comparison | Interpretation |
| --- | --- | --- |
| Table 1, Oscillation 1, Llama-3.1 | MOT-SR vs. [LLM-SR](llm-sr.md): NMSE $1.27\times10^{-15}$ vs. $2.55\times10^{-5}$; pointwise accuracy 100.00% vs. 12.67% at $\tau=0.001$. | The percentage counts test points within relative tolerance, not recovered laws. |
| Table 2, 36 [LSR-Synth chemistry tasks](llm-srbench.md) | MOT-SR vs. LLM-SR: 86.11% vs. 66.66% at $\tau=0.1$; mean NMSE $3.85\times10^{-7}$ vs. $8.01\times10^{-6}$. | Here a task passes only if **all** test points meet the tolerance. The table does not specify a backbone per row. |
| v2 §5.6, Table 3(a), orbital evolution | Of 100 generated cases, 12 were excluded, 58 used for discovery and 30 held out. Mean trajectory NMSE on those 30: MOT-SR 0.00117, LLM-SR 0.0313, neural baseline 1.20. | The correction is integrated repeatedly. This evaluates the trajectory of the orbital parameter $p$, not just one-step residuals. |

Section 5.5 compares single-objective search and variants without data analysis, structural feedback or the whole strategy module. The Oscillation 1 illustration omits the explicit $-x\cos x$ term of the reference law. A small residual is not an identity proof. In the original Appendix F, the IGD reference is a single known equation: distance to it does not measure coverage of the entire unknown Pareto front.

## Reproduction checks (reading group)

At [code revision d7785df](https://github.com/wswbx/KDD2027-MOT-SR/blob/d7785df9cff2808d2f03f7c999c6e6b9cb0e8da8/REPRODUCIBILITY.md), several choices matter for reproducing the tables:

- **Budget:** [main.py](https://github.com/wswbx/KDD2027-MOT-SR/blob/d7785df9cff2808d2f03f7c999c6e6b9cb0e8da8/main.py#L107) sets a 2,000-sample limit. The [sampler](https://github.com/wswbx/KDD2027-MOT-SR/blob/d7785df9cff2808d2f03f7c999c6e6b9cb0e8da8/mot_sr/sampler.py#L486-L555) checks it before a batch and increments per sample. Four returned samples per batch imply roughly 500 batches, not 2,000 rounds. Log actual proposals, valid evaluations and model calls separately.
- **Filtering:** v2 Appendix C.4 uses the larger of the two training errors and a square-root threshold. [The buffer](https://github.com/wswbx/KDD2027-MOT-SR/blob/d7785df9cff2808d2f03f7c999c6e6b9cb0e8da8/mot_sr/buffer.py#L240-L297) uses the smaller error and floors logarithms. It also groups error pairs to three significant digits before sorting. These rules can retain different candidates.
- **Parent selection:** [the sampler](https://github.com/wswbx/KDD2027-MOT-SR/blob/d7785df9cff2808d2f03f7c999c6e6b9cb0e8da8/mot_sr/sampler.py#L261-L300) sums columns of a negative syntax-match matrix before softmax. A sum and a mean generally induce different sampling probabilities.
- **Resources:** the linked data directory covers the four standard problems, not the full chemistry suite. The [archived structures](https://github.com/wswbx/KDD2027-MOT-SR/blob/d7785df9cff2808d2f03f7c999c6e6b9cb0e8da8/results/final_equations/README.md) require fitted coefficients. The authors identify fixed objectives and a manually specified tool inventory as limitations.

**Data check.** Applying Appendix C.2 to the released Oscillation 1 training CSV gives $p=12$, with 5,200 central and 4,800 peripheral points. Of 10,000 rows in each supplied test file, 5,197 in `test_id.csv` and 112 in `test_ood.csv` lie in that central box. File names alone therefore do not reproduce the partition in §5.2. Record whether test rows were regrouped before comparing scores.

## Illustrative example and open question

For a regularly sampled oscillator, a Fourier peak might suggest $A\sin(\omega t+\phi)$. A dependence test might motivate trying $Bx^2$, but mutual information alone cannot identify a quadratic term. Compare both candidates after refitting, on unseen trajectories. At fixed model and execution budgets, does tool selection add value over a fixed set of diagnostics or the behavior-based retrieval in [RAG-SR](rag-sr.md)?
