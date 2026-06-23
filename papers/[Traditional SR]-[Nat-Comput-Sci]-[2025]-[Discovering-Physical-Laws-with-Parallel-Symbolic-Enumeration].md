# [Traditional SR]-[Nat Comput Sci]-[2025]-[Discovering Physical Laws with Parallel Symbolic Enumeration]

*Paper download link: [https://www.nature.com/articles/s43588-025-00904-8](https://www.nature.com/articles/s43588-025-00904-8)*
> This paper also has a supplementary arXiv preprint version: [arXiv](https://arxiv.org/abs/2407.04405v4).

*Code open source: [https://github.com/x66ccff/PSRN](https://github.com/x66ccff/PSRN)*

## One-sentence Summary
> This paper proposes a Parallel Symbolic Enumeration (PSE) method, which automatically identifies and reuses common subtrees in expression trees via a Parallel Symbolic Regression Network (PSRN), combined with a token generator (e.g., genetic programming or Monte Carlo tree search) for iterative search, thereby achieving higher accuracy and computational efficiency in symbolic regression tasks.

## One-sentence Summary of Innovation
> By leveraging parallel computation and common subtree reuse, this method significantly reduces redundant computation in evaluating candidate expressions for symbolic regression, achieving higher symbolic recovery rates and faster runtime than existing baseline algorithms.

## Example Illustrating the Innovation
> A specific innovative example is the design of the symbolic layer in the PSRN network. In traditional symbolic regression, expressions like sin(x1 + x2) and exp(x1 + x2) both require independent computation of the common subtree (x1 + x2), leading to redundant calculations. PSRN automatically captures these common subtrees through its symbolic layers, computes the subtree value once in parallel on the GPU, and then reuses it for evaluating all more complex expressions containing that subtree. For example, when the input base expression set contains x1 and x2, the symbolic layer computes the results of all unary and binary operations in parallel (e.g., x1 + x2, sin(x1), exp(x2), etc.) and stores these intermediate values as tensor outputs. In subsequent layers, these values are directly reused, avoiding recomputation. This mechanism allows PSRN to evaluate hundreds of millions of candidate expressions in seconds, whereas traditional methods require independent evaluation of each expression, resulting in low computational efficiency. Experiments show that this design reduces runtime by an order of magnitude on synthetic and experimental datasets while improving recovery accuracy by up to 99%.

## Framework Diagram
> ![framework](../images/discover_phy_law_parallel_SR.png)

**Framework Workflow Description**:

1. Token Generation: A token generator (e.g., genetic programming or Monte Carlo tree search) generates a set of promising base expressions (tokens) from the initial set of variables and operators, serving as input to PSRN. The goal is to explore the expression space and generate complex sub-expression candidates.
2. Parallel Expression Evaluation: The generated token set is fed into PSRN. PSRN performs large-scale parallel forward computation on the GPU through stacked symbolic layers, automatically identifying and reusing common subtree values to efficiently evaluate millions to hundreds of millions of candidate expressions. The goal is to efficiently compute the error for all possible combinations.
3. Optimal Expression Selection: Based on the computed mean squared error, the expression with the minimum error or the top-k best expressions are selected from the PSRN output, and their coefficients are fine-tuned using the least squares method. The goal is to identify the symbolic expression that best fits the data.
4. Reward Calculation and Feedback: A reward is calculated based on the accuracy and complexity of the selected expressions and fed back to the token generator to update its generation strategy. The goal is to guide the search towards better expressions, forming an iterative improvement loop.
5. Pareto Front Update: Newly discovered expressions are compared with the existing Pareto front, the set of non-dominated solutions is updated, and the final results are reported. The goal is to maintain a set of optimal expressions that balance accuracy and simplicity.

## Challenges and Limitations of Existing Work
> 1) Computational Efficiency Bottleneck: Symbolic regression is an NP-hard problem with a vast and complex search space. Existing methods (e.g., genetic programming, sparse regression, deep learning, and Monte Carlo tree search) typically evaluate each candidate expression independently, leading to redundant computation of common subtrees and significant computational waste. For example, traditional methods cannot reuse intermediate results when evaluating expressions containing the same subtree, making the evaluation process inefficient and limiting the ability to handle high-dimensional and complex problems.
>
> 2) Method Dependence and Limitations: Existing work often relies on specific optimization strategies or assumptions, making them prone to local optima or spurious results. Genetic programming is sensitive to hyperparameters and computationally expensive; sparse regression methods depend on a predefined library of candidate functions, making it difficult to express complex mathematical formulas and failing to maintain sparsity when the library is too large; deep learning methods are based on empirical weight pruning, sensitive to user-defined thresholds, and may fail to produce concise equations under noisy and scarce data; Monte Carlo tree search maps each node to a unique expression, limiting the ability to quickly recover accurate symbolic representations.
>
> 3) Lack of Parallelism and Reuse Mechanisms: Although some works consider caching evaluated expressions to avoid recomputation, they do not reuse these results as subtree values for evaluating deeper expressions. Consequently, most methods either rely on metaheuristic search strategies, narrow the search space based on specific assumptions, or combine pre-trained models to discover relatively complex expressions, making the algorithms prone to local optima. Therefore, improving the efficiency of candidate expression evaluation is crucial for designing new algorithms that rely less on specific optimization methods and are more likely to directly find the global optimum.

## Key Points of the Method Section
> 1) Core Component: Parallel Symbolic Regression Network (PSRN)
> PSRN is the core search engine of the PSE model, designed to efficiently evaluate candidate expressions through parallel computation and common subtree reuse. It consists of multiple stacked symbolic layers, each containing three types of mathematical operators: unary operators (e.g., sin, exp), binary square operators (non-commutative operators like subtraction and division), and binary trigonometric operators (commutative operators or low-memory variants of non-commutative operators like addition and multiplication). The symbolic layer transforms the computation results of shallow expression trees into deeper results. From the perspective of avoiding redundant computation, these results are reused by higher-level expression trees; from the perspective of parallel computation, the symbolic layer leverages the GPU to compute common subtree values in parallel, significantly improving overall speed. The input to PSRN is a set of base expressions (e.g., original variables, constants, or complex tokens generated by the token generator), and the output is the values of all generated candidate expressions, used to compute the mean squared error and select the optimal expression.
>
> 2) Workflow and Innovative Mechanism
> The workflow of PSRN includes four steps: forward propagation, loss calculation, optimal position selection, and recursive symbolic derivation. In forward propagation, input data and the base expression set are fed into PSRN. The symbolic layer quickly computes a large number of different subtree values layer by layer based on the specified operator categories. The key innovation lies in common subtree identification: shared subtrees in expression trees (e.g., x1 + x2 in sin(x1 + x2) and exp(x1 + x2)) are automatically captured, their values are computed only once and reused for all related expressions, avoiding redundant computation. Additionally, PSRN designs a Duplicate Removal Mask (DR Mask) to mask symbolically equivalent subtree expressions in the output tensor of the symbolic layer, reducing GPU memory usage. After loss calculation, the symbolic form of the optimal expression is recursively derived using pre-generated offset tensors, and coefficients are fine-tuned using the least squares method.
>
> 3) Iterative Framework Integrating Token Generator
> To discover more complex and deeply nested expressions, PSRN is integrated with a token generator (e.g., genetic programming, Monte Carlo tree search, or random generation) to form an iterative search loop. In each iteration, the token generator first generates a set of promising base expressions (tokens) from the initial operator set and variables. PSRN then uses these tokens as input for large-scale parallel enumeration, evaluating millions of candidate expressions and identifying the top-k best-fitting expressions. A reward is calculated based on the accuracy and complexity of these expressions and fed back to the token generator to update its generation strategy. This synergy allows PSE to progressively build and optimize complex equations that a single PSRN run cannot achieve. In the experimental configuration, PSRN uses a 5-input or 6-input setup, with an operator set including basic arithmetic and functions, adapted to different problem complexities and GPU memory constraints.

## Most Impressive Point
> The most impressive point is the mechanism by which PSRN automatically identifies and reuses common subtree values through its symbolic layers, combined with GPU parallel computation, achieving an order-of-magnitude speedup. Traditional methods evaluate each expression independently, leading to massive redundant computation, whereas PSRN can compute and store intermediate results once, reusing them for all related expressions, making it possible to evaluate hundreds of millions of candidate expressions in seconds while maintaining high accuracy.

## Inspiration for Us
> The inspiration for us is that by designing a parallel-friendly network architecture and reuse mechanism, the computational efficiency of combinatorial search problems like symbolic regression can be significantly optimized. This suggests that when dealing with complex search spaces, priority should be given to reducing redundant computation and leveraging hardware parallelism, rather than relying solely on heuristic search strategies.

## Ease of Idea Conception
> The idea has a certain degree of difficulty, as it requires a deep understanding of the computational bottlenecks of symbolic regression and the innovative transformation of expression tree evaluation into parallel tensor operations. The identification and reuse mechanism for common subtrees is not obvious and requires knowledge from computer science and mathematical optimization.

## Novelty
> It is highly novel, as it is the first to systematically address the problem of redundant computation of common subtrees in symbolic regression and achieve large-scale parallel enumeration through PSRN. Compared to existing methods, it offers significant improvements in both efficiency and accuracy, providing a new technical pathway for the field of symbolic regression.

## Relevance to Current Hot Topics
> It belongs to a hot topic area. Symbolic regression and interpretable machine learning are currently popular topics in artificial intelligence and scientific discovery, particularly in the discovery of physical laws and data-driven modeling. The efficient method proposed in this paper aligns with the demand for scalability and accuracy.

## Other Points to Add (Optional)
> 1) Experimental Validation: The paper tested on over 200 synthetic and experimental problem sets, showing that PSE improves recovery accuracy by up to 99% and reduces runtime by an order of magnitude compared to state-of-the-art baselines, demonstrating its broad applicability and efficiency.
>
> 2) Ablation Study: The paper compared different token generator strategies (genetic programming, Monte Carlo tree search, and random generation), finding that the genetic programming-based generator is the most effective, providing configuration references for practical applications.
>
> 3) Memory Optimization: Through the design of the Duplicate Removal Mask (DR Mask) and semi-commutative operator sets (e.g., SemiSub and SemiDiv), PSRN reduces GPU memory usage while maintaining expressiveness, enabling it to handle larger-scale symbolic regression tasks.

## Connections to Other Papers (Optional)
> This paper is related to existing symbolic regression methods such as genetic programming, sparse regression, deep learning, and Monte Carlo tree search, pointing out their shortcomings in computational efficiency and redundant computation. PSE improves upon these methods through parallelism and reuse mechanisms.

## Remaining Limitations (Future Work)
> The paper does not explicitly discuss limitations, but based on the method description, potential shortcomings may include: PSRN's dependence on GPU memory may limit its application in resource-constrained environments; the choice of operator set and input slots needs adjustment based on the problem, potentially increasing tuning complexity; the performance of the token generator may be affected by hyperparameters. Future work could explore more efficient token generation strategies, extend to higher-dimensional problems, or incorporate domain knowledge to further enhance discovery capabilities.
