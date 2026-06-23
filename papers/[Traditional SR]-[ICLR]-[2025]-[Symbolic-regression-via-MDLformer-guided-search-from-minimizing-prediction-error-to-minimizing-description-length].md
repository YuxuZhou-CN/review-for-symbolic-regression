# [Traditional SR] - [ICLR] - [2025] - [Symbolic regression via MDLformer-guided search: from minimizing prediction error to minimizing description length]

*Paper download link: [https://openreview.net/forum?id=ljAS7cPAU0](https://openreview.net/forum?id=ljAS7cPAU0)*

*Code open source: [https://github.com/tsinghua-fib-lab/SR4MDL](https://github.com/tsinghua-fib-lab/SR4MDL)*

## One-sentence Summary
> This paper proposes a symbolic regression method SR4MDL based on Minimum Description Length (MDL). By training an MDLformer neural network to estimate the MDL of data and using it as the search objective, it overcomes the non-monotonic decrease of prediction error in traditional methods, significantly improving the formula recovery rate.

## One-sentence Summary of Innovation
> For the first time, Minimum Description Length is used as the search objective for symbolic regression, and an MDLformer network is designed for scalable MDL estimation. This aligns the search direction with the target formula, greatly enhancing the formula recovery rate.

## Example Illustrating the Innovation
> For instance, when recovering the formula y = sin(2x) * e^x / (x+1)^2, traditional methods use prediction error (MSE) as the objective. The MSEs for candidate formulas f1=0, f2=sin(2x), f3=sin(2x)*e^x are 251.2, 0.5, and 4.0, respectively, which are not monotonically decreasing, causing the search to easily fall into local optima. In contrast, the MDL objective proposed in this paper yields MDL values of 12, 8, 4, and 0 for f1 to f4, which are monotonically decreasing. Therefore, the search can stably approach the target formula. The innovation lies in transforming the search objective from minimizing error in numerical space to minimizing description length in symbolic space, thereby ensuring the optimal substructure property.

## Framework Diagram
> ![framework](../images/MDLformer.png)

**Framework Workflow Description**:

1. 1. Train MDLformer: By generating a large number of symbolic formulas and their corresponding numerical data (approximately 131 million pairs), train the MDLformer using cross-modal alignment and prediction loss, enabling it to estimate the Minimum Description Length from numerical data.
2. 2. Initialize Candidate Sub-formula Set: Start from an empty formula or simple formulas, maintaining a set of candidate sub-formulas, each representing a part of the target formula.
3. 3. MDL-based Monte Carlo Tree Search: Within the MCTS framework, use the output of the MDLformer as guidance for the Upper Confidence Bound (UCB). Iteratively select, expand, simulate, and backtrack, prioritizing candidate sub-formulas with lower MDL.
4. 4. Update Candidate Set: Generate new sub-formulas from the current candidate sub-formulas using symbolic function operators (e.g., linear combinations), evaluate their MDL using the MDLformer, and retain candidates with lower MDL.
5. 5. Termination and Post-processing: After K iterations, select the sub-formula with the lowest MDL from the candidate set, and fit the remaining transformation with a simple parametric function (e.g., a linear function) to obtain the final target formula.

## Challenges and Limitations of Existing Work
> 1) **Non-monotonic Prediction Error Problem**: Traditional symbolic regression methods (e.g., genetic programming, reinforcement learning) use prediction error (e.g., MSE) as the optimization objective. However, there is a highly nonlinear relationship between the symbolic form of a formula and its function shape, causing prediction error not to decrease monotonically along the search path. For example, when the symbolic structure of a candidate formula is close to the target, its function shape may differ significantly, and vice versa. This leads to a lack of optimal substructure in the search, making it difficult to gradually approach the target formula through local adjustments. The recovery rate of existing methods on noise-free data is only about 20%.
>
> 2) **Limitations of Existing Work**: Although some methods introduce formula complexity as a regularization term (e.g., PySR, SPL), the dominance of prediction error remains unchanged, and the improvement in recovery rate is limited. AIFeynman recursively simplifies functions using hand-designed symmetry rules, but the rules depend on specific datasets and are sensitive to noise. Generative methods (e.g., E2ESR, SNIP) directly predict formula sequences, but small changes in input data can cause drastic fluctuations in output, and results cannot be improved by extending search time.
>
> 3) **Challenge of MDL Estimation**: Minimum Description Length is theoretically incomputable, and traditional methods cannot use it directly. Existing neural network-assisted methods (e.g., Kamienny et al.) still use prediction error as the objective and do not fundamentally solve the search direction problem. This paper needs to design a trainable neural network to approximate MDL and ensure the accuracy and scalability of its estimation.

## Key Points of the Method Section
> The core of the method in this paper is MDLformer-guided symbolic regression (SR4MDL), which consists of two parts: training the MDLformer and the MDL-guided search.
>
> **1. Design and Training of MDLformer**
> The MDLformer is a Transformer-based neural network used to estimate the Minimum Description Length (MDL) from numerical data (x, y), i.e., the minimum number of symbols required to describe y=f(x). Its architecture includes:
> - **Embedding Layer**: Samples the input data x and y row-wise (up to N_max pairs). Each numerical value is tokenized using base-10 floating-point representation (sign, mantissa, exponent) and embedded into a fixed dimension d_f.
> - **Transformer Encoder**: Processes the embedded sequence, removing positional encoding (as the order of data points is irrelevant).
> - **Attention Pooling**: Uses learnable weights to perform a weighted sum of the encoder outputs, obtaining a fixed-size representation.
> - **MLP Readout Layer**: Maps the pooled representation to an MDL value.
> Training data is generated automatically: symbolic formulas are randomly generated (using the algorithm by Kamienny et al., including binary and unary operators, and simplified), then numerical data is sampled (x generated from a Gaussian mixture model or function transformation), and y=f(x) is calculated. A total of approximately 131 million pairs are generated. Training employs a two-step strategy: first, pre-training with a cross-modal alignment loss (aligning the latent spaces of the numerical encoder and symbolic encoder); second, fine-tuning with a prediction loss (MSE), where numerical data is generated via function transformation, more closely resembling the actual SR scenario.
>
> **2. MDL-guided Symbolic Regression**
> Unlike traditional methods that maintain a candidate set of target formulas, SR4MDL maintains a candidate set of **sub-formulas** of the target formula. Each candidate sub-formula f_k,i is a part of the target formula, and the complexity C[ϕ] of the remaining transformation ϕ is estimated by the MDLformer. The search process is based on Monte Carlo Tree Search (MCTS), but the UCB value is calculated from the output of the MDLformer, prioritizing candidates with lower MDL. Specific steps:
> - **Initialization**: Start from an empty formula or simple formulas.
> - **Iterative Update**: Generate new sub-formulas from the current candidates using symbolic function operators (e.g., linear combinations), and evaluate their MDL using the MDLformer.
> - **Selection**: Select the most promising node based on the MDL-based UCB.
> - **Termination**: After K rounds, select the sub-formula with the lowest MDL from the candidate set, and fit the remaining transformation with a linear function to obtain the final formula f* = ϕ_θ(ˆf).
>
> **3. Key Advantage**
> MDL as a search objective possesses the optimal substructure property: MDL decreases only when the sub-formula is correct, so the search direction always points toward the target formula. Experiments show that even with the simplest linear function as the remaining transformation, as long as the MDLformer estimation is accurate, the formula can be effectively recovered.

## Most Impressive Point
> The most impressive aspect of this paper is that by changing the search objective from prediction error to Minimum Description Length, it cleverly solves the fundamental problem of non-monotonic decrease in prediction error in symbolic regression. Furthermore, it uses a large-scale trained neural network to achieve approximate MDL estimation, ultimately improving the recovery rate by 43.92% on benchmark datasets.

## Inspiration for Us
> The inspiration for us is: in scientific discovery tasks, when the direct optimization objective (e.g., prediction error) exhibits non-monotonicity, one can consider introducing a more fundamental metric (e.g., description length) as a proxy objective and use neural networks to learn this metric. Additionally, the cross-modal alignment training strategy (aligning numerical and symbolic spaces) provides an effective paradigm for cross-modal learning.

## Ease of Idea Conception
> The idea is relatively difficult, requiring a deep understanding of the search essence of symbolic regression (lack of optimal substructure) and the theory of Minimum Description Length, as well as designing a trainable neural network to approximate the incomputable MDL.

## Novelty
> It is novel, being the first to use MDL as the search objective for symbolic regression and designing a dedicated neural network, MDLformer, significantly distinguishing it from existing work.

## Relevance to Current Hot Topics
> It is a hot topic. Symbolic regression is an important direction in AI for Science, and combining large-scale pre-training with search is a current trend.

## Other Points to Add (Optional)
> 1) This paper used approximately 131 million data pairs for training the MDLformer, but the estimation speed of the MDLformer during inference is very fast, making the search time reasonable (average 338 seconds for Strogatz).
> 2) The method is robust to noise: with 10% noise, the recovery rate of SR4MDL is still higher than that of other methods without noise.
> 3) The code is open source, facilitating reproduction and extension.

## Connections to Other Papers (Optional)
> This paper is closely related to the following works: 1) Genetic programming methods (e.g., PySR, GPlearn) and reinforcement learning methods (e.g., DSR, SPL), which use prediction error as the objective and lack optimal substructure; 2) Generative methods (e.g., E2ESR, SNIP), which directly predict formulas but cannot improve results by extending search; 3) AIFeynman, which uses symmetry rules for recursive simplification, but the rules depend on specific datasets; 4) Kamienny et al. (2023), which combines pre-trained Transformers with MCTS, but the objective remains prediction error. This paper makes a fundamental innovation in the search objective.

## Remaining Limitations (Future Work)
> 1) The estimation accuracy of the MDLformer is limited by the training data distribution. For data outside the training distribution (e.g., containing special functions or high-dimensional data), the estimation may be inaccurate.
> 2) The current remaining transformation only uses a linear function, which may be insufficient for complex formulas requiring nonlinear transformations. Future work could explore more complex parametric functions.
> 3) Although the search time is reasonable, it is still longer compared to generative methods. Future work could optimize search efficiency or combine generative methods for initialization.
