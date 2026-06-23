# [Traditional SR]-[Sci. Adv.]-[2020]-[AI Feynman: A Physics-Inspired Method for Symbolic Regression]

*Paper download link: [https://doi.org/10.1126/sciadv.aay2631](https://doi.org/10.1126/sciadv.aay2631)*

*Code open-source: [https://github.com/SJ001/AI-Feynman](https://github.com/SJ001/AI-Feynman)*

## One-sentence summary
> AI Feynman proposes a recursive multi-dimensional symbolic regression algorithm that combines neural network fitting with a series of physics-inspired heuristic techniques, significantly improving the success rate of discovering physical equations.

## One-sentence summary of the innovation
> By using neural networks to detect simplifying properties in data, such as symmetry and separability, the algorithm recursively decomposes complex problems into simpler subproblems, thereby efficiently solving symbolic regression tasks.

## Example illustrating the innovation
> Taking Newton's law of universal gravitation as an example, the algorithm first uses dimensional analysis to transform the original 9-variable problem into a problem with 6 dimensionless variables. Subsequently, a neural network is trained to fit the function, detecting translational symmetry (e.g., invariance to position differences) and multiplicative separability, thereby decomposing the problem into two simpler subfunctions. One subfunction is solved directly by polynomial fitting, and the other is also solved by polynomial fitting after applying a simple transformation (e.g., taking the inverse). This recursive decomposition strategy avoids brute-force search in high-dimensional space, significantly reduces computational complexity, and enables the algorithm to efficiently discover complex physical equations.

## Framework diagram
> ![framework](../images/AI-Feynman.png)

**Framework workflow description**:

1. Dimensional Analysis: Using physical unit matching principles, original variables are transformed into dimensionless variables, reducing problem dimensionality and simplifying subsequent search.
2. Polynomial Fitting: Attempts to fit data with low-order polynomials. If the error is below a threshold, it is solved directly, applicable to polynomial parts in many physical equations.
3. Neural Network Training and Property Detection: A neural network is trained as an interpolation function to detect properties such as symmetry (e.g., translation, scaling) and separability (additive or multiplicative). If found, new datasets are generated.
4. Recursive Decomposition: Problems with detected properties are decomposed into simpler subproblems, each of which is re-submitted to the complete algorithm flow for iterative solution.
5. Brute-Force Search and Transformations: On the simplified problem, brute-force search enumerates symbolic expressions, and additional transformations (e.g., logarithm, square) are applied to further aid solution.

## Challenges and limitations of existing work
> 1) Symbolic regression faces the challenge of combinatorial explosion, as the number of symbolic strings grows exponentially with length, making traditional brute-force search infeasible for complex functions. For example, directly enumerating all possible expressions could take longer than the age of the universe, limiting the method's practicality.
>
> 2) Existing methods, such as genetic algorithms (e.g., Eureqa), while capable of directed search, struggle to effectively utilize simplifying properties common in physical equations (e.g., symmetry, separability). These methods typically rely on random mutation and selection, resulting in low search efficiency, especially in high-dimensional or complex functions where they are prone to local optima, leading to limited success rates.
>
> 3) Previous work lacked a systematic recursive decomposition strategy to transform complex problems into simpler subproblems. For example, traditional methods might directly process original variables, ignoring opportunities for dimensionality reduction through dimensional analysis or property detection, which increases search difficulty and reduces performance on physical benchmarks (e.g., public software could only solve 71% of Feynman equations).

## Key points of the method section
> The core of the AI Feynman algorithm is a recursive multi-dimensional symbolic regression framework that combines neural network fitting with multiple physics-inspired heuristic techniques. The method flow includes several modules that sequentially attempt to exploit simplifying properties common in physical equations, such as units, low-order polynomials, compositionality, smoothness, symmetry, and separability.
>
> 1) Dimensional Analysis and Polynomial Fitting Module: First, the dimensional analysis module automates the handling of physical units by solving linear equations to transform variables into dimensionless forms, reducing the number of independent variables. For example, for the law of universal gravitation, it transforms 9 variables into 6 dimensionless variables. Next, the polynomial fitting module attempts to fit data with low-order polynomials (up to 4th degree) by solving linear equations to determine coefficients. If the root mean square error is below a threshold, it is solved directly. This applies to polynomial parts in many physical equations, such as the kinetic energy formula.
>
> 2) Neural Network Training and Property Detection Module: A six-layer fully connected neural network is trained as an interpolation function to evaluate function values at unsampled points. The network uses the softplus activation function and is trained on 100,000 data points to support subsequent property detection. Key detections include symmetry (e.g., translation, scaling) and separability (additive or multiplicative). For example, the algorithm tests whether a variable pair satisfies f(x1, x2) = f(x1+a, x2+a); if so, the two variables are replaced by their difference. For separability, a non-separability measure Δ_sep is computed; if below a threshold, the function is decomposed into two simpler subfunctions. These detections are based on neural network predictions, with thresholds set as multiples of the validation error to balance accuracy and robustness.
>
> 3) Recursive Decomposition and Brute-Force Search Module: When a simplifying property is detected, the algorithm generates new datasets (with fewer variables or after transformations) and recursively calls itself to solve the subproblems. For example, after discovering multiplicative separability, the problem is split into two single-variable functions processed separately. For the remaining part, a brute-force search module enumerates symbolic expressions, trying all valid strings in order of increasing length, using reverse Polish notation to avoid parentheses. The search uses three symbol subsets to balance expressiveness and complexity, and a description length criterion prevents overfitting. Additional transformations (e.g., logarithm, square) are applied to dependent and independent variables to further simplify expressions, such as squaring the distance formula to turn it into a polynomial. The entire process iterates until all subproblems are solved, and the final solution is combined and validated.

## Most impressive point
> The algorithm uses neural networks to detect hidden simplifying properties in physical equations (such as symmetry and separability) and recursively decomposes high-dimensional complex problems into low-dimensional simple subproblems. This strategy significantly improves the efficiency and success rate of symbolic regression.

## Inspiration for us
> This method demonstrates how to combine machine learning (neural networks) with domain knowledge (physics-inspired heuristic rules) to solve combinatorial optimization problems, providing a new modular, recursive decomposition approach for symbolic regression and other AI tasks.

## Is the idea easy to conceive?
> The idea has a certain degree of difficulty, as it requires a deep understanding of the characteristics of physical equations and the challenges of symbolic regression, but the core recursive decomposition idea becomes intuitive after problem simplification.

## Is it groundbreaking?
> It is groundbreaking, as it is the first to systematically use neural networks to detect physical properties and recursively decompose symbolic regression problems, achieving significant performance improvements on benchmark tests.

## Is it a hot topic?
> Yes, it is a hot topic. Symbolic regression and AI for Science are current research focuses at the intersection of AI and physics.

## Other points to add (optional)
> The algorithm includes multiple tunable hyperparameters (e.g., error thresholds and neural network settings), which are optimized based on experiments and may affect performance on different datasets.
>
> The authors created the Feynman Symbolic Regression Database (FSReD), containing datasets for 100 physical equations, providing a standard benchmark for symbolic regression research.
>
> The method also performed well on 20 more complex "bonus" equations, demonstrating its generalization ability, but robustness to non-physical or noisy data was not explicitly discussed.

## Connections to other papers (optional)
> It is related to genetic algorithms (e.g., Eureqa) and sparse regression methods but surpasses these traditional approaches by introducing neural networks and a recursive decomposition strategy.

## Remaining shortcomings (future work)
> The algorithm relies on neural network fitting, which may detect incorrect properties in noisy data or high-dimensional complex functions, leading to recursive decomposition failure.
>
> The brute-force search module can still be computationally expensive for very complex expressions, although decomposition alleviates this issue.
>
> Future work could extend the method to handle equations involving derivatives, integrals, or broader function classes, and further optimize hyperparameter adaptation and noise robustness.
