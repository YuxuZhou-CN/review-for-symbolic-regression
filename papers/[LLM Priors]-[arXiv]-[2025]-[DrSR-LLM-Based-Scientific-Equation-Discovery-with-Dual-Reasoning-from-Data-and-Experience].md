# [Large Language Models Improve Search Algorithms] - [Arxiv] - [2025] - [DrSR: LLM based Scientific Equation Discovery with Dual Reasoning from Data and Experience]

*Paper download link: [https://arxiv.org/abs/2506.04282](https://arxiv.org/abs/2506.04282)*

*Is the code open source: [No code](https://github.com/)*

## One-sentence Summary of Content
> DrSR, through a dual-path reasoning mechanism of "data-driven insight generation" and "experience-driven strategy summarization," empowers large language models to analyze data like a scientist, reflect on successes and failures, and optimize models, thereby achieving scientific equation discovery.

## One-sentence Summary of Innovation
> Proposes a dual-path reasoning framework: data insight extraction for structural features + experience reflection to build an idea library, forming a closed-loop iteration of "analysis-generation-review," significantly improving the accuracy, generalization, and search efficiency of symbolic regression.

## Example Illustrating the Innovation
> Taking nonlinear damped oscillation system modeling as an example, after only 1000 iterations, DrSR generated an expression of the form 0.8sin(x) - 0.5xv - 0.5v³ - 0.2x³ (error reduced to the 10⁻⁵ level), while the baseline LLM-SR could only generate a suboptimal equation after 2000 iterations, demonstrating the advantage of "direction-aware" exploration.

## Framework Diagram
> ![framework](../images/drsr.png)

**Framework Workflow Description**:

1. **Data Analysis Module**: A structure-insight LLM analyzes mapping relationships between variables (monotonicity, nonlinearity, correlation) and locates data segments that are "not well-fitted" based on residuals.

2. **Experience Summarization Module**: Equation results are classified into "better/worse/not executable" categories. An experience-based LLM reflects on these and stores them as ideas in a knowledge base.

3. **Equation Generation Module**: A master LLM integrates the problem description, data analysis conclusions, and idea library experience to generate an equation skeleton. The BFGS optimizer fits the parameters, and the process proceeds to the next iteration.

## Challenges and Limitations of Existing Work
> Existing LLM-based symbolic regression methods (e.g., LLM-SR) overly rely on the model's internal priors, lacking a clear understanding of the current data and systematic reflection on failed results. This leads to "blind guessing" in equation search, limiting efficiency and robustness.

## Most Impressive Point
> The design of three "virtual scientists" (a data scientist responsible for insight into variable relationships, a theoretical scientist responsible for summarizing failure lessons and success experiences, and an experimental scientist responsible for testing hypotheses and optimizing models) working collaboratively introduces expert collaborative thinking into the symbolic regression framework.

## Inspiration for Us
> The dual reasoning mechanism of data-driven and experience-driven approaches can be applied to other scientific discovery tasks; the concept of an idea library can be transferred to build domain-specific experience pools; the multi-role collaborative framework design provides a new paradigm for LLM applications in complex tasks.

## Is the Idea Easy to Conceive?
> **The innovation is clear and verifiable**: The concept of dual-path reasoning is intuitive and easy to understand, but the specific implementation (how to design effective feedback classification, how to build a high-quality idea library) requires deep thought; the ablation experiments are well-designed, verifying that both mechanisms are indispensable.

## Is it Groundbreaking?
> **Yes, it is groundbreaking**: It is the first to integrate "data understanding + experience reflection" into a closed-loop search framework, proposing an iterative modeling paradigm akin to a scientist's research thinking, rather than simply using LLMs as equation generators.

## Is it a Hot Topic?
> **Yes, it is a hot topic**: Using LLMs for scientific discovery (AI4Science) is a current research hotspot. The combination of symbolic regression and LLMs is particularly noteworthy (e.g., LLM-SR, LaSR, and DrSR constitute the main work in this direction).

## Other Points to Add (Optional)
> DrSR has been integrated into the ScienceOne platform and has good model compatibility (not dependent on a specific LLM). Experiments have been validated on interdisciplinary datasets from physics, chemistry, biology, materials science, etc., covering a wide range.

## Connections to Other Papers (Optional)
> - Complementary to LLM-SR: LLM-SR emphasizes "program representation + experience pool," while DrSR emphasizes "data understanding + experience reflection."
> - Complementary to LaSR: LaSR uses a concept library to connect search "islands," while DrSR uses dual-path reasoning to enhance data perception and strategy learning.
> - The three can be combined: LaSR's concept abstraction + DrSR's data insight + LLM-SR's program representation could form a stronger framework.

## Remaining Limitations (Future Work)
> 1. Output fluctuation: The inherent randomness of LLM generation leads to some equations having structural redundancy or complex expressions.
> 2. Limited modality: Currently only supports structured numerical data, not multi-modal inputs like images or charts.
> 3. The mechanism for long-term experience accumulation is not yet fully developed, and cross-task reasoning capabilities need improvement.
