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

## Preprocessing

The preprocessing notebook outputs fixed-size `96 x 96` grayscale images. The preprocessing is designed to preserve calligraphy stroke details, including brush texture, dry-brush effects, and stroke endings, instead of converting the result to a binary image.

Main notebook:

- `preprocess_calligraphy_96.ipynb`

By default, the notebook uses `RUN_FULL = False` and only processes a small sample for validation. Set `RUN_FULL = True` inside the notebook to process the full local dataset.

## Repository Contents

This repository should contain source code, notebooks, small configuration files, scripts, and environment files only. It should not contain datasets, generated images, model checkpoints, API keys, or local cache files.

## Quick Start

1. Create and activate a Python environment.
2. Install dependencies:
   - `pip install -r requirements.txt`
3. Place your data bundles under the same root directory used by the notebooks (default: current working directory).
4. Launch Jupyter:
   - `jupyter notebook`
5. Open and run:
   - `preprocess_calligraphy_96.ipynb` (preprocessing)
   - `image_type_profiling.ipynb` (image type profiling)

## Path Configuration

The notebooks now use this rule for dataset root:

- Default: current working directory (`Path.cwd()`)
- Optional override: environment variable `CALLIGRAPHY_ROOT`

Examples:

- Use current folder as root:
  - `cd /path/to/caligraphy-identifier && jupyter notebook`
- Use another root folder:
  - `export CALLIGRAPHY_ROOT="/Users/iiris/Downloads/common_a_bundle"`
  - `jupyter notebook`

For the current notebook logic, the root directory should contain bundle folders such as `common_c_bundle`, `common_g_bundle 2`, `common_h_bundle`, `common_i_bundle`, `common_j_bundle`, and `less_common_b_bundle`.
