# [Traditional SR] - [Proc. R. Soc. A] - [2018] - [Sparse Identification of Nonlinear Dynamics for Model Predictive Control in the Low-Data Limit]

*Paper download link: [https://doi.org/10.1098/rspa.2018.0335](https://doi.org/10.1098/rspa.2018.0335)*

*Code open source: [https://github.com/eurika-kaiser/SINDY-MPC](https://github.com/eurika-kaiser/SINDY-MPC)*

## Summary in One Sentence
> This paper proposes the SINDY-MPC framework, which extends the Sparse Identification of Nonlinear Dynamics (SINDY) method to model identification including actuation effects and integrates it with Model Predictive Control (MPC), achieving efficient, interpretable data-driven control of nonlinear systems under conditions of limited data and noise.

## Summary of the Core Contribution
> The main contribution is the development of the novel SINDY-MPC architecture, which requires less data, is more computationally efficient, and is more robust to noise than neural network models, while outperforming linear data-driven models. It is suitable for scenarios requiring rapid online identification and control after abrupt system dynamic changes.

## An Example Illustrating the Novelty
> A specific example of the novelty is demonstrated in the control application of the chaotic Lorenz system. Traditional data-driven methods (e.g., neural networks) require a large amount of training data to learn an effective control model in this scenario and are prone to overfitting and poor generalization with limited data. SINDY-MPC, by constructing a large library of candidate functions including nonlinear terms (e.g., product terms of x, y, z) and the actuation term u, uses sparse regression (e.g., Sequential Thresholded Least-Squares) to automatically identify the key dynamic terms from a small amount of noisy data. For instance, it might identify a parsimonious model of the form dx/dt = σ(y - x) + αu from the data, retaining only a few necessary terms. This model is not only physically interpretable but can also be directly embedded into the MPC optimization framework for efficient trajectory tracking. Compared to neural network black-box models, SINDY-MPC achieves better control performance with only tens of data points, has faster computation, and can handle rapid online re-identification after system parameter changes.

## Framework Diagram
> ![framework](../images/SINDY-MPC.png)

**Framework Workflow Description**:

1.  Data Acquisition and Preprocessing: Collect noisy state measurements and actuation input data from the nonlinear dynamical system, potentially including new dynamic data after a system change, providing the basis for model identification.
2.  Extended SINDY Model Identification: Construct a large candidate library containing nonlinear basis functions (e.g., polynomials, trigonometric functions) and actuation terms. Perform sparse regression on the state derivatives, using algorithms like Sequential Thresholded Least-Squares to select the minimum number of key terms, resulting in a parsimonious, interpretable dynamical model including actuation.
3.  Model Validation and Integration: Validate the predictive accuracy of the identified SINDY model on independent data. Then, embed it as the internal prediction model within the Model Predictive Control (MPC) framework, setting control objectives and constraints.
4.  Online Control and Optimization: MPC performs rolling optimization of the control input sequence over a future horizon based on the SINDY model, implements the first control step, and can re-trigger SINDY identification as new data arrives, enabling adaptive control.

## Challenges and Limitations of Existing Work
> 1) Limited Data and Online Identification Challenge: Many practical control systems (e.g., after aircraft failure, in biomedical therapy) can only obtain a very small amount of data after a dynamic change. Traditional machine learning methods (e.g., neural networks) require large training datasets, making it difficult to quickly identify models online in this low-data limit. They may also overfit and generalize poorly, failing to support control decisions in a timely manner.
>
> 2) Lack of Model Interpretability and Integration of Physical Constraints: Existing data-driven methods (e.g., neural networks, Volterra series, subspace identification) often produce black-box models lacking physical interpretability. They are not easily amenable to incorporating known constraints like symmetries or conservation laws, limiting their application in safety-critical control and deep understanding of model behavior.
>
> 3) Computational Efficiency and Noise Robustness Issues: Complex models like neural networks are time-consuming to train and have high online computational costs. They are also sensitive to data noise, facing bottlenecks in efficiency and robustness for real-time control scenarios. Conversely, simple linear models (e.g., DMDc), while computationally fast, struggle to capture strong nonlinear dynamics, resulting in limited control performance.

## Key Points of the Method Section
> The core of the method is the SINDY-MPC framework, focusing on extending SINDY to identify models with actuation and integrating it with MPC. The specific process is as follows:
>
> 1) Extended SINDY Model Identification Process: First, for systems with actuation, collect state data X, actuation data U, and estimated state derivatives Ẋ. Construct a large candidate function library Θ(X,U), containing nonlinear terms of the states (e.g., polynomials, trigonometric functions) and actuation terms along with their nonlinear combinations. Then, solve Ẋ = Θ(X,U)Ξ via sparse regression, where Ξ is the sparse coefficient matrix. The key optimization employs algorithms like Sequential Thresholded Least-Squares (STLS), which iteratively thresholds small coefficients to promote sparsity, thereby automatically selecting the minimum number of library terms to characterize the dynamics, resulting in a parsimonious, interpretable ordinary differential equation model. This extension allows SINDY to simultaneously identify the system's internal dynamics and actuation effects.
>
> 2) Sparsity Promotion and Optimization Strategy: Sparsity is the core of SINDY, achieved via L1 regularization or STLS. The STLS process includes: an initial least-squares fit, applying a threshold to the coefficients (based on noise level or cross-validation), discarding terms with coefficients below the threshold, refitting on the remaining terms, and iterating until convergence. This ensures the model retains only the key terms supported by the data, avoiding overfitting and improving generalization. The paper also mentions the possibility of incorporating physical constraints (e.g., energy conservation) as optimization constraints to further enhance model reliability.
>
> 3) Integration with MPC and Implementation Details: The identified SINDY model serves as the internal prediction model embedded within MPC. At each control cycle, MPC solves a finite-horizon optimization problem: minimizing tracking error and control cost, subject to the SINDY model dynamic constraints and input/state constraints. The optimization is typically solved online via numerical methods (e.g., quadratic programming). The framework supports online re-identification: when system dynamics change, the SINDY model is quickly updated with new data, allowing MPC to adapt to the new dynamics. Experiments show that this integration outperforms neural network MPC and linear DMDc-MPC in terms of control performance, data efficiency, and computational speed.

## Most Impressive Point
> The most impressive point is the ability of SINDY-MPC to maintain excellent control performance even with extremely low data volumes. For example, in controlling the chaotic Lorenz system, it can identify an effective model using only tens of noisy data points and achieve stable tracking, whereas neural networks require hundreds or thousands of data points and perform worse. This highlights the powerful advantage of the sparsity prior and parsimonious modeling in data-scarce scenarios.

## Inspiration for Us
> The inspiration for us is that in data-driven control, one should not blindly pursue complex black-box models but should focus on model interpretability and physical consistency. The sparse identification idea of SINDY can be generalized to other fields, i.e., extracting essential features from small amounts of data by constructing an over-complete library and promoting sparsity. Furthermore, the combination of MPC with interpretable models provides a new avenue for safety-critical real-time control.

## Is the Idea Easy to Conceive?
> The idea has some difficulty but is not entirely groundbreaking. Using sparse regression for dynamics identification (SINDY) was prior work. The novelty here lies in extending it to systems with actuation and combining it with MPC. This requires knowledge fusion across system identification and control domains, but the approach is straightforward, and the implementation difficulty is moderate.

## Is it Groundbreaking?
> It possesses strong novelty. Although SINDY itself had been studied, its integration with MPC for low-data-limit control is proposed systematically for the first time. The experiments demonstrate comprehensive advantages over mainstream methods (neural networks, linear models), opening a new direction for data-driven control.

## Is it a Hot Topic?
> Yes, it belongs to a hot topic area. Data-driven control, interpretable machine learning, and sparse modeling are all current research hotspots. This paper combines these directions and is published in a prestigious journal, aligning with the trends.

## Other Points to Add (Optional)
> 1) Experiments cover various systems: including the chaotic Lorenz system (testing nonlinear and chaotic control), a simplified F8 aircraft model (testing flight control), and an HIV treatment model (testing biomedical applications), demonstrating the broad applicability of the framework.
> 2) Noise Robustness: The paper emphasizes that SINDY-MPC has good robustness to data noise; sparsity helps filter out noise effects, whereas neural networks are susceptible to noise interference.
> 3) Computational Efficiency Comparison: SINDY model training and MPC online optimization are faster than neural networks, making it more suitable for real-time applications. The paper provides specific computation time comparisons.

## Connections to Other Papers (Optional)
> It is directly related to the original Sparse Identification of Nonlinear Dynamics (SINDY) paper [2], extending it to scenarios with actuation. It compares with Dynamic Mode Decomposition with control (DMDc) [1,32], a linear method, showing SINDY's superiority in capturing nonlinearity. It contrasts with neural network MPC [26,27], highlighting advantages in data efficiency and interpretability.

## Remaining Limitations (Future Work)
> Limitations include: SINDY relies on state derivative estimation, which can be inaccurate with high noise; the candidate library needs to be predefined and may miss unaccounted dynamics; for very high-dimensional systems, the library size explosion can pose computational challenges. Future work could explore adaptive library construction, combining deep learning for automatic feature learning, extending to control of partial differential equations, and validation on more real-world hardware platforms.
