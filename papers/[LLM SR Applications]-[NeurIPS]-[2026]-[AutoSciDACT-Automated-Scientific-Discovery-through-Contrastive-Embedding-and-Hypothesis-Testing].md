# [Application of Large Language Models in Symbolic Regression] - [NeurIPS] - [2026] - [AutoSciDACT: Automated Scientific Discovery through Contrastive Embedding and Hypothesis Testing]

*Paper download link: [https://doi.org/10.48550/arXiv.2510.21935](https://doi.org/10.48550/arXiv.2510.21935)*

*Is the code open source: [No code](https://github.com/)*

## Summary in One Sentence
> AutoSciDACT proposes an end-to-end pipeline that combines contrastive learning for dimensionality reduction with NPLM hypothesis testing to automatically detect and statistically quantify distribution-level anomalies in scientific data.

## Summary of Innovation in One Sentence
> This work is the first to unify supervised contrastive learning with NPLM statistical testing into a cross-domain scientific discovery pipeline, achieving sensitive detection of subtle anomaly signals with statistical significance quantification.

## Example Illustrating the Innovation
> In the particle physics JETCLASS dataset, traditional anomaly detection methods typically only flag individual outlier points. AutoSciDACT, through supervised contrastive learning, compresses high-dimensional jet data into a 4-dimensional embedding space, then uses the NPLM framework to detect distribution-level shifts caused by H→b¯b decay signals. For instance, when only 1% of Higgs boson decay signals are injected into background data, NPLM can detect this subtle anomaly with a statistical significance exceeding 5σ. This is possible because the contrastive embedding preserves semantic features while NPLM is highly sensitive to density changes in the embedding space. This end-to-end approach avoids the need to pre-specify a signal model, enabling truly unsupervised scientific discovery.

## Framework Diagram
> ![framework](../images/AutoSciDACT.png)

**Framework Workflow Description**:

1. Supervised Contrastive Learning Pre-training: Train an encoder using scientific simulation data or expert-annotated data. By defining samples of the same class as positive pairs and samples of different classes as negative pairs, high-dimensional raw data is compressed into a low-dimensional semantic embedding space.
2. Embedding Space Construction: Discard the projection head and use the trained encoder to map unseen data into low-dimensional embeddings, preparing feature representations for subsequent statistical testing.
3. Reference and Observation Dataset Preparation: Construct a reference distribution R from known background classes, and inject a small amount of anomaly signal into the observation dataset D to simulate a real scientific discovery scenario.
4. NPLM Hypothesis Testing Execution: Apply the NPLM algorithm in the embedding space. Learn the density ratio between the data and the reference distribution using kernel methods, and compute the likelihood ratio test statistic.
5. Statistical Significance Calibration: Generate the distribution of the test statistic under the null hypothesis through pseudo-experiments, compute empirical p-values and Z-scores, and quantify the statistical confidence of the anomaly discovery.

## Challenges and Limitations of Existing Work
> 1) High-dimensional noise and statistical quantification challenges in scientific data: Modern scientific datasets typically have hundreds to thousands of dimensions and contain significant noise. Traditional anomaly detection methods, such as reconstruction-based autoencoders or classifiers, primarily focus on instance-level anomalies and lack the ability to statistically quantify distribution-level shifts. Existing contrastive anomaly detection methods (e.g., CADet), while using two-sample tests, still rely on AUROC as the primary evaluation metric and cannot provide the statistical significance statements required for scientific discovery.
>
> 2) Curse of dimensionality in existing statistical tests: Traditional goodness-of-fit tests are effective in univariate settings but fail in high-dimensional spaces due to the curse of dimensionality. Multivariate extensions like the Mahalanobis distance test assume Gaussianity and are sensitive to covariance estimation, limiting their applicability to complex scientific data. Although machine learning methods such as MMD and C2ST offer non-parametric alternatives, they typically require large sample sizes and are insensitive to subtle signals.
>
> 3) Limitations of domain-specific methods and the lack of a unified framework: Individual studies in fields such as astronomy, particle physics, and histology have combined contrastive learning with anomaly detection, but these methods are designed for specific domains and lack cross-domain generality. Furthermore, these methods often rely on specific signal models or require extensive domain knowledge for feature engineering, limiting their automation in discovering unknown new phenomena.

## Key Points of the Method Section
> The core of the AutoSciDACT method is a two-stage pipeline: a contrastive learning pre-training stage for dimensionality reduction and an NPLM discovery stage for statistical hypothesis testing.
>
> 1) Supervised Contrastive Learning Pre-training: This method employs supervised contrastive learning (SupCon) as the dimensionality reduction backbone, rather than traditional self-supervised contrastive learning. The key innovation is leveraging high-quality simulation data or expert-annotated data, abundant in scientific fields, to define positive and negative pairs: positive pairs from samples of the same class, negative pairs from samples of different classes. The loss function combines the SupCon loss and an optional cross-entropy classification loss, controlled by a hyperparameter λ_CE for the classification task weight. The encoder architecture is tailored to the data type: simple MLP for synthetic data, 1D ResNet for gravitational wave data, Particle Transformer for particle physics data, EfficientNet-B0 for histology images, and ResNet-50 for CIFAR images. All encoders output a fixed 4-dimensional embedding to ensure the feasibility of subsequent statistical tests.
>
> 2) NPLM Hypothesis Testing Framework: The discovery stage uses the NPLM algorithm for distribution-level anomaly detection. NPLM is based on the likelihood ratio test framework, parameterizing the alternative hypothesis with a trainable model f_w(x) as p(x|H_w)=p(x|H_0)exp[f_w(x)]. In implementation, this problem is reformulated as a binary classification task between data (labeled y=1) and reference samples (labeled y=0) in the embedding space. The model uses Nyström-approximated kernel methods, containing M~√(|D|+|R|) Gaussian kernels, and is trained by minimizing a regularized weighted binary cross-entropy loss. The reference sample size |R| is typically much larger than the observation data |D| and is reweighted to ensure the expected yield under the null hypothesis matches the experimental expectation.
>
> 3) Kernel Width Selection and Ensemble Strategy: The sensitivity of NPLM is highly dependent on kernel width selection. To enhance robustness, this method uses an extended version considering six different kernel widths: the 1st, 25th, 50th, 75th, 99th percentiles, and twice the 99th percentile of the pairwise distance distribution of a subset of the training set. These kernel widths are combined by averaging p-values to mitigate the "look-elsewhere effect" and improve detection capability for various anomaly patterns. Statistical significance is calibrated via pseudo-experiments: datasets under the null hypothesis are generated and test statistics are computed to form an empirical distribution T_0, from which empirical p-values are calculated. For large deviations (e.g., Z>5σ), an asymptotic χ² distribution approximation is used to avoid the computational cost of numerous pseudo-experiments.

## Most Impressive Point
> The most impressive aspect is the seamless integration of the powerful representation capability of supervised contrastive learning with the rigorous statistical testing of NPLM. This achieves highly sensitive detection of subtle anomaly signals (as low as 1% injection rate) in a mere 4-dimensional embedding space, and demonstrates consistent superior performance across multiple scientific domains (astronomy, particle physics, histology, images), proving its cross-domain generality.

## Inspiration for Us
> This work inspires us that combining deep learning representation learning with classical statistical hypothesis testing can be highly powerful in scientific discovery tasks. Furthermore, leveraging domain knowledge (e.g., simulation data, expert annotations) through supervised contrastive learning to inject priors can effectively overcome noise issues in high-dimensional data, providing a scalable framework for automated scientific discovery.

## Ease of Idea Generation
> Moderately difficult. Although contrastive learning and hypothesis testing are existing techniques, systematically integrating them into an end-to-end pipeline and customizing it for the specific needs of scientific discovery (e.g., statistical quantification, distribution-level detection) requires deep cross-domain insight and engineering implementation capability.

## Novelty
> Possesses strong novelty. This is the first work to unify supervised contrastive learning with NPLM statistical testing into a cross-domain scientific discovery pipeline, emphasizing the statistical quantification of distribution-level anomalies rather than just instance-level detection, with innovation in both methodological integration and application positioning.

## Relevance to Current Hot Topics
> Belongs to a hot topic area. Automated scientific discovery, AI for Science, and the intersection of anomaly detection with statistical learning are all current hot directions in machine learning research, and this work closely aligns with these trends.

## Other Points to Add (Optional)
> 1) Embedding Dimension Selection: The paper fixes the embedding dimension to 4 and studies the impact of larger embedding dimensions in Appendix B.3, finding that 4 dimensions achieve a good balance between statistical test feasibility and representation capability.
>
> 2) Specific Data Processing: Different datasets use different encoder architectures (e.g., ParT for particle physics, 1D ResNet for gravitational waves), and the construction, signal injection ratios, and reference/observation set sizes for each dataset are described in detail (see Appendix A and Table 1).
>
> 3) Comprehensive Baseline Comparison: The paper not only compares with the Mahalanobis distance test but also introduces two supervised baselines (ordinary supervision and ideal supervision), clearly demonstrating NPLM's ability to approach supervised method performance in an unsupervised setting.

## Connections to Other Papers (Optional)
> The paper explicitly contrasts its approach with self-supervised contrastive learning methods like SimCLR and MoCo, as well as contrastive anomaly detection works like CADet. In terms of hypothesis testing, it references methods such as MMD, C2ST, and density ratio estimation, noting that NPLM originates from high-energy physics and is more sensitive to subtle deviations. It also mentions the limitations of autoencoders and semi-supervised classifiers in anomaly scoring.

## Remaining Limitations (Future Work)
> 1) Dependence on Labeled Data: Supervised contrastive learning requires a large amount of labeled data (from simulations or experts), which can be a bottleneck in scientific fields where annotations are scarce. Future work could explore semi-supervised or self-supervised variants to reduce labeling requirements.
>
> 2) Computational Cost: NPLM requires numerous pseudo-experiments for calibration, which can be computationally expensive, especially with large-scale data or high-dimensional embeddings. The paper mentions asymptotic approximations for large deviations, but more efficient calibration methods are worth investigating.
>
> 3) Embedding Dimension Limitation: The fixed 4-dimensional embedding may not capture all semantic information of certain complex datasets. Although the appendix studies larger dimensions, how to adaptively select the optimal embedding dimension requires further exploration.
>
> 4) Signal Interpretability: While the pipeline can detect anomalies and quantify significance, it does not provide physical or domain-specific explanations for the nature of the anomaly. Future work could integrate interpretability tools to help scientists understand newly discovered phenomena.
