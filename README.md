# Cell Nuclei Segmentation: Cellpose vs. StarDist

## Overview

This project studies **cell nucleus instance segmentation** in microscopy images using two pretrained deep-learning models: **Cellpose** and **StarDist**.

The experiments use the **BBBC038** dataset. The main objective is to run both models on the same held-out test images, evaluate their predictions with consistent metrics, and compare their performance quantitatively and qualitatively.

The project currently focuses on **pretrained-model inference and evaluation**. It does not train or fine-tune either model.

## Project objectives

- Explore and validate the BBBC038 images and instance masks.
- Create one reproducible train/validation/test split and reuse it across experiments.
- Run pretrained Cellpose and StarDist models on the same test samples.
- Evaluate segmentation at both the pixel level and the individual-instance level.
- Compare metric distributions and inspect examples where the models behave differently.
- Examine challenging cases such as touching nuclei, dense clusters, irregular shapes, missed nuclei, and false detections.

## Dataset

This project uses **BBBC038**, a microscopy image dataset for nuclei segmentation.

The dataset is expected to be organized as follows:

```text
data/
└── bbbc038/
    ├── images/
    ├── instance_masks/
    └── dataset_split.csv
```

- `images/`: microscopy images.
- `instance_masks/`: ground-truth instance-label masks. Background pixels are labelled `0`; each nucleus has its own positive integer label.
- `dataset_split.csv`: sample IDs and their assigned split.

The notebooks were developed with **670 images and 670 corresponding masks**. The split used in the experiments is 70% training, 15% validation, and 15% testing, created with `random_state=42`. This gives 469 training, 100 validation, and 101 test samples. The notebooks load the existing CSV rather than generating a new split, so both models use the same test IDs.

> **Dataset availability:** The dataset itself is not included in this repository. Obtain BBBC038 from its official source and place the image and mask files in the directories above. Preserve the sample IDs and filename correspondence expected by the notebooks.

## Repository structure

```text
project/
├── README.md
├── requirements.txt
│
├── data/
│   └── bbbc038/
│       ├── images/
│       ├── instance_masks/
│       └── dataset_split.csv
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_cellpose_pretrained_updated.ipynb
│   ├── 03_stardist_pretrained.ipynb
│   └── 04_compare_cellpose_stardist.ipynb
│
└── results/
    ├── cellpose/
    ├── stardist/
    └── comparison/
```

Generated prediction masks and evaluation files are stored under `results/`. These files are created when the corresponding notebooks are executed; they do not need to be present before starting the experiments.

## Experimental workflow

Run the notebooks in the following order.

### 1. Data exploration — `01_data_exploration.ipynb`

Inspect the BBBC038 images and masks, check file correspondence and data integrity, and create `dataset_split.csv`.

The split should be created once and then reused by all subsequent notebooks. Do not independently split the dataset again for either model.

### 2. Cellpose inference — `02_cellpose_pretrained_updated.ipynb`

Run the pretrained **`cpsam_v2`** Cellpose model on the test split.

Important details:

- The notebook uses the RGB image data and removes the constant alpha channel when an image is RGBA.
- All three RGB channels are preserved; the image is not reduced to a single channel for Cellpose.
- A single-image prediction is inspected before full test-set inference.
- Predicted instance masks and pixel-level and instance-level metrics are saved under `results/cellpose/`.

Expected outputs include:

```text
results/cellpose/
├── predictions/
├── prediction_summary.csv
├── pixel_metrics.csv
└── instance_metrics_iou50.csv
```

### 3. StarDist inference — `03_stardist_pretrained.ipynb`

Run the pretrained **`2D_versatile_fluo`** StarDist model on the same test split.

Important details:

- `2D_versatile_fluo` expects a single-channel input.
- The default preprocessing converts RGB to grayscale, then applies percentile normalization (1st to 99.8th percentile).
- The notebook also allows an individual RGB channel to be selected as an alternative input mode. If changed, record the selected mode when interpreting the results.
- A single-image prediction is inspected before full test-set inference.
- Predicted instance masks and evaluation metrics are saved under `results/stardist/`.

Expected outputs include:

```text
results/stardist/
├── predictions/
├── prediction_summary.csv
├── pixel_metrics.csv
└── instance_metrics_iou50.csv
```

### 4. Model comparison — `04_compare_cellpose_stardist.ipynb`

Load the saved Cellpose and StarDist predictions and compare them on the same test IDs. This notebook does not run inference or train models.

The comparison uses:

- The same ground-truth instance masks.
- The same test sample IDs.
- The same metric implementation for both methods.
- Instance matching based on IoU with a threshold of **0.5**.

Expected outputs:

```text
results/comparison/
├── per_image_comparison.csv
├── metric_summary.csv
├── dataset_level_instance_metrics.csv
└── paired_metric_differences.csv
```

The notebook also produces plots for metric distributions, paired per-image differences, and qualitative examples where the instance-level F1 scores differ most.

## Evaluation metrics

The project evaluates segmentation at two complementary levels.

### Pixel-level metrics

All positive instance labels are combined into one foreground class.

- **Dice coefficient**: measures overlap between predicted and ground-truth foreground pixels.
- **Intersection over Union (IoU)**: measures the intersection divided by the union of the foreground regions.

These metrics assess foreground segmentation quality, but do not by themselves measure whether individual nuclei have been separated correctly.

### Instance-level metrics

Individual predicted nuclei are matched to ground-truth nuclei using an IoU criterion and a threshold of 0.5.

- **TP (true positives)**: matched predicted instances.
- **FP (false positives)**: unmatched predicted instances.
- **FN (false negatives)**: unmatched ground-truth instances.
- **Precision**: proportion of predicted instances that are matched.
- **Recall**: proportion of ground-truth instances that are detected.
- **F1-score**: harmonic mean of precision and recall.
- **Panoptic Quality (PQ)**: combines recognition quality and segmentation quality for matched instances.
- **Mean true score / mean matched score**: additional matching-quality measures reported by the StarDist matching utility.

The comparison notebook reports both per-image macro summaries (mean, standard deviation, and median) and dataset-level instance matching. These are different aggregation views and should not be treated as interchangeable.

## Important interpretation notes

1. **The comparison is between complete pretrained pipelines, not architectures in isolation.** Cellpose receives RGB input, while the selected StarDist model receives a single-channel image after preprocessing. Performance differences can therefore reflect both the model and its input pipeline.
2. **Use the same test split for both models.** Do not regenerate `dataset_split.csv` between experiments.
3. **Do not rely on one metric alone.** Dice/IoU and instance-level F1/PQ measure different aspects of segmentation.
4. **Inspect qualitative errors.** In particular, review missed nuclei, false detections, merged touching nuclei, over-segmented nuclei, irregular shapes, and dense clusters.
5. **Record the software and hardware environment.** Cellpose uses PyTorch; StarDist uses TensorFlow. GPU availability for one framework does not guarantee GPU availability for the other.
6. **Pretrained-model domain matters.** Interpret the results in light of each model's training data and intended image domain. The StarDist `2D_versatile_fluo` model is used as the selected fluorescent-nuclei baseline in this project.

## Installation

Use a Python environment compatible with the packages listed in `requirements.txt`.

```bash
python -m venv .venv
```

Activate it:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**
```bash
source .venv/bin/activate
```

Install the project dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Register the environment as a Jupyter kernel if needed:

```bash
python -m ipykernel install --user --name nuclei-segmentation --display-name "Python (Nuclei Segmentation)"
```

Then open Jupyter:

```bash
jupyter lab
```

### GPU notes

- **Cellpose / PyTorch:** install a PyTorch build compatible with your NVIDIA driver and CUDA setup. The PyTorch installation command can differ by operating system and CUDA version; consult the official PyTorch installation selector if GPU acceleration is required. CPU inference is also possible, although it may be slower.
- **StarDist / TensorFlow:** TensorFlow GPU support depends on the TensorFlow version, operating system, and CUDA/cuDNN environment. Check `tf.config.list_physical_devices("GPU")` in the StarDist notebook. StarDist can run on CPU if a compatible GPU setup is unavailable.
- The `requirements.txt` file lists Python packages; it does not install NVIDIA drivers or CUDA/cuDNN system components.

## Reproducibility checklist

Before interpreting the comparison, verify that:

- [ ] The same `dataset_split.csv` is used in all notebooks.
- [ ] Both prediction folders contain predictions for every test sample.
- [ ] The prediction masks have the same spatial dimensions as their ground-truth masks.
- [ ] Cellpose model identifier and package version are recorded.
- [ ] StarDist model identifier, package version, and input preprocessing mode are recorded.
- [ ] The instance-matching criterion is IoU and the threshold is 0.5.
- [ ] Any CPU/GPU differences are documented.

## Acknowledgements

This project uses the BBBC038 dataset and pretrained models provided by the Cellpose and StarDist projects. Please consult their official documentation and the dataset's terms of use when using or redistributing the data and model outputs.

- [BBBC — Broad Bioimage Benchmark Collection](https://bbbc.broadinstitute.org/)
- [Cellpose documentation](https://cellpose.readthedocs.io/)
- [StarDist documentation](https://stardist.net/)
