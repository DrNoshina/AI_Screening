**RevFig_A2_cpu_latency_threads.** CPU latency of the edge student (ONNX Runtime, batch 1) on Intel(R) Xeon(R) CPU @ 2.00GHz: median of 100 runs after 10 warm-up runs; the bar reaches the 95th percentile. AVX-512 VNNI available: False.

**RevFig_A4_background_masking_corrected.** Background masking test on the pooled test set. Each model of seed 42 is applied without retraining to the original images and to four masked versions (mirrored pixels removed, face only, background only, mirrored pixels only), at its own validation threshold. Bars: 95% bootstrap CI; dashed line: chance.

**RevFig_A4_masking_examples_corrected.** Examples of the masked test images, from top to bottom: original aligned image, mirrored pixels removed, face only, background only, mirrored pixels only. Removed pixels are mean grey; faces blurred for privacy.

**RevFig_A5_removed_images.** Characteristics of the 105 development images removed by the out-of-fold label filter compared with the retained development images, per collection: brightness, contrast, MTCNN face-detection probability and the out-of-fold probability of the recorded label.

**RevFig_A6_branch_domain_probe.** Domain probe per branch: accuracy of a linear classifier (5-fold grouped CV) that predicts the collection (Kaggle vs YTUIA) from each branch embedding z1–z4 and from the fused embedding f. Dashed line: chance; dotted line: ImageNet ConvNeXt features before training.

**RevFig_A7_threshold_recalibration.** Threshold re-chosen on k class-balanced labelled YTUIA validation images (mean ± SD over repeats) for the Kaggle-trained DAHF-Net and the ERM baseline, evaluated on T2. Dotted line: source threshold used in the paper; star: threshold chosen on all labelled YTUIA validation images.

**RevFig_A7_threshold_recalibration_clean.** Threshold re-chosen on k labelled YTUIA validation images for the clean-protocol Kaggle-trained models (mean ± SD over seeds and repeats), on T2.

**RevFig01_learning_curves.** Training dynamics over training seeds (mean ± SD band): training and validation loss, accuracy and validation AUC of the EMA model per epoch. Dotted lines: selected (early-stopping) epoch of each seed. The training loss includes Mixup/CutMix and the auxiliary/domain terms.

**RevFig02_generalisation_gap.** Over-fitting check across training seeds: difference between training and validation accuracy at the selected checkpoint (left) and the selected epoch (right); dots are seeds, bars mean ± SD.

**RevFig03_indomain_seeds.** In-domain results on the pooled test set for every training seed (dots) with mean ± SD (diamond), protocol P4. Matched = baseline fine-tuned with the same trainable stages as DAHF-Net (B1).

**RevFig04_crossdomain_seeds.** Cross-collection generalisation with the clean protocol (labels of the source collection only; the target collection unlabelled and never used for filtering, splitting, early stopping or the threshold). Dots: seeds; bars: mean ± SD. Stars: paired t-test over seeds against DAHF-Net, Holm-corrected (n.s. = not significant).

**RevFig05_leakage_conditions.** Effect of leakage control on the unchanged test sets (mean ± SD over seeds). L0: distributed folders (copies of test images in training and validation, no label filter); L1: copies in training only, clean validation; L2: duplicates removed, no label filter; L3: duplicates removed and label filter (paper). Right: accuracy on test images that have a near copy in the development data versus the remaining test images.

**RevFig06_loss_weights.** Sensitivity to the loss weights (mean ± SD over seeds): weight of the auxiliary branch losses λ_aux (in-domain) and maximum gradient-reversal strength λ_max (Kaggle → YTUIA, clean protocol).

**RevFig07_dahf_net_plus.** DAHF-Net+: validation AUC of each added component (left; the adoption decision uses validation only) and cross-collection accuracy on YTUIA (right; clean protocol, mean ± SD over seeds).

**RevFig08_deployment.** Edge deployment. Left: validation AUC versus size of the INT8 candidates (B6). Right: pooled test accuracy versus the share of cases offloaded to the fog model, for the paper set-up, the federated teacher/fog model (B5) and the improved INT8 edge model (B6).

**RevFig09_few_shot.** Few labelled target images (B8): Kaggle-trained models (clean protocol) fine-tuned on k labelled YTUIA images plus k Kaggle images, T2 performance (mean ± SD over repeats); dotted: only the threshold is re-chosen on the same k images (A7). k = 0: no target label.

**RevFig11_roc_seed_ensembles.** ROC curves of the seed ensembles (probabilities averaged over the training seeds) on T1, T2 and the pooled test set; AUC in parentheses.

**RevFig12_gradcam_dahf_vs_plus.** Fusion-weighted Grad-CAM of DAHF-Net and DAHF-Net+ on the same test images (faces blurred for privacy).