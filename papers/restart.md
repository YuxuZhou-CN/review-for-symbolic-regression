---
id: restart
title: Robust Equation Structure Learning with Adaptive Refinement
authors:
- Yunlun Li
- Sinno Jialin Pan
publication_year: 2026
venue: ICLR
status: conference
paper_type: method
primary_category: search
tags:
- structural-refinement
- boosting
llm_roles:
- generator
- prior
arxiv: null
preprint_year: null
revised: null
doi: null
paper_url: https://proceedings.iclr.cc/paper_files/paper/2026/hash/72416ded78a439907ff72165ac9c56e0-Abstract-Conference.html
code_url: https://github.com/Liyunlun/restart
dataset_url: null
---

# Robust Equation Structure Learning with Adaptive Refinement

## Overview

RESTART alternates LLM proposal evaluation with analysis of structural errors. Short-term refinement uses residual information, while longer-term feedback informs later search.

## Evidence and interpretation

A residual may reflect a missing term, poor coefficient optimization or noise. Refit the existing structure before attributing improvement to a new subtree.

## Reading notes

*Group commentary. Examples are illustrative unless attributed. Verify uncited experimental details before reuse.*

### Problem and motivation

1. Existing symbolic regression methods fail to fully realize the scientific discovery cycle. Search-based methods (e.g., genetic programming) rely on random exploration, converge slowly, and easily get stuck in similar regions of the search space. Mapping-based methods (e.g., Transformers) can produce strong single-shot hypotheses but lack an explicit mechanism for iterative refinement based on observed error patterns, making them fragile in out-of-distribution settings. Recent LLM-augmented methods begin to leverage LLM prior knowledge, but most still only instantiate the first two steps of the scientific cycle (hypothesis and experimentation), lacking a principled analysis mechanism to translate observed errors into explicit guidance for iterative refinement.

2. Prior work has shortcomings in handling error feedback and knowledge accumulation. Some methods attempt to provide error-related signals (e.g., loss values or residuals) to the LLM prompt, but this only provides weak signals. Other frameworks (e.g., work by Grayeli et al. and Wang et al.) maintain dynamic concept libraries to summarize validated patterns, but they often sample many positive and negative hypotheses and abstract them into natural language concepts. In contrast, RESTART only distills structures from high-value generations and stores them as executable code, resulting in more efficient and directly actionable guidance.

3. There is a lack of systematic refinement and knowledge reuse mechanisms. Many methods use static few-shot prompts, which can bias the LLM's search distribution towards regions that are only syntactically similar to the examples, which may not correspond to regions of low empirical loss. Furthermore, they lack a principled way to distinguish meaningful corrections from short-term noise, potentially leading to overfitting, complexity bloat, or over-reliance on approximate equations. RESTART directly addresses these limitations through its short-term targeted refinement and fitness-gated long-term structure library.

### Illustrative example

Consider a short-term refinement step in RESTART. For example, when processing a complex biological equation, the current hypothesis might miss a key harmonic interaction term. Traditional methods either perform random searches or only provide weak feedback based on the loss value. In contrast, RESTART first learns an exploration function g_t, which explicitly models the signal that the current hypothesis f_t fails to explain. Specifically, it solves g_t = arg min_g L(g(f_t(x), x), y), where the symbolic form of g_t describes how to adjust the prediction based on the current predicted value and original features to better match the data. This g_t (e.g., potentially revealing the need to add a sin(k*x) term) is transformed into highly specific feedback and integrated into the prompt, guiding the LLM to generate targeted corrections (such as adding the missing harmonic term) rather than performing blind syntactic modifications. This data-driven, localized refinement allows RESTART to precisely identify and correct structural errors, such as successfully identifying the harmonic interaction missed by LLMSR in the BPG12 task.

### Workflow

![restart — RESTART](../images/RESTART.png)

*Source: [paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/72416ded78a439907ff72165ac9c56e0-Abstract-Conference.html), Figure 1 (as numbered in the archived illustration).*

1. Informative Initialization: A Transformer-based mapping method (E2E) is used to generate a strong initial hypothesis f_0, which already encodes significant nonlinear structures, providing a high-quality starting point for subsequent refinement.
2. Hypothesis Generation and Experimentation: Based on an adaptively constructed prompt (containing few-shot examples, boosting equation summaries, and validated structures), the LLM is queried to generate multiple candidate symbolic expressions; these expressions are executed, their constants are optimized, and the loss is calculated.
3. Analysis and Targeted Refinement: For the current best hypothesis f_t, an exploration function g_t is learned to model the residual signal it fails to explain, forming a symbolic subproblem; this subproblem is solved to obtain specific correction guidance.
4. Knowledge Retention and Update: A comprehensive fitness score s_fit is used to evaluate candidate corrections; if the score exceeds a threshold α, the high-value correction is distilled into a reusable code snippet structure via the LLM and updated into the long-term structure library.
5. Adaptive Prompt Construction: The prompt for the next iteration is dynamically assembled, integrating recent feedback from the example buffer (containing equations and their boosting analysis) and long-term knowledge from the structure library, forming the context to guide the next generation of hypothesis generation.

### Method details

The core of the RESTART method is to fully realize the hypothesis-experimentation-analysis-improvement scientific discovery cycle, with its three core components being: informative initialization, targeted refinement, and cumulative knowledge retention.

1. Informative Initialization and Symbolic Subproblem Check:
Unlike traditional initialization with simple linear models, RESTART uses a Transformer-based estimator E2E for data-dependent initialization, generating a strong initial hypothesis f_0 that already encodes significant nonlinear structures such as polynomials, trigonometric functions, exponential functions, and interactions between variables. At each iteration t, for the current hypothesis f_t, the framework checks a symbolic subproblem: learn an exploration function g_t such that g_t(f_t(x), x) best corrects f_t to match the target y, i.e., solve g_t = arg min_g L(g(f_t(x), x), y). Here, g_t belongs to a symbolic function class G, taking f_t(x) and the original features x as input. This formulation makes g_t a boosting-style correction for the hypothesis f_t. The backend solver is pluggable (e.g., KAN, RL methods, or mapping methods); in experiments, a pre-trained Transformer was used to balance speed and accuracy. After solving, the tuple S_t = (f_t, L(f_t), g_t, L(g_t)) is stored in the example buffer, providing context for subsequent prompt construction.

2. Targeted Refinement and Retention of Validated Improvements:
To avoid blindly applying all analytical insights leading to overfitting or complexity bloat, RESTART employs a two-step mechanism to retain validated improvements. The first step is Evidence and Gating: A comprehensive fitness score s_fit is calculated for each new candidate hypothesis f_new. This score considers the relative improvement ratio R = (l_base - l_new)/l_base and the absolute improvement amount Δ = l_base - l_new (where l_base is the loss of the best example in the current prompt). These are mapped to the [0,1) range via normalization functions s_r = 1 - exp(-kR) and s_a = 1 - (1+Δ)^(-1), then weighted averaged to obtain s_fit = 100*(w_r*s_r + w_a*s_a). This design can simultaneously identify large absolute gains on high-error problems and significant relative gains on low-error problems. The second step is Structure Formation: For high-value corrections (f_t → f_{t+1}) where s_fit exceeds the threshold α, the LLM is prompted to summarize the significant changes, distilling them into a structure c_{t+1} = (name, desc, h), where h is a small Python code snippet implementing the structure (e.g., np.sin(x)). The structure library C is updated by inserting (c_{t+1}, s_fit), and performs merging (if the same name, merge code snippets, take the highest s_fit, keep the earliest desc) and capacity management (|C| ≤ K, evict the lowest-scoring entry if exceeded), ensuring the library remains compact and efficient.

3. Adaptive Prompt Construction and Hypothesis Generation:
The prompt for generating new hypotheses at each iteration dynamically integrates three information sources: few-shot examples, boosting equation summaries, and validated candidate structures. Few-shot examples are selected from the example buffer using MSE-weighted random sampling to balance quality and diversity, with each example containing the fitted equation and its associated boosting equation summary (highlighting residual errors). Structure snippets are sampled from the structure library C proportionally to their validation scores, providing high-level, reusable guidance (descriptive name, short definition, and symbolic code sketch). The final prompt is assembled from a fixed template containing: task definition and variable specifications, n example-boosting equation pairs, and m high-scoring structure snippets. Based on this prompt p_{t+1}, the generator LLM autoregressively samples k candidate symbolic expressions, each output as a Python function with tunable constants. These constants are then optimized using the BFGS solver to minimize the training loss, producing a set of fitted hypotheses {f_{t+1,j}}. Each new hypothesis, along with its loss and boosting analysis, is appended to the buffer, ensuring subsequent prompts reflect the evolving understanding. This method tightly integrates short-term error signals with long-term structural patterns. Although the analysis of each hypothesis adds computational overhead, it provides precise feedback, improving sampling efficiency. Experiments show this leads to faster convergence and better solutions, without a substantial increase in total runtime when using the E2E backend.

### Further details

1. Pluggable Backend Design: The method mentions that the backend for solving the exploration function g_t is pluggable (e.g., KAN, RL methods, or mapping methods). This increases the framework's flexibility and potential extensibility, allowing users to choose different solvers based on problem characteristics or computational resources.
2. Multi-Island Population Structure in Example Buffer: The paper mentions that the example buffer adopts a multi-island population structure (following suggestions from Shojaee et al. and Grayeli et al.), which helps maintain search diversity and prevent premature convergence. However, details are sparse in the main text; more information can be found in the appendix.
3. Trade-off between Computational Cost and Efficiency: The authors acknowledge that the analysis of each hypothesis adds computational overhead but argue that when using the E2E backend, the total runtime does not increase due to the improved sampling efficiency brought by targeted refinement. This suggests a need to balance analysis depth and computational cost in practical applications.

### Related work

Compare [LLM-SR](llm-sr.md), which reuses scored programs, with [LaSR](lasr.md), which abstracts textual concepts. RESTART uses short-term residual corrections and retains structures from successful refinements. Its ICLR experiments use Qwen3-8B in the LLM comparison.

### Limitations and open questions

The paper does not explicitly list a limitations or future work section in the main text, but based on the method description, some potential directions can be inferred: 1) Computational Cost: Although the total time is argued to be manageable, each iteration involves LLM queries, symbolic subproblem solving, and constant optimization, which might still pose challenges for large-scale or real-time applications. Future work could explore lighter analysis modules or approximation methods. 2) Dependence on LLM and Initialization Backend: The framework's performance partially depends on the quality of initialization (e.g., E2E) and the LLM's symbolic reasoning ability. Future work could investigate making the framework more robust to different initializations and LLM backbones, or reducing reliance on large pre-trained models. 3) Generalization Ability of the Structure Library: The current structure library accumulates knowledge within a specific problem sequence. The transferability of these distilled code snippets across different domains or problem distributions requires further validation. Future work could explore cross-task or cross-domain structural knowledge transfer.

### Research directions

Does a persistent structure library improve new tasks? Separate reuse of genuinely transferable fragments from repeated exposure to the same target family.
