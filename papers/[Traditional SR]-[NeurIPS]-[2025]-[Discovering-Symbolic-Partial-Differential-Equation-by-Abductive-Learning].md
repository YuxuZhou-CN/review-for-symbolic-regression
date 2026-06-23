# [Traditional SR]-[NeurIPS]-[2025]-[Discovering Symbolic Partial Differential Equation by Abductive Learning]

*Paper download link: [https://openreview.net/forum?id=j6vywikodV](https://openreview.net/forum?id=j6vywikodV)*

*Is the code open source: [https://github.com/AbductiveLearning/ABL-PDE](https://github.com/AbductiveLearning/ABL-PDE)*

## Summary in One Sentence
> This paper proposes the ABL-PDE method, which combines a first-order logic knowledge base with a neural network learning module within the abductive learning framework, achieving robust discovery of symbolic partial differential equations through a consistency optimization process.

## Summary of the Core Innovation in One Sentence
> It transforms PDE discovery from a unidirectional pipeline into a bidirectional enhancement loop, introduces a FOL knowledge base to balance hypothesis space expressiveness and compactness, and designs consistency optimization to improve structural identification robustness and coefficient estimation accuracy.

## An Example Illustrating the Innovation
> Taking the discovery of the Navier-Stokes equation as an example, traditional methods require a predefined candidate library, which may miss key terms due to insufficient expressiveness or introduce noise due to excessive redundant terms. ABL-PDE dynamically generates canonical form terms via the FOL knowledge base, combined with domain knowledge constraints like the continuity equation (e.g., C6 constraint), to automatically eliminate redundant terms such as `vyy` (replaced by `uxy` via `vy = -ux`). Simultaneously, consistency optimization uses discovered physical information to improve derivative estimation. Even with inaccurate initial estimates, it can accurately discover complex structures like `∂tu + u·∇u = -∇p + ν∇²u + f` under 10% noise through MSS selecting the minimal term set and FEMTrain jointly optimizing network parameters and coefficients, whereas the comparison method DL-PDE++ produces redundant terms leading to increased error.

## Framework Diagram
> ![framework](../images/ABL-PDE.png)

**Framework Workflow Description**:

1.  Neural Network Pre-training: Use initial data to train a neural network to fit the physical field, computing derivatives via automatic differentiation. No physical information is available at this stage.
2.  Abductive Expansion of Candidate Library: Based on the current number of operators as observations, generate canonical form expression terms through abductive reasoning of the first-order logic knowledge base, progressively expanding the hypothesis space.
3.  Term Value Conversion and Monotone Subset Selection: Convert symbolic terms into numerical values, run the MSS algorithm for a quick coarse selection followed by fine search, find the minimum residual term set under a given marginal threshold, and identify terms with non-zero coefficients.
4.  Finite Element Training and Joint Optimization: Based on Galerkin projection, project the physical residual onto the FEM basis function space, jointly optimize neural network parameters and coefficient vectors to maximize the consistency measure.
5.  Iterative Convergence: Repeat MSS and FEMTrain until the discovered equation stabilizes and coefficients converge, forming a bidirectional enhancement loop between the knowledge base and the learning module.

## Challenges Addressed and Limitations of Existing Work
> 1) The balancing challenge of candidate library construction: PDE discovery requires a trade-off between expressiveness and compactness. Existing methods either use simple libraries limiting expressiveness (e.g., predefined polynomial libraries of SINDy, PDE-FIND), making it difficult to handle complex structures like fractions; or emphasize expressiveness using redundant libraries (e.g., methods based on evolutionary algorithms), generating many invalid terms, leading to hypothesis space explosion and optimization difficulties.
>
> 2) Noise sensitivity in evaluating expression values: When estimating derivatives or integrals based on discrete measurements, insufficient data or noise significantly impacts accuracy. Existing methods employ techniques like ensemble learning and weak formulations but rarely utilize discovered physical information to enhance the differentiator's capability, limiting noise robustness.
>
> 3) Inherent limitations of synchronous and asynchronous methods: Synchronous methods (e.g., DL-PDE++) rely on predefined libraries, ensuring term uniqueness but potentially lacking expressiveness and struggling to distinguish noise from small-coefficient terms. Asynchronous methods (e.g., evolutionary algorithm-based) support flexible representation but have high computational cost, many redundant terms, and insufficient theoretical guarantees (although evolutionary algorithms have seen theoretical progress recently). ABL-PDE addresses these shortcomings through the FOL knowledge base and consistency optimization.

## Key Points of the Method Section
> The ABL-PDE method integrates neural network learning and logical reasoning modules within the abductive learning framework, achieving bidirectional enhancement through consistency optimization. The core process includes three parts: knowledge base construction, monotone subset selection, and finite element training.
>
> 1) Logical Knowledge Base Design and Canonical Form Term Generation: The knowledge base is implemented as an abductive logic program (P, A, IC). The background knowledge P is based on canonical form rules from Definition 2, recursively generating terms like `⟨cfterm⟩::=⟨div⟩|⟨mul⟩|⟨add⟩`, ensuring no redundant equivalent representations (e.g., `∂t(u×v)` expanded as a linear combination of `∂tu×v + u×∂tv`). The abducible predicates A are designed simply. Integrity constraints IC include general constraints (C1-C3) and domain constraints (C4-C6). For example, C1 enforces a unique addition order, and C6 uses the continuity equation to eliminate redundant terms (e.g., replacing `vy` with `-ux` in Navier-Stokes). Theory proves the expressiveness of this knowledge base is equivalent to the full expression space.
>
> 2) Monotone Subset Selection Algorithm and Marginal Control: The MSS algorithm selects candidate terms in two stages. The first stage uses the POSS algorithm for a coarse selection of a sub-library under an initial sparsity level. The second stage uses binary search to find the minimum term set size satisfying a marginal threshold. The margin is defined as the relative difference between the subset residual and the full library residual. The k-level marginal measure assesses the adequacy of a k-term model. Its monotonic decreasing property (Theorem 2) supports adaptive term number control. This process transforms the NP-hard residual minimization problem into an efficient approximate solution.
>
> 3) Finite Element Training and Consistency Optimization Integration: The consistency measure combines the physical residual `Res` and the data fitting error `MSE`. FEMTrain goes beyond pointwise configuration, using Galerkin projection to project the residual onto the FEM basis function space, constructing the mass matrix `M`. The objective function is `∥M(∂tNNθ - Σξi·f(i))∥²`, enhancing training stability and hyperparameter robustness. The overall optimization alternates between MSS and FEMTrain until the equation stabilizes, forming a closed loop where the knowledge base guides term generation, the neural network provides derivative estimates, and consistency optimization bridges the two.

## Most Impressive Point
> The deep integration of logical reasoning and machine learning. The FOL knowledge base dynamically generates canonical form terms, not only significantly compressing the hypothesis space (eliminating syntactic redundant equivalents) but also supporting declarative injection of domain knowledge (e.g., derivative order limits, continuity constraints), transforming PDE discovery from a black-box search into an interpretable symbolic-numerical collaborative process.

## Inspiration for Us
> For symbolic regression tasks, the abductive framework can be adopted to balance expressiveness and compactness, for example, by introducing domain-specific constraints to reduce ineffective search. The consistency optimization idea can be generalized to other physics-informed machine learning tasks, using intermediate discovery results to iteratively improve the model and mitigate noise sensitivity.

## Ease of Idea Generation
> Moderately difficult. The application of abductive learning in symbolic regression has some foundation, but combining it with PDE discovery requires designing a specialized knowledge base, marginal measures, and optimization processes, involving an intersection of logic programming, numerical computation, and theoretical analysis, with high implementation complexity.

## Novelty
> Highly novel. It is the first systematic application of the ABL framework to PDE discovery, proposing a bidirectional enhancement loop and consistency optimization, with significant innovations in method integration and theoretical guarantees (e.g., expressiveness equivalence, marginal monotonicity).

## Relevance to Current Hot Topics
> Belongs to a hot research direction. PDE discovery and physics-informed machine learning are core topics in current scientific discovery. Acceptance at NeurIPS 2025 indicates its cutting-edge nature. The method balances symbolic interpretability and data-driven learning, aligning with cross-disciplinary trends.

## Other Points to Add (Optional)
> The experimental design is comprehensive, covering 1D PDEs, PDE systems, and 2D systems, with noise levels from 0-10%, using public datasets. The code is open-source, promoting reproducibility. The appendix includes detailed theoretical proofs, algorithm details, and constraint examples, enhancing method transparency.

## Connections to Other Papers (Optional)
> Compared to synchronous methods (e.g., SINDy, PDE-FIND, DL-PDE++) and asynchronous methods (e.g., evolutionary algorithm-based), ABL-PDE absorbs the sparse regression efficiency of the former and the representational flexibility of the latter, surpassing their limitations through the knowledge base and consistency optimization. Weak SINDy uses weak formulations to improve noise robustness; ABL-PDE further introduces physical information feedback to enhance the differentiator.

## Remaining Limitations (Future Work)
> The computational cost of the method is still relatively high, especially the binary search in MSS and the iterative FEMTrain, which can be time-consuming. The knowledge base design relies on domain experts to define constraints (e.g., C4-C6), and the degree of automation could be improved. Experiments are limited to classical PDEs; future work could extend to higher-dimensional, more complex systems. Theoretical analysis focuses on expressiveness and marginal properties; practical convergence guarantees require further investigation.
