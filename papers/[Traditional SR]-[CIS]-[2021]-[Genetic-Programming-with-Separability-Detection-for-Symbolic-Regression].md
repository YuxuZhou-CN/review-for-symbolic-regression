# [Traditional SR] - [CIS] - [2021] - [Genetic Programming with Separability Detection for Symbolic Regression]

*Paper download link: [https://doi.org/10.1007/s40747-020-00240-6](https://doi.org/10.1007/s40747-020-00240-6)*

*Code open source: [https://www.jianguoyun.com/p/DQ5TLQUQrdfiCBj869ED.](https://www.jianguoyun.com/p/DQ5TLQUQrdfiCBj869ED.)*

## Summary in One Sentence
> This paper proposes a genetic programming method combined with separability detection (SD-GP), which detects the additive separability of input features, utilizes multi-chromosome representation and least squares optimization of weights to improve the search efficiency and success rate for symbolic regression problems.

## Summary of Innovation and Contribution in One Sentence
> Proposes an additive separability detection method based on a Gaussian process surrogate model (SAA-BiCT), and integrates it with multi-chromosome genetic programming to adaptively adjust the chromosome structure to leverage the intrinsic structural information of the problem.

## An Example Illustrating the Innovation of this Paper
> The innovation of this paper lies in the deep integration of separability detection with genetic programming. For example, for a real function with an additive separable structure, f(x1,x2,x3)=x1+x2^2+x3*x4, traditional GP would blindly recombine all input features directly in the entire search space. In contrast, SD-GP first detects through SAA-BiCT that x1, x2, and (x3,x4) are additively separable groups. Then, it assigns specialized sub-chromosomes to each separable group (e.g., a group using only x1, a group using only x2, a group using x3 and x4) to construct sub-functions, while retaining one sub-chromosome using all variables to ensure global search capability. The final solution is the weighted sum of these sub-functions, with weights optimized via least squares. Thus, the search is decomposed into smaller subspaces, significantly improving the efficiency and success rate of finding the exact expression.

## Framework Diagram
> ![framework](../images/SD-GP.png)

**Framework Workflow Description**:

1. Separability Detection: Uses the SAA-BiCT method to analyze observed data, detecting additive separable groups present in the input features, and identifying variable subsets that can be modeled independently.
2. Chromosome Construction: Based on the detection results, creates a dedicated sub-chromosome for each separable variable group, while retaining at least one sub-chromosome using all variables to ensure algorithm robustness.
3. Population Evolution: Employs the genetic operators of SL-GEP (initialization, mutation, crossover, selection) to iteratively evolve the multi-chromosome population, searching for optimal sub-function expressions.
4. Weight Optimization and Evaluation: For each individual in every generation, uses the least squares method to calculate the optimal weights for each sub-function, forming a weighted sum as the final model, and evaluates fitness based on the fitting error.
5. Termination and Output: Stops when the maximum number of generations is reached or a solution meeting the accuracy requirement is found, outputting the weighted expression with the best fitness as the symbolic regression result.

## Challenges in this Paper and Limitations of Existing Work
> 1) Traditional genetic programming ignores the intrinsic structure of the problem: Most existing GP methods (e.g., Cartesian GP, Semantic GP, Grammatical Evolution) directly perform recombination search in the entire search space for symbolic regression, without utilizing the separable relationships between input features. This leads to low search efficiency on complex problems because they treat search as a pure recombination of given primitives without prior structural information to guide it.
>
> 2) Limitations of existing separability detection methods: Previous work such as Block Building Programming (BBP) requires the system to be able to generate new training data that satisfies specific constraints for separability detection, which is difficult to meet in practical fixed dataset scenarios. Methods in AI Feynman rely on high-precision neural networks to predict outputs, are difficult to construct, and are not integrated with GP. Furthermore, the BiCT technique cannot distinguish between additive and multiplicative separability and requires random sampling of data, limiting its applicability.
>
> 3) Fixed structure deficiency of multi-gene methods: Multi-gene GPs like SMGGP and GPTIPS-2 use a fixed number of sub-chromosomes and cannot adaptively adjust according to problem complexity. When the true function requires more sub-functions, this fixed structure weakens the modeling capability, leading to insufficient search flexibility and performance degradation.

## Key Points of the Method Section
> The core of the method in this paper is SD-GP, which guides multi-chromosome genetic programming through separability detection. The specific process is as follows:
>
> 1) Additive Separability Detection (SAA-BiCT): This is the key preprocessing module. First, it extends the BiCT technique by constructing four sets of input matrices (XA, XB, XC, XD) to test the separability of variable subsets. To address the issue of insufficient data, it uses Gaussian Process Regression (GPR) as a surrogate model to predict outputs, employing a squared exponential periodic kernel function and optimizing hyperparameters via JADE. Then, a nonlinear function ζ (e.g., ζ(x)=Σxi^2) is introduced to construct modified output matrices (e.g., Y'A=YA+Γtest), and the additive separability is judged by calculating the correlation coefficients rAB and rCD. If the correlation coefficient is 1, the variable subset is determined to be additively separable. This method reduces computational load by testing only a few variable combinations (e.g., C1n to C⌊n/2⌋n) and can remove corresponding variables after detecting a separable group to avoid redundant detection.
>
> 2) Multi-chromosome Representation and Encoding: Based on the detection results, an adaptive multi-chromosome representation is designed. Each chromosome contains multiple sub-chromosomes: one type uses only the separable variable groups (e.g., detected {x1}, {x2}, or {x3,x4}), and another type retains one sub-chromosome using all input variables to ensure global search capability. A minimum number of sub-chromosomes Kmin (e.g., 5) is set; when the number of separable groups is less than Kmin, it is supplemented with full-variable sub-chromosomes. Each sub-chromosome uses a fixed-length gene expression encoding, containing a Head (function and terminal symbols) and a Tail (only terminal symbols) part, with length satisfying t=h·(u-1)+1 to ensure decodability into an expression tree.
>
> 3) Evolutionary Optimization and Weight Calculation: Uses SL-GEP as the GP solver, borrowing its differential evolution-style genetic operators (initialization, mutation, crossover, selection) to evolve the multi-chromosome population. A key optimization step is using the least squares method to calculate the sub-function weights for each individual: the final solution I=β0+ΣβiCi, where Ci are the sub-functions decoded from sub-chromosomes, and βi are optimized via least squares estimation to minimize prediction error. Fitness is based on mean squared error. Evolution continues until the maximum number of generations is reached or a satisfactory solution is found, outputting the final symbolic regression model via the weighted sum.

## Most Impressive Point
> The most impressive aspect is that after decomposing the problem through separability detection, the method still retains a sub-chromosome using all variables as a "safety net." This design ensures that even when detection is not entirely accurate (e.g., misjudgment or missed detection), the algorithm can compensate for errors through the global search sub-chromosome, maintaining overall search capability, demonstrating an ingenious balance between robustness and adaptivity.

## Inspiration for Us
> The inspiration for us is that combining problem structure analysis (e.g., separability detection) with evolutionary search can significantly enhance the efficiency of symbolic regression. This suggests that when designing algorithms, we should not rely solely on pure search but should attempt to automatically mine prior knowledge from data (e.g., variable grouping, function form) to guide the search process, achieving a more intelligent exploration-exploitation trade-off.

## Is the Idea Easy to Conceive?
> The idea is moderately difficult. The core concept of combining separability detection with GP has some novelty, but separability analysis itself is not entirely new in the optimization field; the key lies in designing an accurate detection method (e.g., SAA-BiCT) and seamlessly integrating it into the GP framework, which requires meticulous algorithm design and experimental validation.

## Is it Pioneering?
> It has good innovation. Although separability detection has been explored in symbolic regression (e.g., BBP, AI Feynman), the SAA-BiCT proposed in this paper improves upon data requirements and type distinction through a surrogate model and additive factor, and is deeply integrated with multi-chromosome GP to achieve adaptive structure learning, showing significant progress in method integration and application effectiveness.

## Is it a Hot Topic?
> It belongs to a current hot topic. Symbolic regression, as an important direction in interpretable machine learning, combined with structural learning and evolutionary computation, is gaining attention. Published in the CIS journal in 2021, this paper aligns with the trend of demand for efficient and interpretable models at that time, though it is not at the very forefront of the explosion.

## Other Points to Add (Optional)
> 1) The experimental design is relatively comprehensive: 15 synthetic problems were used, divided into three categories (basic multivariate, high-order structure, complex elementary functions), and compared with S-SLGEP, SMGGP, and GPTIPS-2, validating effectiveness through success rate and convergence speed.
>
> 2) Parameter settings are reasonable: e.g., population size 50, maximum generations 20000, function symbol set including basic operations and elementary functions, ensuring experimental reproducibility.
>
> 3) Limitations of the detection method are discussed: It points out that the accuracy of SAA-BiCT is affected by the prediction accuracy of the surrogate model and computational errors, sometimes leading to misjudgments, and provides examples of misjudgments (e.g., Table 4), demonstrating objectivity.

## Connections to Other Papers (Optional)
> Related to Block Building Programming (BBP) and AI Feynman, both of which use separability detection, but the SAA-BiCT in this paper relaxes the data generation requirement through a Gaussian process surrogate model and focuses on additive separability. The method is based on the genetic operators of SL-GEP and the multi-gene GP framework but introduces adaptive chromosome construction.

## Remaining Shortcomings (Future Work)
> The shortcomings and future work of this paper include: 1) The detection accuracy of SAA-BiCT is limited by the prediction error of the surrogate model, which may lead to misjudgments. Future work could explore more accurate prediction methods or integrate multiple detection strategies. 2) The form of the nonlinear function ζ is relatively simple (e.g., ζ(x)=Σxi^2), which may affect detection performance. Future work could investigate better designs for the ζ function. 3) The experiments are mainly based on synthetic problems; the generalization ability on real-world complex data needs further validation, requiring extension to more practical application scenarios. 4) The method currently focuses on additive separability; future work could extend to multiplicative or other forms of separability detection to cover a wider range of function structures.
