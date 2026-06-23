# [Large Language Models Improve Search Algorithms] - [ICLR] - [2024] - [Large Language Models as Optimizers]

*Paper download link: [https://openreview.net/forum?id=Bb4VGOWELI](https://openreview.net/forum?id=Bb4VGOWELI)*

*Code open-sourced: [https://github.com/google-deepmind/opro](https://github.com/google-deepmind/opro)*

## Summary in One Sentence
> This paper proposes OPRO (Optimization by PROmpting), a method that leverages Large Language Models (LLMs) as optimizers. It describes optimization problems in natural language and iteratively generates new solutions based on historical optimization trajectories, demonstrating its effectiveness on mathematical optimization and prompt optimization tasks.

## Innovation Contribution in One Sentence
> It is the first to systematically employ LLMs as general-purpose optimizers, achieving black-box optimization through natural language interaction, and significantly outperforming human-designed prompts on prompt optimization tasks, providing a new paradigm for gradient-free optimization.

## An Example Illustrating the Innovation
> A specific innovation example is demonstrated in the prompt optimization task. Traditional prompt engineering relies on manual trial and error, whereas OPRO automates this process via a meta-prompt. For instance, on the GSM8K mathematical reasoning task, OPRO uses PaLM 2-L as the optimizer. The meta-prompt contains historically generated instructions and their training accuracies (e.g., "Let’s figure it out!" scored 61), along with task examples (e.g., math problem input-output pairs). Based on this context, the optimizer LLM generates a new instruction such as "Take a deep breath and work on this problem step-by-step," which achieves 80.2% accuracy on the test set, an improvement of over 8% compared to the human-designed "Let’s think step by step" (71.8%). This showcases how LLMs can identify patterns from optimization trajectories without explicit gradients or complex search algorithms, discovering high-performance prompts solely through natural language interaction.

## Framework Diagram
> ![framework](../images/OPRO.png)

**Framework Workflow Description**:

1. Construct Meta-Prompt: Combine the optimization problem description, historical solutions and their scores (sorted in ascending order), and task examples (e.g., input-output pairs for prompt optimization) into a natural language prompt, serving as input to the optimizer LLM.
2. Generate New Solutions: Based on the meta-prompt, the optimizer LLM generates multiple candidate solutions (e.g., new linear regression coefficients, traveling salesman paths, or prompt instructions), balancing exploration and exploitation by adjusting the sampling temperature.
3. Evaluate Solutions: Use the objective function (e.g., mean squared error, path length, or training accuracy) to evaluate the performance score of the new solutions, forming solution-score pairs.
4. Update Meta-Prompt: Add the new solutions and their scores to the historical optimization trajectory, replacing or sorting them to maintain context length, providing updated context for the next optimization round.
5. Iterative Optimization: Repeat the generate-evaluate-update steps until no better solution can be generated or the maximum number of steps is reached, finally outputting the solution with the highest score in the history.

## Challenges and Limitations of Existing Work
> 1) Limitations of Traditional Optimization Methods: Existing work, such as gradient-based algorithms, faces challenges in gradient-free scenarios, while heuristic methods (e.g., genetic algorithms) require customization for specific problems and lack generality. In prompt optimization, human-designed prompts rely on trial and error, are inefficient, and struggle to find optimal solutions; existing automatic prompt generation methods (e.g., editing based on natural language feedback) typically modify only a single prompt or require semantic consistency, failing to fully leverage the complete optimization trajectory for systematic exploration.
>
> 2) Underexplored Potential of LLMs for Optimization: Although LLMs excel in natural language understanding, research on their use as general-purpose optimizers is insufficient. Prior work mainly focuses on LLM applications in specific tasks (e.g., code generation or question answering), without systematically exploring their ability to handle continuous and discrete optimization problems through natural language descriptions, especially balancing exploration and exploitation in black-box settings.
>
> 3) Technical Implementation Challenges: During optimization, LLMs are sensitive to context; low-quality solutions can affect generation stability. Additionally, the context window length limits the description of large-scale problems (e.g., high-dimensional linear regression or multi-node traveling salesman problems), causing optimization to easily fall into local optima or fail to converge. These factors restrict the direct application of OPRO in complex scenarios.

## Key Points of the Method Section
> 1) Core Design of the OPRO Framework: The core of OPRO is using an LLM as the optimizer, with its method flow based on iterative prompting. At each step, the optimizer LLM receives a meta-prompt containing two key pieces of information: the optimization problem description (in natural language, including the objective function and constraints) and the optimization trajectory (historical solutions and their scores, sorted in ascending order). For example, in prompt optimization, the meta-prompt provides task examples (e.g., math problem input-output pairs) and meta-instructions (e.g., "Generate a new instruction that achieves higher accuracy"). The LLM generates new solutions based on this context, and then an evaluator (e.g., another LLM or a mathematical function) computes the scores. The new solution-score pairs are added back to the meta-prompt to update the trajectory. The entire process requires no gradient computation, achieving black-box optimization solely through natural language interaction.
>
> 2) Key Modules and Strategies: The method involves several key modules to enhance performance. The meta-prompt design allows the LLM to understand the task and leverage historical patterns; the solution generation phase improves stability by generating multiple solutions (e.g., up to 8 per step) and balances exploration and exploitation by adjusting the sampling temperature (low temperature encourages exploiting good solutions, high temperature promotes exploring new regions). In prompt optimization, position insertion strategies (e.g., Q_begin, Q_end, A_begin) are introduced to adapt to different LLMs (pre-trained or instruction-tuned). The management of the optimization trajectory retains only high-scoring solutions to save context length, ensuring the LLM can focus on promising directions.
>
> 3) Application Validation and Optimization Methods: The paper validates the method through two types of tasks. In mathematical optimization, for linear regression (continuous optimization) and the traveling salesman problem (discrete optimization), OPRO demonstrates on small-scale problems that LLMs can start from random initial solutions, identify descent directions through the trajectory in the meta-prompt, and gradually approach the global optimum, sometimes matching or surpassing handcrafted heuristics (e.g., nearest neighbor insertion). In prompt optimization, the main application is maximizing task accuracy. OPRO, using different LLMs as optimizers and evaluators on benchmarks like GSM8K and Big-Bench Hard, shows that optimized prompts significantly outperform human-designed prompts (e.g., an improvement of up to 8% on GSM8K). The optimization method emphasizes a zero-shot setting, requiring only a few training examples to compute the objective value, reflecting the method's generality and efficiency.

## Most Impressive Point
> The most impressive point is that OPRO demonstrates the potential of LLMs as general-purpose optimizers. By merely using natural language prompts and in-context learning, it can handle diverse tasks ranging from continuous mathematical optimization to discrete combinatorial optimization, without any gradient information or problem-specific algorithms. This opens a new path in black-box optimization scenarios.

## Inspiration for Us
> The inspiration for us is that the in-context learning capability of LLMs can be extended to automate optimization processes. This encourages exploring similar methods in gradient-free or complex problem domains (e.g., automatic prompt engineering, hyperparameter tuning, or algorithm design), leveraging natural language interaction to lower the barrier to optimization.

## Ease of Idea Conception
> The idea is of medium difficulty. The core concept of using LLMs as optimizers is intuitive, but the systematic implementation involves details such as meta-prompt design and exploration-exploitation balance, requiring a deep understanding of LLM capabilities and optimization principles, making it non-trivial.

## Degree of Novelty
> It is highly novel. It is the first to systematically establish LLMs as a general-purpose optimizer framework and empirically validate it on multiple tasks, providing a new paradigm for natural language-driven optimization.

## Relevance to Current Hot Topics
> It belongs to a hot research area, combining large language models and optimization algorithms, aligning with current research trends on new LLM applications and automated prompt engineering.

## Additional Points to Note (Optional)
> 1) The experimental setup uses various LLM combinations (e.g., PaLM 2-L, GPT series), demonstrating the model-agnostic nature of the method, but performance differences indicate that the optimizer LLM's capability affects results; for example, GPT-4 performs better than other models on the traveling salesman problem.
>
> 2) The paper mentions limitations, such as the context window restricting large problem sizes and the tendency to fall into local optima on rugged optimization landscapes, suggesting future improvements in meta-prompt compression or integration of external search strategies.
>
> 3) The code is open-sourced on GitHub, facilitating reproduction and extension, but reliance on API access may limit practical deployment, requiring consideration of cost and control.

## Connections to Other Papers (Optional)
> It is related to automatic prompt generation work, such as Zhou et al. (2022b) on zero-shot prompt generation and Pryzant et al. (2023) on natural language feedback editing. However, OPRO distinguishes itself by leveraging the complete optimization trajectory for iterative optimization. In mathematical optimization, it compares traditional heuristic algorithms (e.g., nearest neighbor insertion) and neural network-based TSP methods, highlighting its advantage of requiring no training.

## Remaining Shortcomings (Future Work)
> Main shortcomings include: the context length limitation hinders application to large-scale problems; optimization stability is affected by initial solutions and LLM sensitivity, potentially leading to variance; and it easily falls into local optima on complex landscapes. Future work could explore meta-prompt compression techniques, integrate external search algorithms (e.g., evolutionary strategies) to enhance exploration, extend to higher-dimensional or dynamic optimization tasks, and investigate more efficient evaluation strategies to reduce computational costs.
