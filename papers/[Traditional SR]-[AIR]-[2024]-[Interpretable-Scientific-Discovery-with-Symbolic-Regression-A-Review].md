# [Traditional SR]-[AIR]-[2024]-[Interpretable Scientific Discovery with Symbolic Regression: A Review]

*Paper download link: [https://doi.org/10.1007/s10462-023-10622-0](https://doi.org/10.1007/s10462-023-10622-0)*

*Code open source: [Survey paper, no unified official code](https://github.com/)*

## Summary in One Sentence
> This survey paper systematically reviews symbolic regression methods, categorizing them into four major classes: regression-based, expression tree-based, physics-inspired, and mathematics-inspired, and discusses their applications and effectiveness across various scientific domains.

## Summary of Innovation and Contribution in One Sentence
> This paper provides a structured classification framework for symbolic regression methods and creates a continuously updated survey to track the latest advancements and applications in this field.

## An Example Illustrating the Innovation of This Paper
> The innovation of this paper lies in proposing a comprehensive classification framework for symbolic regression methods, systematically categorizing existing approaches into four major classes: regression-based methods, expression tree-based methods, physics-inspired methods, and mathematics-inspired methods. For instance, within expression tree-based methods, the authors detail different technical routes such as genetic programming, Transformer neural networks, and reinforcement learning, and analyze their respective advantages and disadvantages. This classification not only covers traditional methods like genetic programming but also incorporates emerging deep learning approaches, helping readers understand the core ideas and applicable scenarios of different technical routes. Furthermore, the authors created a "living survey" to continuously update the latest research in the symbolic regression field. This dynamic tracking mechanism enhances the timeliness and practicality of the survey, providing researchers with a continuously updated resource repository.

## Framework Diagram
> ![framework](../images/interpretable_sci_discovery_SR_review.png)

**Framework Workflow Description**:

1. Problem Definition Section: Introduces the basic problem definition of symbolic regression, including data, function classes, loss functions, and optimization objectives, establishing a unified context for subsequent method discussions.
2. Method Classification Section: Divides symbolic regression methods into four major categories (regression-based, expression tree-based, physics-inspired, mathematics-inspired) and systematically reviews representative algorithms and technical characteristics for each category.
3. Method Detail Section: Further subdivides directions under the four major categories, e.g., linear and nonlinear SR within regression-based methods, and GP, Transformer, and RL within expression tree-based methods.
4. Application Evaluation Section: Discusses practical application cases of symbolic regression in fundamental and applied sciences and evaluates its effectiveness.
5. Benchmark and Tools Section: Introduces existing benchmark datasets and software tools, such as the SRBench platform, providing references for method comparison.

## Challenges and Limitations of Existing Work
> 1) Existing symbolic regression literature is relatively scattered, lacking a comprehensive survey that simultaneously covers problem definitions, benchmark datasets, evaluation metrics, method classification, tool applications, and future directions. Existing surveys often lean towards a specific perspective, e.g., emphasizing only physical applications, discussing only genetic programming, or focusing only on certain specific technical routes, making it difficult for readers to establish a holistic knowledge framework.
>
> 2) Symbolic regression methods themselves have various limitations. For example, genetic programming-based methods, while having high predictive accuracy, struggle to scale to high-dimensional datasets and are sensitive to hyperparameters. Linear regression-based methods, while stable and easy to analyze, suffer from high computational complexity, are prone to search space explosion, and cannot handle complex structures like function multiplication. These limitations restrict the widespread deployment of symbolic regression in practical applications.
>
> 3) Symbolic regression faces challenges at the application level, especially in critical domains requiring high interpretability (e.g., healthcare). Although symbolic regression can produce interpretable mathematical models, existing methods often require a trade-off between accuracy, generalization ability, and computational efficiency, affecting their practicality in real-world problems. Furthermore, while benchmark evaluation platforms like SRBench provide a comparison framework, fair comparison between methods remains difficult.

## Key Points from the Method Section
> The core content of this paper is the systematic organization of symbolic regression methods. The authors categorize symbolic regression methods into four major classes: regression-based methods, expression tree-based methods, physics-inspired methods, and mathematics-inspired methods. The core of this classification lies in the differences in the underlying mathematical tools and expression generation mechanisms.
>
> 1) Regression-based methods: These methods emphasize using regression techniques to learn symbolic expressions. They are further divided into linear and nonlinear subclasses. Linear symbolic regression assumes the target expression is a linear combination of nonlinear functions from a predefined library, learning coefficients by solving linear equation systems. The advantage of this method is its determinism and clear constraints, but the disadvantage is its fixed model structure, which cannot handle complex operations like function multiplication. Nonlinear symbolic regression uses neural networks to learn expressions, minimizing the loss function by optimizing network parameters. Its advantage is high flexibility, but interpretability is relatively poor.
>
> 2) Expression tree-based methods: These methods represent mathematical expressions as tree structures, where internal nodes are operators and leaf nodes are operands (variables or constants). They mainly include three technical routes: genetic programming, Transformer neural networks, and reinforcement learning. Genetic programming uses evolutionary algorithms (e.g., mutation, crossover) to search in the tree space. Its advantage is the ability to discover complex expressions, but it has high computational cost and is sensitive to hyperparameters. Transformer methods encode input data and symbolic expressions as sequences, using attention mechanisms for sequence-to-sequence mapping, suitable for handling long-range dependencies. Reinforcement learning methods learn strategies for generating expressions through agent-environment interaction, often combined with other machine learning tools.
>
> 3) Physics-inspired methods: These methods draw on physical principles to guide the symbolic regression process, such as tools like AI Feynman, aiming to rediscover physical laws from data. They often incorporate domain knowledge to constrain the search space, increasing the probability of discovering physically meaningful expressions.
>
> 4) Mathematics-inspired methods: These methods utilize mathematical theories (e.g., symbolic metamodels) to generate expressions, for example, using special functions like Meijer G-functions to fit data. They focus on the rigor and generalization ability of mathematical forms.

## Most Impressive Points
> The most impressive aspect of this paper is its comprehensive method classification framework and the concept of a "living survey." The authors not only systematically categorize symbolic regression methods into four major classes but also elaborate on the core ideas, advantages, disadvantages, and representative algorithms of each class. This structured organization greatly helps readers understand the overall landscape of the field. Additionally, creating a continuously updated survey resource reflects the authors' keen grasp of the field's dynamics and their pragmatic orientation.

## Inspiration for Us
> The inspiration from this paper for us is its demonstration of how to systematically organize a rapidly developing research field. The classification framework and continuous update mechanism can serve as a reference template for writing surveys or tracking frontiers. Furthermore, the discussion of method limitations reminds us of the need to balance interpretability, accuracy, and computational efficiency in practical applications.

## Ease of Idea Generation
> The idea is relatively easy to conceive, as classifying symbolic regression methods is a common practice for survey papers. However, the innovation of this paper lies in the comprehensiveness and structure of the classification, as well as the introduction of the "living survey" concept, which requires deep domain knowledge and forward-thinking.

## Degree of Pioneering
> This paper has a certain degree of pioneering, mainly reflected in its comprehensive classification framework and dynamic update mechanism. Although some symbolic regression surveys already exist, the systematic nature and timeliness of this paper enhance its novelty.

## Relevance to Current Hot Topics
> Symbolic regression is a hot topic because it combines the predictive power of machine learning with the need for interpretability in scientific discovery, receiving widespread attention in recent years across disciplines such as physics, chemistry, and materials science.

## Other Points to Add (Optional)
> 1) This paper provides a detailed problem definition for symbolic regression, including data, function classes, loss functions, and optimization objectives, establishing a clear theoretical foundation for readers.
>
> 2) The authors experimentally tested the performance of linear symbolic regression under different functions and libraries, specifically demonstrating the advantages and limitations of the method, enhancing the empirical nature of the paper.
>
> 3) The paper mentions the SRBench benchmark platform, which provides a practical tool for evaluating and comparing symbolic regression methods, reflecting the field's emphasis on standardized testing.

## Connections to Other Papers (Optional)
> This paper is related to existing symbolic regression surveys but distinguishes itself through a more comprehensive classification and dynamic update mechanism. It cites a large number of classic and recent studies, such as Koza's genetic programming, Schmidt and Lipson's Eureqa, and deep learning-based SR methods.

## Remaining Limitations (Future Work)
> The limitation of this paper is that, as a survey, it primarily summarizes existing methods rather than proposing new techniques, thus having limited methodological innovation. Future work could include: developing more efficient symbolic regression algorithms to handle high-dimensional data, improving benchmark evaluation standards to promote fair comparison, and exploring the potential of symbolic regression in more interdisciplinary applications.
