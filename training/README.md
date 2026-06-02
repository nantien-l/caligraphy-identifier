# Training

This folder contains model training notebooks and training notes.

- `classifier_resnet50.ipynb`: main calligrapher classifier, wired through `Dataset/data_config.py` to `dataset_for_training/Caligraphy_dataset_96`.
- `classifier_vit.ipynb`: ViT comparison model, wired to the same final dataset.
- `classifier_swin.ipynb`: Swin comparison model, wired to the same final dataset.
- `訓練說明.md`: dataset format and training guide.
- `requirements.txt`: Python dependencies.

Install dependencies from the repo root:

```bash
pip install -r training/requirements.txt
```
