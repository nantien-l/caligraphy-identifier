"""Shared dataset path and loading helpers.

All scripts and notebooks should resolve data paths through this module so the
repo layout stays consistent when files move between folders.
"""
import os
from pathlib import Path

import pandas as pd


FINAL_DATASET_NAME = "Caligraphy_dataset_96"
PREPROCESSED_SOURCES = {
    "a": "Caligraphy_preprocessed_96_a_no_special",
    "b": "Caligraphy_preprocessed_96_b_full",
}


def find_repo_root(start=None) -> Path:
    """Find the project root from a notebook cwd, script path, or env override."""
    env_root = os.environ.get("CALLIGRAPHY_REPO_ROOT")
    if env_root:
        return Path(env_root).expanduser().resolve()

    current = Path(start or Path.cwd()).expanduser().resolve()
    if current.is_file():
        current = current.parent

    for path in [current, *current.parents]:
        if (path / "Dataset").exists() and (path / "training").exists():
            return path
    return current


def dataset_dir(repo_root=None) -> Path:
    return find_repo_root(repo_root) / "Dataset"


def final_dataset_dir(repo_root=None) -> Path:
    env_dir = os.environ.get("CALLIGRAPHY_FINAL_DATASET")
    if env_dir:
        return Path(env_dir).expanduser().resolve()
    return find_repo_root(repo_root) / "dataset_for_training" / FINAL_DATASET_NAME


def final_dataset_paths(repo_root=None):
    root = final_dataset_dir(repo_root)
    return root, root / "labels.csv", root / "images"


def preprocessed_source_dir(source_key: str, repo_root=None) -> Path:
    try:
        folder_name = PREPROCESSED_SOURCES[source_key]
    except KeyError as exc:
        valid = ", ".join(sorted(PREPROCESSED_SOURCES))
        raise ValueError(f"Unknown source key {source_key!r}; expected one of: {valid}") from exc
    return dataset_dir(repo_root) / folder_name


def calligraphers_path(repo_root=None) -> Path:
    return dataset_dir(repo_root) / "calligraphers.txt"


def load_calligraphers(repo_root=None) -> set[str]:
    path = calligraphers_path(repo_root)
    return {line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()}


def load_final_labels(repo_root=None, min_samples_per_class: int = 0, exclude_authors=None) -> pd.DataFrame:
    """Load final labels.csv and add an absolute processed_path column."""
    _, labels_csv, image_dir = final_dataset_paths(repo_root)
    exclude_authors = set(exclude_authors or [])

    df = pd.read_csv(labels_csv)
    df["processed_path"] = df["filename"].map(lambda filename: str(image_dir / filename))
    df = df[df["author"].notna() & ~df["author"].isin(exclude_authors)].copy()

    if min_samples_per_class > 0:
        counts = df["author"].value_counts()
        keep = counts[counts >= min_samples_per_class].index
        df = df[df["author"].isin(keep)].copy()

    return df.reset_index(drop=True)
