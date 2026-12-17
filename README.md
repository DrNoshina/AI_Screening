# Privacy-Oriented Federated Edge–Fog Screening for Autism from Facial Images

Code, data splits and results for the manuscript submitted to *Sensors* (sensors-4725979).

## Repository structure

```
notebooks/     DAHF_Net_full_pipeline.ipynb      complete pipeline: data cleaning, training, federated learning, edge–fog, XAI, revision experiments
               Manuscript_tables_and_tests.ipynb builds every manuscript table, statistical test and figure from the saved outputs (no training)
data_splits/   hashes, duplicate groups, removed images, splits and partitions (CSV)
results/       all result tables (Excel) and the summary of the revision
               mirror_fix/      corrected masking and attribution results (no retraining)
               mirror_retrain/  models retrained without the mirrored pixels (seeds 42 and 1)
scripts/       shortcut check and masking figure, computed from the saved predictions
figures/       manuscript and revision figures (PDF) with captions
requirements.txt, environment.json, LICENSE
```

## Data splits

- `data_splits/clean_cross_domain_partitions.csv`: partitions of the clean cross-domain protocol
- `data_splits/clean_protocol_label_filter_removed_Kaggle_only.csv`: images removed by the source-only label filter
- `data_splits/clean_protocol_label_filter_removed_YTUIA_only.csv`: images removed by the source-only label filter
- `data_splits/duplicate_groups.csv`: duplicate groups used for grouped splitting
- `data_splits/duplicate_pairs_phash.csv`: near-duplicate pairs (pHash Hamming distance ≤ 5)
- `data_splits/image_manifest_sha256_phash.csv`: every image with its SHA-256 hash and 64-bit perceptual hash (pHash)
- `data_splits/removed_duplicates_of_test_images.csv`: development images removed because they are near copies of test images
- `data_splits/removed_label_noise_105.csv`: development images removed by the out-of-fold label filter
- `data_splits/revision_partitions_L0_L3_per_image.csv`: partitions L0–L3 of the leakage study
- `data_splits/splits_P4_and_cv_folds.csv`: train/validation roles, test sets T1/T2 and the 5-fold assignment

## Correction of the background masking results

Alignment fills the area outside a photograph by reflecting the image at its border, so the aligned images contain mirrored pixels. The first version of the masking test did not separate these pixels from the real background. The corrected results are in `results/mirror_fix/` and `results/mirror_retrain/`, and they are the values reported in the manuscript. The following older results are kept for transparency only and are superseded: sheets `A4_masking`, `A4_masking_tests`, `B7_A4b`, `R7_background_share` and `R7_masking_plus` of `revision_all_tables.xlsx`; sheets `S5_A4_masking_tests`, `S5_A4_masking_metrics_ci` and `S5_B7_face_only_tests` of `Manuscript_Tables_T4_run.xlsx`; and the matching lines of `REVISION_SUMMARY.md`.

## Datasets

The images are not redistributed. Download the two public datasets (the Kaggle autistic children facial image dataset and the YTUIA autism facial image dataset) and check them against `data_splits/image_manifest_sha256_phash.csv` (SHA-256) so that the same images, splits and removals are used.

## How to run

1. Open `notebooks/DAHF_Net_full_pipeline.ipynb` in Google Colab (GPU runtime).
2. Set the two dataset paths and `PROJECT_ROOT` in the CONFIG cell, then choose *Run all*. Every training run is resumable.
3. Open `notebooks/Manuscript_tables_and_tests.ipynb` (CPU runtime is enough) to rebuild all tables, tests and figures from the saved outputs.

## Environment

PyTorch 2.14.1+cu130, timm 1.0.32, ONNX Runtime 1.32.0, Python 3.13.18. Full list in `requirements.txt`.

## Licence

Code: MIT licence (see `LICENSE`). The images remain under the licences of their original datasets.