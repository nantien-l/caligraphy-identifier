# Dataset

This folder contains dataset assembly files.

- `calligraphers.txt`: the 61 calligraphers kept for final training.
- `data_config.py`: shared path and loading helpers used by dataset scripts and training notebooks.
- `build_dataset_96.py`: reads cleaned 96x96 datasets and writes the final 96x96 training dataset.
- `另一組的架構.md`: notes from the Shufazidian scraping/data collection workflow.

Place cleaned intermediate folders here:

```text
Dataset/
├── Caligraphy_preprocessed_96_a_no_special/
│   └── metadata.csv
└── Caligraphy_preprocessed_96_b_full/
    └── metadata.csv
```

Build the final dataset from the repo root:

```bash
python Dataset/build_dataset_96.py a
python Dataset/build_dataset_96.py b
```
