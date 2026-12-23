---
id: recent-advances
title: Recent Advances in Symbolic Regression
authors:
- Junlan Dong
- Jinghui Zhong
publication_year: 2025
venue: ACM Computing Surveys
status: journal
paper_type: survey
primary_category: evaluation
tags:
- survey
- symbolic-regression
llm_roles: []
arxiv: null
preprint_year: null
revised: null
doi: 10.1145/3735634
paper_url: https://doi.org/10.1145/3735634
code_url: null
dataset_url: null
---

# Recent Advances in Symbolic Regression

## Scope and reading guide

Junlan Dong and Jinghui Zhong, [*ACM Computing Surveys* 57(11), Article 290](https://doi.org/10.1145/3735634), 37 pages. Accepted 29 April 2025; [published online](https://api.crossref.org/works/10.1145/3735634) 11 June 2025.

The review connects three questions: what relation is being sought, how candidate expressions are constructed, and how a result should be evaluated. Figure 1 tracks publications and citations in Web of Science through December 2024. That date describes the plot, not a documented inclusion cutoff for all references. We found no reproducible search string or screening protocol in the article. Treat it as a narrative survey, not a systematic review or meta-analysis.

![Survey outline: background, three method families, selected systems, applications and future work](../images/recent_advances_in_SR.png)

*Source: [Dong and Zhong](https://doi.org/10.1145/3735634), Figure 2, p. 290:3.*

## What counts as a solution?

Section 2.1 (Eqs. 1–4) distinguishes an explicit predictor $y=f(x)$ from an implicit relation $F(z)=0$ among observed variables. In compact notation, the respective objectives are

$$
\min_f \sum_i \ell(f(x_i),y_i)
\qquad\text{and}\qquad
\min_F \sum_i h(F(z_i),0).
$$

The authors' circle example illustrates why the distinction matters: $x^2+y^2-1=0$ represents both branches, whereas $y=\pm\sqrt{1-x^2}$ requires $|x|\leq1$ and a choice of sign for a single-valued predictor.

**Reading-group observation.** Squared implicit residuals alone admit $F\equiv0$ and shrink by a factor $c^2$ under $F\mapsto cF$. Even for $c\ne0$, the zero set stays the same while the score changes. Compare normalization and nontriviality constraints before interpreting an implicit fit.

## How methods are organized

| Survey section | What the method changes | Examples and limits |
| --- | --- | --- |
| §3, deterministic methods | Enumerate expressions, formulate discrete and continuous decisions jointly, or construct features and select them by regression. | Grammar enumeration, mixed-integer nonlinear programming and Fast Function Extraction (elastic net). An exhaustive search is only exhaustive within its specified space. |
| §4, genetic programming (GP) | Choose an encoding, vary individuals and define fitness. Use output behavior or prior knowledge to guide the search. | Figure 6 distinguishes tree, linear, graph and grammar encodings. Sections 4.1–4.3 also discuss selection, semantic operators, constraints, interpretability and parallelism; Table 3 lists methods. |
| §5, neural networks | Learn a policy, decode expressions from observations, learn weights in networks of mathematical operators, or combine neural and evolutionary search. | Figures 8–10 and Table 4 cover deep reinforcement learning, Transformers and equation learners. Section 5.4 includes neural models that replace GP variation operators. |

The categories overlap. For example, §3.1 discusses enumeration within [AI Feynman](ai-feynman.md), while §5.5 discusses its learned tests for separability and symmetry. This is a reason to index one paper with several method tags rather than duplicate the note.

## Benchmarks, metrics and comparisons

- **Datasets (§2.2, Table 1).** The review spans conventional synthetic tasks, physics equations, implicit relations, dynamical systems and data repositories. It counts 100 core and 20 bonus Feynman equations. Its description of SRBench++ distinguishes 122 black-box problems from 130 with reference models. These counts describe the versions reviewed, not necessarily current releases.
- **Measures (§2.3, Table 2).** The authors group prediction error, $R^2$ and extrapolation under accuracy; size, structural similarity and dimensional homogeneity under interpretability; and training time, evaluation time and resources under cost. A short, dimensionally consistent expression can still be wrong. A black-box dataset without a reference expression cannot by itself establish exact recovery.
- **Selection (§6, Table 5).** The authors use prior SRBench evidence on fit, extrapolation and simplicity to discuss ten methods: Operon, SBP-GP, uDSR, Bingo, E2ET, RILS-ROLS, MRGP, GP-GOMEA, FEAT and AI Feynman. Table 5 gives descriptions, years and implementation pointers, not a new ranking under a shared evaluation budget.

## Applications, software and outlook

Section 7 covers model interpretation, physical modeling, materials science, engineering design and knowledge discovery. Section 8 and Table 6 include benchmarking platforms, explanation tools and software such as [PySR](pysr.md). The inventory is not a code release for the survey. Section 9 discusses interpretability, deep learning, AutoML, differential and implicit equations, multimodal inputs and open platforms. Language models appear as a prospective direction (§9.2), not a separately benchmarked family.

## Source checks and research questions

- Table 6 cites reference 44 for both DEAP and PySR. Section 8 and the bibliography identify **68** as the DEAP paper and **44** as the PySR paper. The appendix's OpenML entry points to a PMLB directory; use [OpenML](https://www.openml.org/) and [PMLB](https://github.com/EpistasisLab/pmlb) as distinct resources.
- Table 1 lists 240 SRSD problems, whereas §2.2 describes 120 redesigned equations. The [SRSD authors](https://github.com/omron-sinicx/srsd-benchmark) provide 120 base datasets and another 120 with dummy variables. A comparison across all 240 therefore tests variable selection as well as fitting; it does not cover 240 distinct laws.
- For a hybrid method, which operation actually determines the next structure? Compare that operation separately from feature screening, constant fitting and offline training. Pair numerical comparisons with explicit definitions of structural recovery and expression equivalence.
