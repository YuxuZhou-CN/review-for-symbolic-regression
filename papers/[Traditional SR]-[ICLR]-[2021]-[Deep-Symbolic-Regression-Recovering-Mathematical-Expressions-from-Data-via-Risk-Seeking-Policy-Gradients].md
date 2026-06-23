# [Traditional SR]-[ICLR]-[2021]-[Deep Symbolic Regression: Recovering Mathematical Expressions from Data via Risk-Seeking Policy Gradients]

*Paper download link: [https://doi.org/10.48550/arXiv.1912.04871](https://doi.org/10.48550/arXiv.1912.04871)*

*Code open source: [https://github.com/dso-org/deep-symbolic-optimization?utm_source=openai](https://github.com/dso-org/deep-symbolic-optimization?utm_source=openai)*

## Summary in One Sentence
> This paper proposes a deep symbolic regression method based on risk-seeking policy gradients, using a recurrent neural network to generate a distribution over mathematical expressions and training the network by optimizing the best performance rather than the expected performance, outperforming multiple baselines including Eureqa on benchmark tests.

## Summary of Innovation and Contribution in One Sentence
> Contributions include: a new symbolic regression method that outperforms multiple baselines; an autoregressive generative modeling framework that optimizes hierarchical, variable-length objects; and a risk-seeking policy gradient objective that optimizes the best performance rather than the average performance.

## An Example Illustrating the Innovation of This Paper
> The innovation of this paper lies in proposing the risk-seeking policy gradient to address the "expectation problem" in symbolic regression. Traditional policy gradient methods optimize the expected value of the reward, but in tasks like symbolic regression, the final performance is typically determined by the few best samples found during training. For example, on the Nguyen benchmark, DSR uses the risk-seeking policy gradient, computing the gradient using only the top ε proportion of samples in each batch whose rewards are above the (1-ε) quantile (e.g., ε=0.05), thereby focusing on improving the performance of the best samples. This approach contrasts with the risk-averse optimization of Conditional Value at Risk (CVaR), which focuses on the worst-case scenario. Through this optimization, DSR achieves higher exact recovery rates on multiple benchmarks, demonstrating its effectiveness in improving best-case performance.

## Framework Diagram
> ![framework](../images/deepSR_recovering_expression_via_RSPG.png)

**Framework Workflow Description**:

1. Expression Generation: A recurrent neural network (RNN) is used to sample mathematical expressions in an autoregressive manner. Expressions are represented as pre-order traversal sequences, and in-situ constraints are applied during sampling to ensure syntactic validity.
2. Constant Optimization: Non-linear optimization (e.g., BFGS) is performed on constant placeholders contained in the sampled expressions to maximize the reward function, improving the fit of the expression to the data.
3. Reward Calculation: The expression is instantiated, and the Normalized Root Mean Square Error (NRMSE) is calculated, which is then transformed into a bounded reward via a compression function to evaluate expression quality.
4. Risk-Seeking Policy Gradient Training: The (1-ε) quantile is calculated based on the batch sample rewards. Only samples with rewards above this threshold are used to compute the gradient. The RNN parameters are updated via gradient ascent to optimize the best performance.
5. Best Expression Update: The best-fitting expression found during training is continuously tracked and updated, and this expression is finally output as the result.

## Challenges in This Paper and Limitations of Existing Work
> 1) Limitations of Traditional SR Methods: Methods based on genetic programming (GP) (e.g., Eureqa), while effective, suffer from poor scalability and sensitivity to hyperparameters. GP typically requires post-hoc rejection of evolutionary operations that violate constraints, which can degrade performance. Furthermore, GP optimizes the average fitness of the population rather than focusing on finding the best individual, which does not align with the ultimate goal of symbolic regression.
>
> 2) Problems with Existing Deep Learning Methods: Some deep learning methods have been attempted for symbolic regression but have flaws. For instance, GrammarVAE optimizes in a latent space but struggles to recover expressions exactly and may generate invalid syntax; the method by Sahoo et al. uses symbolic operators as neural network activation functions but requires simplifying the search space, thereby failing to learn certain simple expression classes (e.g., √x or sin(x/y)). These methods do not fully leverage the representational power of deep learning.
>
> 3) The Expectation Problem and Mismatch in Optimization Objective: In fields like symbolic regression, neural architecture search, and program synthesis, final performance is measured by a single or a few best samples found during training. However, traditional policy gradient methods optimize the expected reward, leading to a disconnect between the objective and the evaluation metric. Existing work, such as the priority queue training by Abolafia et al., is only applicable to environments with deterministic dynamics and rewards, lacking generality.

## Key Points from the Method Section
> 1) Expression Generation and RNN Architecture: DSR uses a recurrent neural network (RNN) as an autoregressive generative model, representing mathematical expressions as pre-order traversal sequences. At each time step, the RNN outputs a categorical distribution over a token library (e.g., {+, -, ×, ÷, sin, x, constant}), from which a token is sampled to build the expression. To capture the hierarchical structure, the RNN's input includes not only the previously sampled token but also representations of the parent and sibling nodes (using a null token for missing cases). This method allows for generating variable-length, hierarchical expression trees while ensuring syntactic validity through in-situ constraints (e.g., limiting expression length, avoiding invalid combinations), without the need for post-hoc sample rejection.
>
> 2) Reward Function and Constant Optimization: After expression instantiation, the Normalized Root Mean Square Error (NRMSE) is calculated for the fit, and it is transformed into a bounded reward via a compression function R(τ) = 1/(1 + NRMSE). If the expression contains constant placeholders, a non-linear optimization algorithm (e.g., BFGS) is used to internally optimize these constants to maximize the reward. This step combines the discrete structure search of symbolic regression with continuous parameter optimization, enhancing the expression's fitting capability.
>
> 3) Risk-Seeking Policy Gradient Training: The core innovation of DSR is the risk-seeking policy gradient, which aims to optimize the best performance rather than the average performance. The objective function J_risk(θ; ε) is defined as the conditional expectation of rewards above the (1-ε) quantile. Gradient estimation is achieved via Monte Carlo sampling: N expressions are sampled from the current policy, rewards are calculated, and the empirical (1-ε) quantile R_ε is determined. Only the top ε proportion of samples with rewards above R_ε are used to compute the gradient. The gradient formula is ∇_θ J_risk ≈ (1/(εN)) Σ [R(τ^(i)) - R_ε] · 1_{R(τ^(i)) ≥ R_ε} ∇_θ log p(τ^(i)|θ). Additionally, a maximum entropy reward is added to encourage exploration. This method is highly general and can be applied to any stochastic policy gradient algorithm that uses batch training.

## Most Impressive Point
> The most impressive point is the proposal and effectiveness of the risk-seeking policy gradient. It directly addresses the core problem in symbolic regression that "final performance is determined by the best samples." By optimizing the conditional expectation rather than the overall expectation, it significantly improves the exact recovery rate on benchmark tests. The generality of this method makes it applicable not only to symbolic regression but also extensible to other reinforcement learning environments, demonstrating profound algorithmic insight.

## Inspiration for Us
> The inspiration for us is: when combining deep learning with symbolic regression, one can leverage the representational power of neural networks through a "large model searching for small models" framework while maintaining the interpretability of the results. Furthermore, when designing the optimization objective, careful consideration should be given to the final evaluation metric to avoid the expectation problem. The risk-seeking policy gradient provides a new optimization approach for similar tasks.

## Is the Idea Easy to Conceive?
> The idea is moderately difficult. Using an RNN to generate expressions and applying policy gradients is an intuitive extension, but proposing the risk-seeking policy gradient to solve the expectation problem requires deep domain insight and theoretical derivation, reflecting a high level of innovation.

## Is It Pioneering?
> It is highly pioneering. Although using RNNs for symbolic regression has been explored before, this paper is the first to systematically propose the risk-seeking policy gradient and construct a complete framework that surpasses multiple strong baselines including Eureqa on benchmark tests, providing a new direction for the field of symbolic regression.

## Is It a Hot Topic?
> It is a hot topic. Symbolic regression, as an important direction in interpretable machine learning and AutoML, has gained attention in recent years; combining it with deep learning and reinforcement learning is a cutting-edge hotspot. This paper's publication at ICLR 2021 reflects its timeliness and impact.

## Other Points to Add (Optional)
> 1) Rigorous Experimental Design: The paper conducted comprehensive evaluations on the Nguyen benchmark suite, using 100 random seeds to ensure statistical significance, and compared against multiple baselines including commercial software, making the results convincing.
>
> 2) Flexible Constraint Handling: The framework supports applying various constraints in-situ (e.g., expression length limits, avoiding invalid operator combinations), which is more efficient than GP's post-hoc rejection, and experiments show that constraints improve performance.
>
> 3) Open-Source Code: The authors made the source code publicly available on GitHub, promoting the reproducibility of the method and subsequent research.

## Connections to Other Papers (Optional)
> It is related to Neural Architecture Search (NAS) and program synthesis, as they all involve using RNNs and reinforcement learning to search for discrete objects. It specifically compares Priority Queue Training (PQT) by Abolafia et al. and standard policy gradients (VPG) as baselines to highlight the advantages of the risk-seeking policy gradient.

## Remaining Limitations (Future Work)
> 1) Computational Cost: Although reward calculation is efficient, RNN training and constant optimization may still require a large number of expression evaluations (e.g., 2 million), which may limit scalability for very complex problems.
>
> 2) Expression Complexity Limits: The framework limits expression length to between 4 and 30, which may prevent capturing very long or deeply nested expressions, although this helps maintain interpretability.
>
> 3) Future Work: Possible explorations include more complex RNN architectures or attention mechanisms to better capture expression structure; extending the method to multi-output or dynamical systems; and further theoretical analysis of the convergence properties of the risk-seeking policy gradient.
