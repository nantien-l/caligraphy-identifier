# Dataset For Training

This folder is the output location for the final model-ready dataset.

After running `Dataset/build_dataset_96.py`, the expected local structure is:

```text
dataset_for_training/
└── Caligraphy_dataset_96/
    ├── images/
    │   ├── 00000000.png
    │   ├── 00000001.png
    │   └── ...
    └── labels.csv
```

The generated dataset is intentionally ignored by git because it can be large.

Path resolution is centralized in `Dataset/data_config.py`. You can override the final dataset path with `CALLIGRAPHY_FINAL_DATASET` if needed.
