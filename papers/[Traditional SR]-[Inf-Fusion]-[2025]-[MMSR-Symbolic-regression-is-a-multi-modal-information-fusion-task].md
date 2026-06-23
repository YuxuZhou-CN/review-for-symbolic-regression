# [Traditional SR]-[Inf. Fusion]-[2025]-[MMSR: Symbolic regression is a multi-modal information fusion task]

*Paper download link: [https://doi.org/10.1016/j.inffus.2024.102681](https://doi.org/10.1016/j.inffus.2024.102681)*

*Code open source: [https://github.com/1716757342/MMSR](https://github.com/1716757342/MMSR)*

## Summary in one sentence
> MMSR redefines symbolic regression as a multi-modal information fusion task, aligning data and expression skeleton features through contrastive learning, and employing a joint training strategy to simultaneously optimize three loss functions: skeleton prediction, constant regression, and modality alignment.

## Summary of innovation in one sentence
> For the first time, symbolic regression is treated as a pure multi-modal problem, proposing a modality alignment mechanism based on contrastive learning and a single-stage multi-loss joint training strategy, significantly improving the accuracy and efficiency of expression search.

## An example illustrating the innovation of this paper
> Taking the expression y = 4.2*x2 + sin(x1) as an example, traditional pre-training methods treat it as a machine translation task, attempting to establish a word-by-word correspondence from data points to symbol sequences. However, there is no clear word alignment relationship between data and expression skeletons. MMSR, on the other hand, treats it as a multi-modal task: data points (numerical modality) and expression skeletons (symbolic modality) are two different modalities. Through contrastive learning, the features of matching data and skeletons are brought closer in the feature space, while non-matching pairs are pushed apart. For example, for this expression, the data encoder outputs feature F_xy, and the skeleton encoder outputs feature F_s. The contrastive loss forces the distance between F_xy and F_s to be smaller than the distance to features of other expression skeletons. Subsequently, the decoder fuses the aligned features through cross-attention, generates the skeleton sequence [+, *, c1, x2, sin, x1] and predicts the constant sequence [0, 0, 0.42, 0, 0, 0], and finally fine-tunes the constants with BFGS. This multi-modal perspective avoids the limitations of the machine translation assumption, allowing the model to understand the relationship between data and expressions more fundamentally.

## Framework Diagram
> ![framework](../images/MMSR.png)

**Framework Workflow Description**:

1. Data and Skeleton Encoding: Use SetTransformer as the data encoder to process input data points [X, y], leveraging its permutation invariance to extract data features F_xy; simultaneously, use a Transformer skeleton encoder to map the expression skeleton (e.g., [+, *, c1, x2, sin, x1]) to skeleton features F_s.
2. Modality Alignment: Align data features and skeleton features through the contrastive learning loss L_CON, bringing matching data-skeleton pairs closer in the feature space and pushing non-matching pairs apart, providing aligned modality representations for subsequent feature fusion.
3. Feature Fusion: In the first half of the decoder, pure skeleton features are encoded via self-attention; in the second half, cross-attention is used with skeleton features as queries (Q) and data features as keys (K) and values (V) to compute fused features, achieving multi-modal information fusion.
4. Expression Generation: The decoder autoregressively generates symbol sequences (skeleton) and constant sequences, uses beam search to produce multiple candidate expressions, optimizes constants with BFGS, and finally selects the expression with the highest fitting accuracy as the output.
5. Joint Training: Simultaneously optimize the cross-entropy loss (skeleton prediction), MSE loss (constant regression), and contrastive loss (modality alignment). The three losses are weighted and summed before backpropagation, enabling single-stage end-to-end training and avoiding insufficient feature fusion caused by staged training.

## Challenges in this paper and shortcomings of existing work
> 1) **Efficiency and generalization bottlenecks of traditional methods**: Genetic Programming (GP) methods are sensitive to hyperparameters, and expression complexity increases with the number of iterations; Reinforcement Learning methods (e.g., DSR) have low search efficiency, requiring model training from scratch for each problem without leveraging historical search experience. These methods show limited performance on benchmarks like SRBench and have long search times.
>
> 2) **Modality misjudgment in pre-trained models**: Existing large-scale pre-trained models (e.g., NeSymReS, Symformer) treat symbolic regression as a machine translation task, assuming a word alignment relationship between data and expression skeletons similar to natural language. However, data is a numerical set, and expressions are symbol sequences; they belong to fundamentally different modalities (like images and text), lacking explicit word-by-word correspondence. This misjudgment makes it difficult for models to fully understand the semantic association between data and expressions, leading to generated expressions that, while similar at the symbol level, may have suboptimal fitting accuracy.
>
> 3) **Deficiencies in constant optimization and training strategies**: Pre-trained models typically use BFGS for constant optimization, but BFGS is sensitive to initial values and prone to local optima. Furthermore, existing methods often employ staged training (first training the contrastive learning loss, then other losses), which is not conducive to the collaborative optimization of feature extraction and feature fusion modules, leading to a disconnect between modality alignment and expression generation. Although SNIP introduces contrastive learning, it adopts a two-stage strategy and still requires LSO methods to achieve good results, increasing training complexity.

## Key points of the method section
> The core innovation of MMSR lies in reframing symbolic regression as a multi-modal information fusion task and designing the corresponding model architecture and training strategy.
>
> 1) **Redefinition from a multi-modal perspective**: The authors point out that the input (data points) and output (expression skeleton) of symbolic regression belong to numerical and symbolic modalities, respectively, and there is no word alignment relationship between them as in natural language. Therefore, it is more suitable to be treated as a multi-modal task (e.g., image captioning). Based on this, MMSR adopts a dual-encoder structure: the data encoder uses SetTransformer, leveraging its permutation invariance to handle unordered data points; the skeleton encoder uses a Transformer to encode the expression skeleton (pre-order traversal sequence) into feature vectors.
>
> 2) **Modality alignment mechanism**: To facilitate subsequent feature fusion, MMSR introduces contrastive learning for modality alignment. Specifically, for each batch, data features F_xy and skeleton features F_s are constrained by the contrastive loss L_CON, so that matching data-skeleton pairs are close in the feature space and non-matching pairs are far apart. This alignment mechanism enables the model to learn the deep semantic correspondence between data and expressions, rather than superficial symbol matching.
>
> 3) **Feature fusion and decoding**: The decoder adopts a layered design: the first half contains only self-attention layers for encoding pure skeleton features; the second half introduces cross-attention layers, using skeleton features as queries (Q) and data features as keys (K) and values (V) to compute fused features. The fused features contain both data and skeleton information, providing rich context for subsequent generation. The decoder autoregressively generates symbol sequences (skeleton) and constant sequences, where constants are encoded using scientific notation (exponent and mantissa) to reduce learning difficulty.
>
> 4) **Joint training strategy**: MMSR employs single-stage multi-loss joint training, simultaneously optimizing three losses: cross-entropy loss L_CE (skeleton prediction), MSE loss L_MSE (constant regression), and contrastive loss L_CON. The three losses are weighted and summed using hyperparameters λ1, λ2, λ3. The authors demonstrate through experiments that joint training is more effective than staged training (first training the contrastive loss, then other losses) because joint training allows the feature extraction and feature fusion modules to collaborate better ("wearing-in").
>
> 5) **Training and inference process**: During training, MMSR uses approximately 10 million pairs of synthetic data (data points and expression skeleton pairs), iteratively optimized through the process shown in Algorithm 1. During inference, given new data points, a single forward pass yields the predicted skeleton and constants. Then, beam search generates multiple candidates, constants are fine-tuned with BFGS, and the expression with the highest fitting accuracy is selected.

## Most impressive point
> Redefining symbolic regression as a multi-modal information fusion task and designing a contrastive learning alignment mechanism and single-stage joint training strategy. This perspective shift fundamentally changes the problem modeling approach, avoiding the limitations of the machine translation assumption.

## Inspiration for us
> It inspires us to carefully analyze the essential differences between input and output data when dealing with cross-modal tasks, rather than blindly applying existing paradigms. Multi-modal alignment and joint training strategies can be extended to other scientific discovery tasks (e.g., physical law discovery, chemical reaction prediction).

## Is the idea easy to conceive?
> Moderate. Proposing a multi-modal perspective requires breaking away from the inertial thinking of machine translation, but contrastive learning and joint training are already mature applications in CV/NLP, and their transfer to symbolic regression is a reasonable innovation.

## Is it groundbreaking?
> Relatively high. It is the first to treat symbolic regression as a pure multi-modal problem and design a complete modality alignment and fusion framework, which is groundbreaking at the methodological level.

## Is it a hot topic?
> Yes. Both symbolic regression and multi-modal learning are current hot topics, and combining them attracts significant attention.

## Other points to add (optional)
> 1) Constant encoding using scientific notation (exponent + mantissa) effectively reduces the difficulty of constant prediction and is more stable than direct numerical regression. 2) The data encoder chooses SetTransformer over standard Transformer because data points have permutation invariance, and SetTransformer naturally satisfies this property through induced point attention. 3) The code is open source, facilitating reproduction and subsequent research.

## Relevance to other papers (optional)
> Compared to pre-trained models like NeSymReS and Symformer, MMSR no longer treats SR as machine translation but as a multi-modal task; compared to SNIP, MMSR uses single-stage joint training instead of two-stage training, avoiding the problem of insufficient feature fusion.

## Remaining shortcomings (future work)
> 1) The model relies on a large amount of synthetic training data, and its generalization ability in real-world scenarios needs further validation. 2) Contrastive learning requires carefully designed positive and negative sample pairs, and the negative sample sampling strategy may affect the alignment effect. 3) Currently, it only handles single-output expressions; future work could extend to multi-output or system of equations scenarios.
