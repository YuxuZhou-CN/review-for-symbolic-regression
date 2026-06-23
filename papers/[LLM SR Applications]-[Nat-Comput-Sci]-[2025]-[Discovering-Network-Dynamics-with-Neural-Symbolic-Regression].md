# [Application of Large Language Models in Symbolic Regression] - [Nat. Comput. Sci.] - [2025] - [Discovering Network Dynamics with Neural Symbolic Regression]

*Paper download link: [https://doi.org/10.1038/s43588-025-00893-8](https://doi.org/10.1038/s43588-025-00893-8)*

*Code open source: [https://github.com/tsinghua-fib-lab/ND2](https://github.com/tsinghua-fib-lab/ND2)*

## One-sentence Summary
> This paper proposes a neural symbolic regression method called ND2, which automatically discovers dynamical formulas for high-dimensional complex systems from network structure and node activity data by designing network dynamics operators and a pre-trained NDformer neural network.

## One-sentence Summary of Innovation
> This method reduces the high-dimensional network dynamics search space to a one-dimensional problem independent of network size, and combined with neural-guided symbolic search, achieves symbolic regression in complex network systems for the first time, significantly improving the efficiency and accuracy of formula discovery.

## An Example Illustrating the Innovation
> In an application to gene regulatory networks, ND2 discovered a corrected dynamical formula from yeast cell cycle data. Traditional models use the Hill equation, assuming genes regulate expression through additive pairwise interactions. However, the formula discovered by ND2 introduces a logistic function that acts on the sum of neighbor node expressions rather than on individual nodes. This reveals the existence of higher-order interactions, where the influence of one gene on another is modulated by other genes, consistent with the phenomenon of environment-mediated interactions. This corrected formula reduced prediction error by 59.98% and provided a more accurate model form, demonstrating ND2's ability to reveal scientific insights beyond current understanding.

## Framework Diagram
> ![framework](../images/Neural-discovery-4-network-dynamics.png)

**Framework Workflow Description**:

1. Design Network Dynamics Operators: Introduce source operators, target operators, and aggregation operators to transform the expression of high-dimensional network dynamics into a one-dimensional form independent of network size, thereby reducing the search space from super-exponential O((nd)^nl) to O(d^l).
2. Pre-train NDformer Neural Network: Train the NDformer using a large-scale dataset (1 million samples) containing randomly generated network dynamics formulas, synthetic network structures, and corresponding node activity data, enabling it to learn the ability to predict formula symbols from network structure and node activity.
3. NDformer-guided Symbolic Search: Combine with Monte Carlo Tree Search (MCTS), using the symbol probability distribution provided by NDformer to guide the search process, generate candidate formulas, and evaluate their accuracy and simplicity via a reward calculator.
4. Formula Evaluation and Optimization: Iteratively optimize the search strategy based on reward feedback, ultimately outputting accurate and concise dynamical formulas, applicable to synthetic systems, empirical natural systems (e.g., gene regulation and microbial communities), and social systems (e.g., epidemic spread).

## Challenges and Limitations of Existing Work
> 1) Explosion of the high-dimensional network dynamics search space: Traditional symbolic regression methods are primarily designed for non-networked systems, and the search space grows super-exponentially with network dimension n (O((nd)^nl)), rendering existing methods ineffective for complex network systems. For example, methods like SINDy rely on predefined function libraries, limiting the ability to discover unseen dynamics, while genetic programming-based methods struggle to incorporate prior knowledge and face exploration bottlenecks.
>
> 2) Lack of dedicated methods for network dynamics: Existing symbolic regression techniques typically ignore the interaction structure between nodes and cannot capture dynamic patterns unique to networks. Although Sparse Identification of Nonlinear Dynamics (SINDy) has been applied to network dynamics identification, it relies on library functions and may face underdetermined problems when processing high-dimensional data, limiting its applicability in scenarios lacking prior knowledge.
>
> 3) Insufficient computational efficiency and generalization ability: Traditional methods are time-consuming when searching for network dynamics formulas and struggle to generalize to different network structures or noise conditions. For example, experiments show that without NDformer guidance, searches rarely recover the target formula within a reasonable time, highlighting the necessity of efficient neural guidance.

## Key Points of the Method Section
> The core of the method is the ND2 framework, which combines network dynamics operators and neural-guided symbolic search to efficiently discover network dynamics formulas.
>
> 1) Design of Network Dynamics Operators: To overcome the challenge of the high-dimensional search space, the authors designed three operators: source operator (φ_s), target operator (φ_t), and aggregation operator (ρ). Inspired by message passing in graph networks, these operators map node-level variables to edge-level, then aggregate back to nodes, making the dynamical formula expression independent of network size n. For example, in the Kuramoto dynamics example, the operators reduce the search space from super-exponential to constant size, regardless of the number of network nodes. This essentially transforms the high-dimensional network problem into an equivalent one-dimensional system, laying the foundation for subsequent symbolic search.
>
> 2) NDformer Neural Network Architecture and Pre-training: NDformer integrates Graph Neural Networks (GNN) and Transformers to encode network structure and node activity data. The pre-training phase uses a large-scale synthetic dataset containing randomly generated dynamical formulas, various network types (e.g., Erdős–Rényi, Watts–Strogatz), and node activities (simulating low-dimensional attractors based on Gaussian Mixture Models). NDformer learns to predict formula symbols given the context (network structure and node activity), thereby capturing underlying dynamical patterns. After pre-training, NDformer can accelerate symbolic search by three orders of magnitude, e.g., achieving a 58x speedup in FitzHugh–Nagumo dynamics.
>
> 3) Neural-guided Symbolic Search Algorithm: The search process combines NDformer and Monte Carlo Tree Search (MCTS). NDformer provides a probability distribution for each symbol step, guiding MCTS to prioritize promising symbol combinations. Candidate formulas are evaluated by a reward calculator, generating rewards based on accuracy and simplicity to further optimize the search. Compared to classical MCTS, ND2 uses neural guidance to avoid blind exploration and improve efficiency. This method accurately recovers all ten benchmark dynamics in synthetic systems and corrects existing models in empirical systems, demonstrating its robustness and generalization ability.

## Most Impressive Point
> The most impressive aspect is ND2's ability to reduce the high-dimensional network dynamics search space to a one-dimensional problem independent of network size, achieved through innovative network dynamics operators, fundamentally addressing the scalability challenge of symbolic regression in complex systems.

## Inspiration for Us
> This work inspires us that combining the pattern recognition capabilities of neural networks with the interpretability of symbolic regression can effectively and automatically discover interpretable mathematical models from high-dimensional data, especially in the field of complex systems lacking first-principles knowledge.

## Ease of Idea Conception
> The idea has moderate difficulty, as it requires deep integration of graph neural networks, Transformers, and symbolic search techniques, but the core insights—dimensionality reduction through operators and neural guidance—are conceptually clear and innovative.

## Degree of Pioneering
> It is highly pioneering, as it is the first symbolic regression method specifically designed for complex network systems, filling a technical gap in this field.

## Relevance to Hot Topics
> It belongs to a hot topic area, combining neural-symbolic AI, complex systems science, and data-driven discovery, aligning with the frontier trends of current computational science.

## Other Points to Add (Optional)
> 1) The method is robust under noise and missing edge conditions, capable of recovering dynamics at signal-to-noise ratios as low as -10 dB or with up to 45-50% missing edges.
> 2) ND2 demonstrates generalization ability across different network structures (e.g., heterogeneous networks and community-structured networks), even if these structures were unseen during pre-training.
> 3) In the epidemic spread case, it was found that dynamics at different spatial scales share the same power-law node correlation distribution, revealing cross-scale common patterns.

## Connections to Other Papers (Optional)
> It is related to Sparse Identification of Nonlinear Dynamics (SINDy) and genetic programming-based symbolic regression (e.g., PySR), but ND2 is specifically designed for network dynamics, avoiding the library function limitations of SINDy and the search space explosion of traditional methods.

## Remaining Limitations (Future Work)
> Main limitations include: NDformer pre-training relies on synthetic data, which may not cover all real-world dynamical patterns; the method requires further validation for extremely high-dimensional or time-varying networks; although computational cost is reduced, it may still be high for very large networks. Future work could extend to dynamic network structures, multimodal data integration, and enhanced robustness under noise and missing data.
