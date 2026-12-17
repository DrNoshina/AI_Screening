# Figure captions

**Figure 1.** Dataset composition and cleaning. (a) Number of ASD and typically developing (TD) facial images per dataset and original split after near-duplicate removal. (b) Development images removed: near-duplicates of test images (pHash Hamming distance ≤ 5; 61 images) and images flagged as probable label noise by out-of-fold predictions (105 images). Test sets T1 and T2 were never modified.

*File: Fig01_dataset_overview.png / Fig01_dataset_overview.pdf*

**Figure 2.** Low-level domain shift between the two datasets. (a) Brightness and (b) contrast of the original images by dataset and class (boxes: interquartile range; line: median); D is the two-sample Kolmogorov–Smirnov statistic between datasets. (c) Mean normalised grey-level histograms.

*File: Fig02_domain_shift.png / Fig02_domain_shift.pdf*

**Figure 3.** Out-of-fold label-noise filtering of the development data for (a) Kaggle and (b) YTUIA. Each image is scored by a model that never saw it (5-fold grouped cross-validation); images whose given label receives a probability below 0.10 (dashed line) were removed, capped at 6% per dataset and class.

*File: Fig03_label_noise_filter.png / Fig03_label_noise_filter.pdf*

**Figure 4.** Training dynamics of DAHF-Net. (a) Total training objective (classification, auxiliary branch and domain losses, with Mixup/CutMix), (b) validation binary cross-entropy and (c) validation AUC and accuracy of the EMA model. The dashed line marks the selected checkpoint (epoch 9); training stopped early after 8 epochs without improvement.

*File: Fig04_training_dynamics.png / Fig04_training_dynamics.pdf*

**Figure 5.** Receiver operating characteristic curves on (a) T1, (b) T2 and (c) the pooled test set for DAHF-Net, its 5-fold ensemble, the best single backbone, the FPPR fusion rule over the four backbones, the federated model and the distilled edge student. AUC values in parentheses.

*File: Fig05_roc_curves.png / Fig05_roc_curves.pdf*

**Figure 6.** Confusion matrices of DAHF-Net (top row, a–c) and its 5-fold ensemble (bottom row, d–f) on T1, T2 and the pooled test set, at the decision threshold selected on the validation set. Cells show counts and row percentages.

*File: Fig06_confusion_matrices.png / Fig06_confusion_matrices.pdf*

**Figure 7.** Pooled test performance of all models with 95% bootstrap confidence intervals (1,000 resamples): (a) accuracy and (b) AUC. Colours/markers denote proposed models, baselines (single backbones and training-free fusion rules), privacy-preserving and edge variants, and ablations.

*File: Fig07_model_comparison_ci.png / Fig07_model_comparison_ci.pdf*

**Figure 8.** Ablation study. (a) When both datasets are labelled (protocol P4), removing CDSM or DANN does not reduce pooled accuracy (differences not significant, McNemar test), and knowledge distillation is compared for the edge student. (b) When only Kaggle is labelled and YTUIA is available unlabelled, the full model transfers best; stars give the Holm-corrected McNemar significance versus the full DAHF-Net (* p < 0.05, ** p < 0.01, *** p < 0.001; n.s. not significant).

*File: Fig08_ablations.png / Fig08_ablations.pdf*

**Figure 9.** Cross-dataset generalisation. Models are trained with labels from one dataset only (DAHF-Net additionally sees unlabelled images of the other dataset) and tested on both test sets: (a) Kaggle → YTUIA, (b) YTUIA → Kaggle. p-values compare DAHF-Net and the ERM baseline on the unseen dataset (paired McNemar and DeLong tests).

*File: Fig09_cross_domain.png / Fig09_cross_domain.pdf*

**Figure 10.** Federated learning across two clinics. (a) Test accuracy of the centralized DAHF-Net and the federated DAHF-Net (FedBN with FedProx and server-side EMA), with clinic-specific or one global decision threshold. (b) Validation AUC of each clinic per communication round; the dashed line marks the selected round. Total communication: 32.8 GB over 26 rounds; no images left either clinic.

*File: Fig10_federated.png / Fig10_federated.pdf*

**Figure 11.** Edge–fog collaborative inference. (a) Pooled test accuracy versus the share of cases offloaded from the INT8 edge model to the fog DAHF-Net, swept over the confidence threshold τ; τ = 0.80 was selected on the validation set (29% offloaded, accuracy 0.929 versus 0.926 for fog-only). (b) Mean end-to-end latency per image for three network conditions (edge CPU time + offloaded share × (upload + fog inference)).

*File: Fig11_edge_fog.png / Fig11_edge_fog.pdf*

**Figure 12.** Accuracy–efficiency trade-off: pooled test accuracy versus (a) floating-point operations per image and (b) size of the stored weights, for the single backbones, DAHF-Net and the distilled EfficientNet-B0 edge student (FP32 and INT8).

*File: Fig12_efficiency.png / Fig12_efficiency.pdf*

**Figure 13.** Reliability diagram on the pooled test set (10 confidence bins). ECE: expected calibration error.

*File: Fig13_calibration.png / Fig13_calibration.pdf*

**Figure 14.** Grad-CAM maps of the four DAHF-Net branches and the attention-weighted fusion map for one correctly classified test image per dataset and class. α is the per-image attention weight of each branch. Faces are blurred for privacy; maps explain the predicted class at the validation threshold.

*File: Fig14_gradcam_branches.png / Fig14_gradcam_branches.pdf*

**Figure 15.** Three complementary explanations of DAHF-Net on the same test images: fusion-weighted Grad-CAM, LIME (SLIC superpixels, 1,000 perturbations) and SHAP (partition explainer with blur masker). Positive evidence for the predicted class is shown.

*File: Fig15_xai_methods.png / Fig15_xai_methods.pdf*

**Figure 16.** Facial-region analysis of the explanations. (a) Mean share of positive attribution falling into each region of the alignment template for each explanation method; the last row gives the area of each region. (b) Share of Grad-CAM attribution on the background for DAHF-Net, its ablations and the edge student; lower values indicate less reliance on non-facial shortcuts.

*File: Fig16_region_attribution.png / Fig16_region_attribution.pdf*

**Figure 17.** Faithfulness of the explanations: area under the deletion and insertion curves (probability of the predicted class while the most relevant pixels are progressively blurred out or revealed), mean with 95% confidence interval over the explained test images; a random map is the reference.

*File: Fig17_faithfulness.png / Fig17_faithfulness.pdf*

**Figure 18.** Do the learned attention weights reflect real branch contributions? (a) Mean attention weight and mean exact Shapley share (4-player game over the branch embeddings) per backbone. (b) Attention weight versus Shapley share for every test image and branch.

*File: Fig18_branch_contribution.png / Fig18_branch_contribution.pdf*

**Figure 19.** Five-fold grouped cross-validation of DAHF-Net on the development pool (folds stratified by dataset × class and grouped by duplicate cluster). (a) Distribution of held-out metrics across folds. (b) ROC curve of each held-out fold (AUC in parentheses).

*File: Fig19_cross_validation.png / Fig19_cross_validation.pdf*

