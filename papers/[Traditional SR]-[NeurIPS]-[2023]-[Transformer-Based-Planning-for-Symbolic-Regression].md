# [Traditional SR] - [NeurIPS] - [2023] - [Transformer-Based Planning for Symbolic Regression]

*Paper download link: [https://proceedings.neurips.cc/paper_files/paper/2023/hash/8ffb4e3118280a66b192b6f06e0e2596-Abstract-Conference.html](https://proceedings.neurips.cc/paper_files/paper/2023/hash/8ffb4e3118280a66b192b6f06e0e2596-Abstract-Conference.html)*

*Code open-source: [https://github.com/deep-symbolic-mathematics/TPSR](https://github.com/deep-symbolic-mathematics/TPSR)*

## One-Sentence Summary
> This paper proposes TPSR, a symbolic regression method that integrates Monte Carlo Tree Search planning into the decoding process of a pre-trained Transformer, incorporating non-differentiable validation feedback such as fitting accuracy and complexity during equation generation.

## One-Sentence Summary of Innovation
> By combining a pre-trained Transformer with MCTS look-ahead planning and designing a reward function that balances fitting and complexity, it significantly improves the accuracy and generalization of symbolic regression.

## An Example Illustrating the Innovation
> The innovation of TPSR lies in combining MCTS planning with a pre-trained Transformer to optimize equation generation in real-time during decoding. For example, traditional Transformer methods (e.g., E2E) use beam search or sampling decoding, relying solely on the pre-trained model's token-level probabilities to generate candidate equations, then selecting the best solution based on fitting metrics after generation. This ignores performance feedback during the generation process. In contrast, TPSR performs look-ahead search via MCTS at each token generation step: it uses the pre-trained model to provide top-k candidate tokens (expansion phase), then simulates completing the equation with beam search (evaluation phase), calculates a reward including NMSE fitting error and complexity penalty (e.g., Equation 2), and backpropagates to update Q-values in the search tree. This guides the model toward equations with high reward (i.e., high accuracy, low complexity) during generation. This mechanism allows the model to dynamically adjust the generation path, avoiding local optima, and experiments show it significantly outperforms traditional decoding strategies on multiple benchmark datasets.

## Framework Diagram
> ![framework](../images/TPSR.png)

**Framework Workflow Description**:

1. State Representation and Action Selection: The equation generation is modeled as an MDP, where the current partial sequence is the state, and selecting the next token from the vocabulary is the action. The P-UCB criterion balances exploiting the pre-trained model's probabilities and exploring unvisited nodes.
2. Expansion and Candidate Generation: For nodes not fully expanded, child nodes are selected from the top-k high-probability tokens of the pre-trained Transformer, ensuring the generation of valid equations in prefix notation.
3. Simulation and Evaluation: For newly expanded partial equations, the pre-trained Transformer is invoked for beam search (beam size b) to generate complete equation candidates, and a reward is calculated (based on fitting NMSE and complexity).
4. Backpropagation and Update: The highest reward from the simulation is backpropagated to all state-action pairs along the path, updating Q-values to guide subsequent searches. This iteration repeats until generation ends.
5. Cache Optimization: Top-k caching and sequence caching mechanisms store computed token probabilities and complete equations, reducing redundant computation and improving inference efficiency.

## Challenges and Limitations of Existing Work
> 1) Limitations of Traditional SR Methods: Traditional methods like genetic programming lack large-scale pre-trained prior knowledge, requiring a search from scratch for each dataset, leading to high computational cost, slow convergence, and susceptibility to overfitting or parameter sensitivity. These methods have low exploration efficiency in complex function spaces and struggle to balance fitting accuracy with model complexity.
>
> 2) Shortcomings of Pre-trained Transformer Methods: Recent pre-trained Transformer-based symbolic regression models (e.g., E2E, NeSymReS) leverage synthetic data for pre-training and can quickly generate equation sequences. However, their training objective is derived from token-level cross-entropy loss for text generation, ignoring the core goals of symbolic regression (e.g., fitting accuracy and equation complexity). Although beam search or sampling decoding generates multiple candidate equations, followed by constant optimization and selection based on fitting metrics, the generation process itself receives no performance feedback. This leads to generated equations that may be similar at the token level but do not meet actual discovery needs.
>
> 3) Insufficient Application of Planning Algorithms in Sequence Generation: In NLP and code generation, planning algorithms (e.g., MCTS) have been used to optimize specific objectives (e.g., code compilability), but the symbolic regression field has not effectively integrated such methods. Existing work lacks a mechanism to incorporate non-differentiable objectives (e.g., fitting error) as external knowledge into the Transformer generation process, limiting further improvements in accuracy and generalization.

## Key Points of the Method Section
> The core of the TPSR method is integrating Monte Carlo Tree Search planning into the decoding process of a pre-trained Transformer to optimize equation generation. The method section details the MCTS-guided equation generation process, reward function design, and efficient implementation mechanisms.
>
> 1) MCTS-Guided Equation Generation Framework: This method models the symbolic regression task as a Markov Decision Process, where the state is the current partial equation sequence, and the action is selecting the next token. MCTS balances exploration and exploitation in the search tree: during expansion, child nodes are selected only from the top-k high-probability tokens of the pre-trained Transformer, ensuring valid equations; during evaluation, beam search simulates completing the equation, and a reward is calculated; finally, Q-values are updated via backpropagation. The key innovation is incorporating the pre-trained model's probability information (Pθ(a|s)) into the P-UCB selection criterion (Equation 1), allowing the search to both leverage prior knowledge and explore new paths.
>
> 2) Reward Function Design: To promote fitting accuracy while controlling complexity, the reward function is defined as r = 1/(1 + NMSE) + λ exp(-l/L), where NMSE measures normalized mean squared error, l is equation complexity (prefix notation sequence length), L is the maximum sequence length, and λ is a hyperparameter balancing the two terms. This design encourages high-accuracy and low-complexity equations, achieving a fitting-complexity trade-off by adjusting λ. Experiments show that λ=0 over-optimizes fitting, leading to high complexity, while λ=0.1 provides the best balance.
>
> 3) Efficient Implementation and Caching Mechanisms: To reduce computational redundancy, TPSR introduces two caching strategies: top-k caching stores the top-k token probabilities for computed states, avoiding repeated retrieval; sequence caching stores already generated complete equations, directly reusing them when states match. These mechanisms significantly reduce inference time, making TPSR faster than traditional GP methods while maintaining performance. The method also details integration with pre-trained Transformers (e.g., E2E models), including encoder-decoder architecture and constant optimization steps.

## Most Impressive Point
> The most impressive aspect is TPSR's successful integration of MCTS planning with a pre-trained Transformer, incorporating non-differentiable validation feedback (e.g., fitting accuracy and complexity) in real-time during decoding. This significantly improves the accuracy and generalization of symbolic regression while retaining the fast inference advantage of Transformers.

## Inspiration for Us
> This work inspires us that in sequence generation tasks, planning algorithms (e.g., MCTS) can integrate external objective feedback into pre-trained models to optimize generation results, providing a transferable framework for other fields (e.g., code generation or scientific discovery).

## Ease of Idea Conception
> The idea is somewhat challenging, as it requires a deep understanding of MCTS and Transformer mechanisms and their effective combination. However, the concept is clear, building on existing work (e.g., planning in NLP) for cross-domain transfer.

## Novelty
> It has strong novelty, being the first to systematically integrate MCTS planning with a pre-trained Transformer in symbolic regression, with a tailored reward function and caching mechanisms, driving methodological innovation.

## Relevance to Current Trends
> It belongs to a hot research direction. The combination of symbolic regression and Transformers is a current frontier, and introducing planning algorithms aligns with the trend of optimizing generated sequences.

## Additional Points (Optional)
> 1) Experimental results show TPSR outperforms baseline methods on multiple benchmark datasets (e.g., SRBench, Feynman), especially in the fitting accuracy-complexity trade-off, but the advantage is smaller on in-domain datasets, indicating that pre-training data matching affects performance.
> 2) The method is model-agnostic and can be applied to other pre-trained SR models (e.g., NeSymReS), enhancing generality.
> 3) The choice of hyperparameter λ significantly impacts results; λ=0.1 is recommended as the default for optimal balance.

## Connections to Other Papers (Optional)
> Related work includes traditional genetic programming methods, pre-trained Transformer symbolic regression models (e.g., E2E, NeSymReS), and the application of planning algorithms in NLP and code generation. This paper builds upon and improves these areas.

## Limitations (Future Work)
> Limitations include: 1) The method depends on the quality of the pre-trained Transformer and synthetic data, potentially limited by the coverage of pre-training data; 2) MCTS search may increase computational overhead, despite caching optimizations, requiring further efficiency improvements for large-scale problems; 3) The hyperparameter λ in the reward function requires tuning, and future work could explore adaptive mechanisms. Future work could extend to more complex equation forms, multi-objective optimization, or combine other planning algorithms to enhance performance.
