# Calligraphy Identifier

Calligraphy Identifier is a research project for identifying Chinese calligraphy single-character images by script style and calligrapher.

## Task

The project focuses on classifying cropped Chinese calligraphy character images. The target tasks are:

- Script style classification, such as regular script, seal script, cursive script, running script, and clerical script.
- Calligrapher identification from single-character calligraphy images.

## Methods

The planned modeling approaches include:

- Direct calligrapher classification: train one model to predict the calligrapher directly from the preprocessed character image.
- Two-stage classification: first classify the script style, then use a style-aware classifier or per-style classifier to predict the calligrapher.

## Data

Current data sources are:

- Self-crawled Shufazidian dataset.
- MCCD dataset.

Datasets are not included in this repository due to size and copyright considerations. Raw images, processed images, downloaded datasets, model weights, checkpoints, and cache files should remain local and are ignored by git.

## Folder Layout

```
.
├── preprocess/             # clean raw bundles and profile image types
├── Dataset/                # dataset assembly scripts, author list, and local intermediate dataset inputs
├── dataset_for_training/   # final 96x96 training dataset output
└── training/               # model training notebooks and training notes
```

### What Goes Where

| Folder | Purpose | Main files |
|---|---|---|
| `preprocess/` | Turn messy local bundle data into cleaned 96x96 grayscale PNGs and `metadata.csv`. | `preprocess_calligraphy_96.ipynb`, `preprocess_calligraphy_96_blackbg.ipynb`, `image_type_profiling.ipynb` |
| `Dataset/` | Build the final training dataset from cleaned data. Put `Caligraphy_preprocessed_96_a_no_special/` and `Caligraphy_preprocessed_96_b_full/` here. | `build_dataset_96.py`, `calligraphers.txt`, `data_config.py` |
| `dataset_for_training/` | Output location for the final dataset used by training. | `Caligraphy_dataset_96/images/`, `Caligraphy_dataset_96/labels.csv` |
| `training/` | Train and evaluate classifiers. | `classifier_resnet50.ipynb`, `classifier_vit.ipynb`, `classifier_swin.ipynb`, `訓練說明.md`, `requirements.txt` |

## Preprocessing

The preprocessing notebook outputs fixed-size `96 x 96` grayscale images. `Dataset/build_dataset_96.py` then assembles the final training dataset by filtering calligraphers, assigning sequential filenames, and writing `labels.csv`. The preprocessing is designed to preserve calligraphy stroke details, including brush texture, dry-brush effects, and stroke endings, instead of converting the result to a binary image.

Main notebook:

- `preprocess/preprocess_calligraphy_96.ipynb`

By default, the notebook uses `RUN_FULL = False` and only processes a small sample for validation. Set `RUN_FULL = True` inside the notebook to process the full local dataset.

## Repository Contents

This repository should contain source code, notebooks, small configuration files, scripts, and environment files only. It should not contain datasets, generated images, model checkpoints, API keys, or local cache files.

## Quick Start

1. Create and activate a Python environment.
2. Install dependencies:
   - `pip install -r training/requirements.txt`
3. Place raw data bundles under the same root directory used by the preprocessing notebooks.
4. Launch Jupyter:
   - `jupyter notebook`
5. Open and run:
   - `preprocess/preprocess_calligraphy_96.ipynb` (preprocessing)
   - `preprocess/image_type_profiling.ipynb` (image type profiling)
6. Put the cleaned intermediate folders under `Dataset/`, then build the final 96x96 dataset:
   - `python Dataset/build_dataset_96.py a`
   - `python Dataset/build_dataset_96.py b`
7. Train from:
   - `training/classifier_resnet50.ipynb`

## Path Configuration

The notebooks now use this rule for dataset root:

- Default: current working directory (`Path.cwd()`)
- Optional override: environment variable `CALLIGRAPHY_ROOT`

Examples:

- Use current folder as root:
  - `cd /path/to/caligraphy-identifier && jupyter notebook`
- Use another root folder:
  - `export CALLIGRAPHY_ROOT="/path/to/your/calligraphy-data-root"`
  - `jupyter notebook`

For the current preprocessing notebook logic, the root directory should contain bundle folders such as `common_c_bundle`, `common_g_bundle 2`, `common_h_bundle`, `common_i_bundle`, `common_j_bundle`, and `less_common_b_bundle`.
