# [Traditional SR] - [ICLR] - [2024] - [Reinforcement Symbolic Regression Machine]

*Paper download link: [https://openreview.net/forum?id=PJVUWpPnZC](https://openreview.net/forum?id=PJVUWpPnZC)*

*Code open source: [https://github.com/intell-sci-comput/RSRM](https://github.com/intell-sci-comput/RSRM)*

## Summary in One Sentence
> RSRM proposes a reinforcement learning symbolic regression machine that combines double Q-learning, Monte Carlo tree search, and modulated subtree discovery to discover complex mathematical equations from sparse data.

## Innovation Contribution in One Sentence
> Through a collaborative search strategy of double Q-learning and MCTS, along with a modulated subtree discovery module for handling symmetry and long equations, RSRM achieves state-of-the-art performance in symbolic regression tasks.

## Example Illustrating the Innovation
> One of RSRM's innovations lies in its modulated subtree discovery module, which can identify specific patterns in equations, thereby simplifying the search process. For example, when the search process finds that both eˣ − x and eˣ + x perform well, the module infers that the equation has the form eˣ ± f(x), where A = exp(x) is the fixed part and f(x) is the learnable part. This pattern recognition allows the system to adopt a divide-and-conquer strategy, first determining the fixed part A, then focusing the search on the remaining part f(x), effectively handling long and complex equations. This approach not only reduces the complexity of the search space but also improves the discovery efficiency for equations with symmetry or repetitive structures, demonstrating how structural decomposition can address the combinatorial explosion problem in symbolic regression.

## Framework Diagram
> ![framework](../images/RSRM.png)

**Framework Workflow Description**:

1. Data Preprocessing: Input function data, use the parity detection module to determine if the equation has symmetry, and perform corresponding preprocessing to simplify subsequent searches if it does.
2. Reinforcement Learning Guided Search: Use double Q-learning and Monte Carlo tree search to collaboratively explore the expression tree, generating candidate mathematical expressions through greedy selection and simulation rewards.
3. Modulated Subtree Discovery: Analyze the best-performing expressions, identify common patterns (such as A ± f(x), A × f(x), A^f(x)), and define new search forms based on these to enhance representational capacity.
4. Genetic Programming Tuning: Use genetic programming to further optimize and refine the discovered expressions, improving the expression tree through mutation and recombination.
5. Form Update and Iteration: Update the form library in the modulated subtree discovery module based on newly discovered equations, forming a self-reinforcing loop that continuously improves search efficiency.

## Challenges and Limitations of Existing Work
> 1) Traditional symbolic regression methods face bottlenecks when the search space tends towards infinity and the underlying mathematical formulas are complex. For example, sparse regression-based methods (e.g., SINDy) rely on a predefined library of candidates, limiting their ability to handle equations with unknown combinatorial structures; genetic programming methods are sensitive to parameter settings, leading to unstable results; and deep learning methods (e.g., EQL, SymbolicGPT) are prone to overfitting when generating long and complex equations, and optimizing sparse networks to extract concise equations is challenging.
>
> 2) Existing methods are inefficient in exploring discrete search spaces and struggle to effectively discover high-quality expressions. Although reinforcement learning methods (e.g., DSR) can use recurrent neural networks to generate expressions, they are still insufficient when dealing with symmetry and long equations; the search process may fall into local optima and lacks an overall understanding of the equation distribution.
>
> 3) In symbolic regression tasks, equations often have complex hierarchical structures and patterns, but existing work lacks systematic mechanisms to identify and utilize these structures. For example, many methods fail to effectively handle equation symmetry or common mathematical forms, leading to lengthy search processes that are prone to missing optimal solutions, limiting their effectiveness in real scientific data applications.

## Key Method Details
> The core method of RSRM is based on the collaboration of three key modules: the Monte Carlo tree search agent, the double Q-learning block, and the modulated subtree discovery block. These modules together implement a hierarchical reinforcement learning-guided search process aimed at efficiently exploring the expression tree space and discovering complex mathematical equations.
>
> 1) The Monte Carlo tree search agent is responsible for exploring the optimal mathematical expression tree composed of predefined mathematical operators and variables. This method adopts a hierarchical traversal strategy, prioritizing the search of higher-level nodes in the expression tree, as these nodes have a greater impact on the overall structure. The search process includes four steps: selection, expansion, simulation, and backpropagation. The selection phase uses a greedy strategy to choose the child node with the highest current reward; the expansion phase uses double Q-learning to estimate the initial probability of child nodes; the simulation phase trains the double Q-learning by randomly completing the current tree and calculating rewards; the backpropagation phase feeds the reward back to the parent node to update the search tree. This strategy ensures that search resources are concentrated in more promising areas, improving exploration efficiency.
>
> 2) The double Q-learning block reduces the feasible search space of MCTS through two independent Q-value functions. During training, the two structures train each other with a random 50% probability, avoiding the Q-value overestimation problem and thus more accurately understanding the reward distribution. The reward function is designed based on the root mean square error, encouraging the generation of concise and accurate expressions. The formula is R = ηˡ / (1 + √Σ(yᵢ − ŷᵢ)²), where η is a discount factor to promote conciseness, and l is the number of nodes in the expression tree. The simulation reward mechanism randomly completes the entire expression tree each time a token is generated and feeds the calculated reward back to the double Q-learning for training, avoiding over-learning of top-level nodes and initially filtering out irrelevant nodes.
>
> 3) The modulated subtree discovery block heuristically learns and defines new mathematical operators to enhance the representational capacity of the expression tree. This module identifies three specific search forms: A ± f(x), A × f(x), and A^f(x), where A is a fixed form and f(x) is the learnable part. For example, when it is found that both eˣ − x and eˣ + x perform well, the module infers the form eˣ ± f(x), thus using a divide-and-conquer algorithm to search for the equation step by step. Additionally, the module uses additive splitting techniques to convert formulas into string expressions, expanding them into sums of simple expressions and storing them in a dictionary for analysis. This helps handle symmetry and long equations, reducing search difficulty. Parameter optimization uses the BFGS algorithm, with Gaussian random numbers as initial points, to minimize the error between predicted and true values.

## Most Impressive Point
> The most impressive aspect of RSRM is its reinforcement learning framework that tightly integrates double Q-learning with Monte Carlo tree search. This synergy not only effectively reduces the search space but also avoids overfitting through the simulation reward mechanism. The innovation of the modulated subtree discovery module lies in its ability to automatically identify mathematical patterns in equations (such as symmetry and common forms), thereby decomposing complex problems into more manageable subproblems, significantly enhancing the discovery capability for long equations and complex structures.

## Inspiration for Us
> RSRM provides us with a paradigm for combining reinforcement learning with traditional symbolic regression techniques, inspiring us that when dealing with discrete search space problems, efficiency can be improved through hierarchical search strategies and pattern recognition modules. The idea of modulated subtree discovery can be applied to other machine learning tasks requiring structural decomposition, such as program synthesis or automated theorem proving, by identifying repetitive patterns to simplify problem-solving.

## Ease of Idea Conception
> The conception of the idea is of moderate difficulty, as it requires a deep understanding of the challenges in symbolic regression (such as search space explosion and complex equation handling) and skillfully combining double Q-learning and MCTS from reinforcement learning with traditional genetic programming and pattern discovery. Although individual components (such as MCTS or Q-learning) are well-established in their respective fields, integrating them into a collaborative framework and designing effective reward functions and modulation modules requires cross-domain insight and experimental validation.

## Novelty
> It has high novelty. RSRM is the first to propose a complete reinforcement learning symbolic regression machine combining double Q-learning, MCTS, and modulated subtree discovery, particularly introducing an innovative pattern recognition mechanism for handling symmetry and long equations. Compared to existing methods, it offers new ideas in search strategy and structural decomposition and demonstrates state-of-the-art performance on multiple benchmarks.

## Relevance to Current Hot Topics
> It belongs to a current hot topic. Symbolic regression, as an important branch of interpretable machine learning, has received widespread attention in recent years, especially in scientific discovery and physical modeling. The application of reinforcement learning in symbolic regression is a research frontier. By combining multiple reinforcement learning techniques, RSRM follows the trend of integrating deep learning with traditional symbolic methods, aligning with the current demand for efficient and interpretable models.

## Other Points to Add (Optional)
> 1) The paper details the design of the reward function, emphasizing the promotion of expression conciseness through the discount factor η. This helps avoid overfitting and enhances model interpretability, but in practical applications, the η value may need to be adjusted according to the specific task to balance accuracy and conciseness.
>
> 2) The parameter optimization part uses the BFGS algorithm with Gaussian random initial points, which improves the stability of parameter estimation, but it may be sensitive to initial values. Future work could explore more robust optimization strategies or adaptive initialization methods.
>
> 3) The modulated subtree discovery module only handles three specific forms (A ± f(x), A × f(x), A^f(x)). Although effective, it may not cover all mathematical patterns. Extending this module to recognize more complex forms (such as nested functions or differential equations) could further enhance the model's generalization ability.

## Connections to Other Papers (Optional)
> RSRM is related to various symbolic regression methods: It draws on the expression tree optimization idea of genetic programming (GP) but avoids GP's parameter sensitivity through reinforcement learning; compared to deep learning methods like EQL and SymbolicGPT, RSRM does not use deep neural networks, thus mitigating overfitting; compared to reinforcement learning methods like DSR and SPL, RSRM introduces double Q-learning and modulated subtree discovery, providing more efficient search and structural processing capabilities. The paper also mentions methods like AIFeynman, NGGP, and Transformer-based approaches in the background, but RSRM innovates upon these foundations through its unique module combination.

## Remaining Limitations (Future Work)
> The main limitations of RSRM include: The modulated subtree discovery module currently only supports three predefined forms and may not handle more complex mathematical structures, such as higher-order differential or integral equations; the search process relies on a predefined set of operators, limiting the ability to discover entirely new mathematical concepts; the experiments are mainly conducted on synthetic benchmark datasets, and the generalization performance on real-world scientific data requires further validation. Future work could expand the modulation module to recognize more patterns, integrate domain knowledge to constrain the search space, and explore applications on larger-scale or noisy data, while also considering incorporating deep learning components (such as pre-trained models) to improve initial search efficiency.
