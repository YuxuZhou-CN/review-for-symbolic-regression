# [LLM-Augmented Prior]-[ICML]-[2024]-[Automated Statistical Model Discovery with Language Models]

*Paper download link: [https://openreview.net/forum?id=B5906M4Wnd](https://openreview.net/forum?id=B5906M4Wnd)*

*Code open source: [No code](https://github.com/)*

## Summary in One Sentence
> This paper proposes an automated statistical model discovery method based on large language models, which integrates model construction and model criticism into the Box's Loop framework, leveraging language models to generate probabilistic programs and iteratively optimize them based on natural language feedback.

## Summary of Innovation in One Sentence
> The method utilizes the domain knowledge and programming capabilities of language models, without the need for predefined domain-specific languages or manually designed search processes, to achieve automated model discovery in both constrained and open spaces, and can improve expert models based on natural language constraints.

## Example Illustrating the Innovation
> In the open-space probabilistic model discovery experiment, the BoxLM method was applied to the manatee growth curve dataset. When metadata was provided, the language model, based on biological knowledge, generated a probabilistic program for the von Bertalanffy growth function, which is commonly used for modeling animal growth; when metadata was removed, the model instead used a log-transformed polynomial function. Both methods fit the data well, and the language model was able to set prior parameters based on observed data, such as setting asymptotic length based on observed lengths. This demonstrates how language models can flexibly incorporate domain knowledge for modeling and, in the absence of explicit guidance, discover effective models through data-driven methods, showcasing their innovative application in automated model discovery.

## Framework Diagram
> ![framework](../images/BoxLM.png)

**Framework Workflow Description**:

1. Model Construction Step: The language model, based on the dataset, metadata, examples of previous high-scoring programs, and natural language feedback, generates new probabilistic programs as candidate models, utilizing in-context learning and chain-of-thought to improve proposal quality.
2. Model Fitting Step: Automatic inference is performed on the generated probabilistic programs using a probabilistic programming library (e.g., pymc), computing posterior distributions via methods such as Markov Chain Monte Carlo, thereby decoupling modeling from inference.
3. Model Criticism Step: Based on model fitting results (e.g., ELPD LOO scores) and posterior predictive statistics, the language model acts as a critic to generate natural language feedback, summarizing model strengths and weaknesses and proposing directions for improvement.
4. Feedback Update Step: The best program, posterior predictive statistics, and natural language feedback are integrated into the prompt to update the language model's context, guiding the next round of model construction and forming an iterative optimization loop.

## Challenges and Limitations of Existing Work
> 

## Key Points of the Method Section
> The core of the method in this paper is integrating language models into the Box's Loop framework to achieve automated statistical model discovery. The method consists of three key steps: model construction, model fitting, and model criticism, each fully leveraging the capabilities of language models.
>
> 1) Model Construction Step: The language model (e.g., GPT-4V) acts as a proposer, generating probabilistic programs based on multimodal inputs (dataset, metadata, examples of previous high-scoring programs, and natural language feedback). Through in-context learning, the language model learns modeling strategies from examples and uses chain-of-thought to generate intermediate reasoning steps, such as reflecting on data properties, drafting high-level modeling approaches, and hypothesizing tests, thereby improving program quality. The temperature is set to 0.7 to balance exploration and exploitation, with m proposals per round, and the search is guided by selecting the best k programs as examples for the next round.
>
> 2) Model Fitting Step: General inference is performed on the generated probabilistic programs using a probabilistic programming language (e.g., pymc), automatically assigning Markov Chain Monte Carlo samplers (e.g., Hamiltonian Monte Carlo) to compute posterior distributions. This step decouples modeling from inference, with the language model focusing on model structure construction while external tools handle computationally intensive inference, similar to augmented language models using tool use (e.g., Python interpreters).
>
> 3) Model Criticism Step: The language model acts as a critic, generating natural language feedback based on model fitting results (e.g., ELPD LOO scores) and posterior predictive statistics (e.g., mean and variance). The criticism process selects the top d programs from the current round as examples to avoid long-context issues and employs a state-space update method to integrate historical information. The feedback drives the next round of model revision, such as suggesting the use of the von Bertalanffy growth function or setting informative priors, thereby forming a self-reinforcing loop. The entire process (termed BoxLM) is validated in three experimental settings: constrained DSL search, open-space probabilistic model discovery, and expert model improvement based on natural language constraints.

## Most Impressive Point
> Language models can seamlessly integrate domain knowledge and programming capabilities, iteratively optimizing probabilistic programs through natural language feedback without predefined domain-specific languages, achieving performance comparable to models designed by human experts. This demonstrates their immense potential in automated scientific discovery.

## Inspiration for Us
> This method suggests that we can leverage the extensive knowledge base and reasoning capabilities of language models to automate complex modeling tasks, reducing reliance on human experts, especially in scenarios requiring cross-domain collaboration or handling unstructured constraints, providing new ideas for accelerating scientific research and engineering applications.

## Ease of Idea Generation
> The idea is relatively easy to conceive, as combining language models with probabilistic programming is a natural extension, but the implementation details (such as integrating the Box's Loop framework, designing the criticism mechanism, and balancing exploration and exploitation) require deep thought and experimental validation.

## Novelty
> It is highly novel, being the first to systematically apply language models to automated statistical model discovery, driving iterative optimization through natural language, breaking through the limitations of traditional methods on domain-specific languages and manual search.

## Relevance to Current Hot Topics
> It belongs to a hot topic, as combining large language models with automated machine learning is a current research frontier, especially receiving widespread attention in the scientific discovery and probabilistic modeling communities.

## Other Points to Add (Optional)
> The experimental section covers three common usage scenarios: searching for Gaussian process kernels in a constrained DSL, constructing probabilistic programs in an open space, and improving expert models based on natural language constraints, validating the generality of the method.
>
> Through ablation experiments on simulated datasets and by removing metadata, the impact of language models using domain knowledge is analyzed, and concerns about data leakage are mitigated.
>
> The method performs robustly on multiple real-world datasets; for example, in the schools, manatee, surgery, and peregrine datasets, the models discovered by BoxLM perform comparably to expert programs, demonstrating its practical application value.

## Connections to Other Papers (Optional)
> It is related to the Automatic Statistician, but this method does not require a predefined DSL; it is connected to work on language models in inductive reasoning and tool use (e.g., Wang et al., 2024; Gao et al., 2023), but focuses on statistical modeling and probabilistic program generation.

## Remaining Limitations (Future Work)
> The method relies on the performance of the language model and may be affected by training data bias and context length limitations; the selection strategy in the criticism step (e.g., example selection) may impact search efficiency, and future work could explore more complex feedback mechanisms.
>
> The experiments are primarily based on specific datasets and language models (e.g., GPT-4V), and generalization to broader domains or resource-constrained environments requires further validation.
>
> The expression and processing of natural language constraints are still relatively preliminary; future research could investigate how to more precisely formalize domain knowledge or incorporate multimodal inputs to improve the accuracy and interpretability of model discovery.
