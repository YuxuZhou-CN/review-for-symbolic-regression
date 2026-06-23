# [Traditional SR] - [arXiv] - [2026] - [Towards Scaling Laws for Symbolic Regression]

*Paper download link: [https://doi.org/10.48550/arXiv.2510.26064](https://doi.org/10.48550/arXiv.2510.26064)*

*Is the code open source: [No code](https://github.com/)*

## Summary in One Sentence
> This paper presents the first systematic study of scaling laws for Transformer-based symbolic regression models, discovering that validation loss and solution rate follow power-law growth with compute, and identifying compute-optimal hyperparameter scaling trends.

## Summary of Novel Contribution in One Sentence
> It establishes the first predictable scaling laws in the field of symbolic regression, providing systematic, compute-based design principles for future models.

## Example Illustrating the Novelty
> The novelty of this paper lies in systematically applying the research paradigm of scaling laws from language models to symbolic regression for the first time. For example, the authors constructed a scalable end-to-end Transformer pipeline. By strictly controlling training data generation (recursively generating base expressions, filtering equivalent expressions, unifying representation forms), they conducted experiments across five different model sizes (6.5M to 93M parameters) and three orders of magnitude of compute. They discovered that the solution rate (Accsolved) for symbolic regression follows a clear power-law relationship with compute: increasing from approximately 0.03 at the lowest compute budget to approximately 0.6 at the highest budget. Furthermore, the scaling law predicts that a solution rate of 0.8 can be achieved with 3.8×10^21 FLOPs. This finding demonstrates that symbolic regression performance can be predicted by compute, providing a quantitative basis for training future large-scale symbolic regression models.

## Framework Diagram
> ![framework](../images/scaling_law_4_SR.png)

**Framework Workflow Description**:

1. Data Generation: A two-step method recursively generates a set of base expressions. First, starting from variables, unary and binary operators are iteratively applied. Then, multiple expression-dataset pairs are sampled for each expression, random constants are inserted, and data points are sampled from a Gaussian mixture distribution, ensuring controllability and cleanliness of the training data.
2. Model Architecture Design: A standard encoder-decoder Transformer architecture is adopted, but with improved embedding strategies. Each data cell is embedded individually, and bidirectional row-column attention is introduced, drawing on the success of tabular foundation models.
3. Scaling Experiment Setup: Across five different model sizes, with a token-to-parameter ratio of 20 as a baseline, a grid search is performed over batch size and learning rate. The optimal configuration is then used to retrain models with different token-to-parameter ratios.
4. Performance Evaluation: 128 expressions are randomly sampled from the model, and the one with the highest R² score is retained. The perfect solution rate (Accsolved) and the proportion of expressions with R² > 0.99 (AccR2>0.99) are calculated on the test set, averaged over three random seed runs.
5. Scaling Law Analysis: Models are binned by compute to construct a Pareto frontier. Power-law curves are fitted to analyze the trends of solution rate and loss with compute, and the scaling laws for optimal batch size, learning rate, and token-to-parameter ratio are determined.

## Challenges and Limitations of Existing Work
> 1) The field of symbolic regression lacks systematic research on scaling laws.
>
> Although deep learning-based symbolic regression methods have recently become competitive with genetic programming methods, existing research primarily focuses on tuning the training process, while model sizes have mostly remained constant. No previous symbolic regression model has been trained with more than approximately 100 million parameters, and the role of scaling has not been explored. This leads to a lack of compute-based systematic guidance for model design, making it difficult to predict performance trends as scale increases.
>
> 2) Existing training data generation methods have limitations.
>
> Previous work often adopted the expression sampling mechanism proposed by Lample and Charton. This approach can bias the model towards certain more common expressions and makes it difficult to control the number of repeated expressions appearing during training. The lack of systematization in the data generation process limits the ability to perform rigorous scaling analyses, as the quality and distribution of training data directly affect the comparability of model performance.
>
> 3) Model architectures and training strategies have not been optimized for scaling.
>
> While existing end-to-end symbolic regression architectures (e.g., E2E, SymFormer) have achieved performance comparable to genetic programming, they were not designed with large-scale training in mind. For instance, embedding strategies, attention mechanisms, and optimizer choices may not fully leverage the characteristics of tabular data, nor are hyperparameters (e.g., batch size, learning rate) tuned for different model scales. This limits the potential for efficiency and performance improvement at larger scales.

## Key Points of the Method Section
> 1) Systematic data generation pipeline.
>
> This paper employs a two-step method to generate training data, enabling strict control over the expression distribution. The first step recursively generates a set of base expressions: starting from variables, unary operators (e.g., sin, cos, exp) and binary operators (e.g., +, -, ×, ÷) are iteratively applied to generate all base expressions not exceeding a fixed threshold. The second step samples expression-dataset pairs: random integer constants are inserted into each base expression, and datasets containing 64 data points are sampled from a Gaussian mixture distribution, generating up to 3600 training pairs per expression. Key improvements include filtering equivalent expressions and unifying expression representations, which reduces noise and bias in the training data, allowing the model to learn cleaner mathematical relationships.
>
> 2) Model architecture optimized for scaling.
>
> The authors adopt an encoder-decoder Transformer architecture but make targeted improvements to enhance scaling performance. For the embedding strategy, instead of merging each input point into a single embedding, a separate embedding is generated for each cell in the dataset: the numerical value is split into mantissa (with sign) and exponent, each is up-projected to the embedding dimension, and then they are summed. The encoder draws on the success of recent tabular foundation models, applying both row-wise and column-wise attention mechanisms in each layer to focus on relationships between different variables and different data points, respectively. The decoder uses a standard sequence-to-sequence architecture, cross-attending only to the updated embeddings of the target cell. This design better captures the structural characteristics of tabular data, providing a more efficient representation for large-scale training.
>
> 3) Rigorous scaling experiment methodology.
>
> To analyze scaling laws, the authors follow the methodology of language model scaling studies. Compute estimation uses the FLOP formula from Kaplan et al., adapted for encoder-decoder models: FLOPs ≈ 6·(N_enc·D_in + N_dec·D_out). The experimental design includes: at five model sizes (6.5M, 13.5M, 24M, 45.5M, 93M parameters), with a token-to-parameter ratio of 20 as a baseline, a grid search over batch size and learning rate is performed. Then, using the configuration with the lowest validation loss for each model size, models are retrained with different token-to-parameter ratios (5 to 80). Training uses the AdamCPR optimizer with a cosine annealing schedule after a linear warmup for the first 5% of steps. This systematic experimental setup ensures the comparability and reliability of the scaling analysis.

## Most Impressive Point
> The most impressive aspect is that the authors discovered clear power-law scaling laws in the field of symbolic regression for the first time, and these laws share both similarities and important differences with those found in language models. For example, the solution rate increases as a power law with compute, but the trend of the optimal learning rate increasing with compute is opposite to the observation in large language models, highlighting differences in training characteristics across tasks.

## Inspiration for Us
> This work inspires us that when developing new symbolic regression methods, scaling laws should be systematically considered, rather than solely pursuing benchmark performance. It demonstrates that through carefully designed data generation, model architecture, and training strategies, symbolic regression performance can be predictably improved by increasing compute, much like in language models. This provides a new direction for the development of future large-scale symbolic regression models.

## Ease of Idea Conception
> Medium difficulty. Transferring the research paradigm of scaling laws from language models to symbolic regression is a natural extension, but its concrete implementation requires a deep understanding of the data characteristics, model architecture, and training dynamics of symbolic regression, as well as the design of rigorous experiments to verify the existence of the laws.

## Degree of Novelty
> Highly novel. This is the first systematic study of scaling laws in the field of symbolic regression, filling an important gap in the area and providing compute-based quantitative guiding principles for future model design.

## Relevance to Current Hot Topics
> Belongs to a current hot topic. Symbolic regression, as an important direction in interpretable machine learning, is receiving increasing attention. Meanwhile, research on scaling laws has been a hot topic in deep learning. This paper cleverly combines the two, possessing high timeliness and relevance.

## Other Points to Add (Optional)
> 1) The data generation limits expressions to at most two variables and small integer constants. While this simplifies the experimental setup, it also limits the generalizability of the conclusions to more complex real-world tasks.
>
> 2) Due to computational constraints, experiments were conducted using only a single random seed for training, which may introduce variance in the results. Future work requires multiple seed runs to increase reliability.
>
> 3) No direct comparison was made with other symbolic regression methods (e.g., genetic programming), as the research focus was on general scaling laws rather than benchmark performance. However, this also limits the assessment of its practical competitiveness.

## Connections to Other Papers (Optional)
> This paper builds upon the work of Biggio et al., who first used Transformer pre-training for symbolic regression. It is most closely related to end-to-end architectures like E2E and SymFormer but shifts the focus from loss engineering to studying the role of scaling. The data generation part improves upon the sampling mechanism of Lample and Charton, and the model architecture draws on the row-column attention ideas from recent tabular foundation models (e.g., TabPFN, FT-Transformer).

## Remaining Limitations (Future Work)
> The main limitations of this paper include: the expression domain is restricted (at most two variables and small integer constants), which may not directly generalize to more complex real-world tasks; due to computational constraints, only single-seed training was performed, so results may have variance; the range of compute analyzed is limited, and extrapolation beyond this range has not been verified; no direct comparison was made with other symbolic regression methods. Future work should extend to more complex expressions (more variables, floating-point constants), perform multi-seed training to reduce variance, verify the applicability of scaling laws over a larger compute range, and combine this end-to-end symbolic regression method with improved data generation, model architecture, and scaling strategies to surpass all other methods.
