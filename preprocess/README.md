# Preprocess

This folder contains notebooks for turning messy local calligraphy bundles into cleaned 96x96 grayscale images.

- `image_type_profiling.ipynb`: inspect and categorize raw image types.
- `preprocess_calligraphy_96.ipynb`: main preprocessing notebook.
- `preprocess_calligraphy_96_blackbg.ipynb`: preprocessing variant with black-background fallback handling.

Expected output from preprocessing is a cleaned 96x96 dataset with `metadata.csv` and `preprocessing_failures.csv`. Put the cleaned folders under `Dataset/` before running `Dataset/build_dataset_96.py`.
