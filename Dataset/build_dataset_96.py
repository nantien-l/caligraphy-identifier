"""Assemble the final 96x96 calligrapher training set.

Pulls images from the preprocessed_96 sources, keeps only authors listed in
calligraphers.txt, resizes to 96x96, and writes a flat images/ folder plus a
labels.csv manifest (label kept OUT of the filename).

Usage:
    python Dataset/build_dataset_96.py a   # process Dataset/Caligraphy_preprocessed_96_a_no_special
    python Dataset/build_dataset_96.py b   # process Dataset/Caligraphy_preprocessed_96_b_full
"""
import sys
import csv
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

import pandas as pd
from PIL import Image
from tqdm import tqdm

from data_config import (
    final_dataset_paths,
    load_calligraphers,
    preprocessed_source_dir,
)


IMG_SIZE = 96


def resize_one(args):
    src_path, dst_path = args
    try:
        with Image.open(src_path) as im:
            im = im.convert("L").resize((IMG_SIZE, IMG_SIZE), Image.LANCZOS)
            im.save(dst_path)
        return True
    except Exception as e:
        print(f"  ! failed {src_path}: {e}")
        return False


def main(key):
    src_root = preprocessed_source_dir(key, Path(__file__))
    out_dir, labels_csv, img_dir = final_dataset_paths(Path(__file__))
    authors = load_calligraphers(Path(__file__))
    df = pd.read_csv(src_root / "metadata.csv")
    df = df[df["author"].isin(authors)].copy()

    img_dir.mkdir(parents=True, exist_ok=True)

    # Sequential filenames unique across the whole dataset: offset past rows
    # already contributed by the *other* source(s).
    offset = 0
    if labels_csv.exists():
        prev = pd.read_csv(labels_csv)
        offset = int((prev["source"] != key).sum())

    rows, tasks = [], []
    idx = offset
    for _, r in df.iterrows():
        src_path = Path(r["processed_path"])
        if not src_path.exists():
            continue
        fname = f"{idx:08d}.png"
        idx += 1
        tasks.append((src_path, img_dir / fname))
        rows.append({
            "filename": fname,
            "author": r["author"],
            "style": r["style_label"],
            "char": r["query_char"],
            "source": key,
        })

    print(f"[{key}] resizing {len(tasks):,} images -> {img_dir}")
    ok = 0
    with ThreadPoolExecutor(max_workers=8) as ex:
        for res in tqdm(ex.map(resize_one, tasks), total=len(tasks)):
            ok += res
    rows = [row for row, (_, dst) in zip(rows, tasks) if dst.exists()]
    print(f"[{key}] saved {ok:,} images")

    # append/refresh labels.csv (drop any prior rows from this source first)
    existing = []
    if labels_csv.exists():
        prev = pd.read_csv(labels_csv)
        existing = prev[prev["source"] != key].to_dict("records")
    all_rows = existing + rows
    with open(labels_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["filename", "author", "style", "char", "source"])
        w.writeheader()
        w.writerows(all_rows)
    print(f"[{key}] labels.csv now has {len(all_rows):,} rows, {len(set(x['author'] for x in all_rows))} authors")
    print(f"[{key}] output dataset: {out_dir}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "a")
