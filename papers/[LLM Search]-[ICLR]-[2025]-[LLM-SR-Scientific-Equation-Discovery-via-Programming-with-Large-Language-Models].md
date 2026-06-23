# [Large Language Models Improve Search Algorithms] - [ICLR] - [2025] - [LLM-SR: Scientific Equation Discovery via Programming with Large Language Models]

*Paper download link: [https://arxiv.org/abs/2404.18400](https://arxiv.org/abs/2404.18400)*

*Code open source: [https://github.com/deep-symbolic-mathematics/LLM-SR](https://github.com/deep-symbolic-mathematics/LLM-SR)*

## One-sentence Summary
> LLM-SR reformulates equation discovery as a search problem of "program generation + inner parameter fitting + scoring feedback iteration," where the LLM generates equation program skeletons, a numerical optimizer fits the parameters, and a negative MSE score drives the next round of generation and experience pool sampling.

## One-sentence Summary of Innovation
> For the first time, it combines the scientific prior of LLMs with evolutionary search for equation programs, proposing the "equation as program" representation method and a multi-island experience pool mechanism, achieving better fitting accuracy and cross-domain generalization with fewer iterations.

## Example Illustrating the Innovation
> In the E. coli growth rate task, the OOD NMSE of LLM-SR is approximately 0.0037, while other methods have an OOD NMSE > 1, a significant gap. This indicates that the equations discovered by LLM-SR are closer to the true biological mechanism, rather than merely fitting the training data distribution.

## Framework Diagram
> ![framework](../images/llm-sr.png)

**Framework Workflow Description**:

1. **LLM Generator**: Based on the task description T and historical feedback, generates candidate "equation program skeletons" (code), essentially a proposal distribution.

2. **Parameter Fitter**: For each skeleton with a fixed structure, uses the BFGS or Adam optimizer to fit parameters, solving for min params MSE.

3. **Scorer**: Calculates predictions using the fitted parameters and computes the negative MSE as the score.

4. **Experience Pool Maintenance**: Maintains a multi-island experience pool. In each round, only candidates that can improve the best score of their respective island are added, using clustering to maintain diversity.

5. **Search and Selection**: Repeatedly samples multiple candidate programs and selects the current best f*.

6. **Feedback Update**: Feeds high-scoring candidates and reasons for failure back to the LLM as feedback for iterative improvement.

## Challenges and Limitations of Existing Work
> Traditional symbolic regression relies on high-cost search and is prone to local optima; existing LLM methods neglect domain-specific prior knowledge; limited representations like expression trees constrain the expressive power of the equation search space.

## Most Impressive Point
> The "equation as program" representation method: using program functions instead of expression trees to represent equations naturally allows for rich structures like if/clip/ODE solver calls, solving the problem of limited representational capacity in traditional symbolic regression.

## Inspiration for Us
> Programmatic representation can be extended to more complex scientific modeling scenarios (e.g., piecewise functions, conditional constraints); the diversity maintenance strategy of the multi-island experience pool is worth learning from; the decoupled design of inner parameter optimization and outer structure search can improve search efficiency.

## Is the Idea Easy to Conceive?
> **The innovation is systematic and complete**: It organically combines LLM priors, program representation, numerical optimization, and experience management; the ablation study design is comprehensive, validating the contribution of each component; however, the overall system is complex, and engineering implementation is challenging.

## Is it Pioneering?
> **Yes, it is pioneering**: It is the first to combine the program generation capability of LLMs with symbolic regression; the proposal of the multi-island experience pool solves the diversity problem in LLM-based search; it lays the foundation for subsequent works like DrSR and LaSR.

## Is it a Hot Topic?
> **Yes, it is a hot topic**: Accepted at ICLR 2025, the combination of AI4Science and LLMs is a current absolute hotspot; LLM-SR is one of the most widely cited LLM methods in the symbolic regression field.

## Other Points to Add (Optional)
> The paper designs 4 new interdisciplinary tasks (Nonlinear Oscillator 1/2, E. coli Growth, Stress-Strain) to avoid LLMs memorizing public benchmarks like Feynman, ensuring fair evaluation.

## Connections to Other Papers (Optional)
> - Complementary to DrSR: LLM-SR emphasizes program representation and experience pools, while DrSR emphasizes data understanding and experience reflection.
> - Complementary to LaSR: LLM-SR uses an "experience pool" to manage historical hypotheses, while LaSR uses a "concept library" to manage abstract knowledge.
> - Potential Combination: LaSR's concept abstraction + DrSR's data insight + LLM-SR's program representation could form a stronger framework.

## Remaining Limitations (Future Work)
> 1. The method heavily relies on LLM capability and training data quality, which may introduce bias or gaps in certain scientific domains.
> 2. The computational cost of iterative LLM queries and parameter optimization may be high for large-scale problems.
> 3. Further integration of physical constraints/stability priors and uncertainty estimation is possible.
