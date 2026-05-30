"""Assemble the final 96x96 calligrapher training set.

Pulls images from the preprocessed_128 sources, keeps only authors listed in
calligraphers.txt, resizes to 96x96, and writes a flat images/ folder plus a
labels.csv manifest (label kept OUT of the filename).

Usage:
    python build_dataset_96.py a   # process Caligraphy_preprocessed_128_a_no_special
    python build_dataset_96.py b   # process Caligraphy_preprocessed_128_b_full
"""
import sys
import csv
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

import pandas as pd
from PIL import Image
from tqdm import tqdm

BASE = Path(__file__).resolve().parent
OUT_DIR = BASE / "Caligraphy_dataset_96"
IMG_DIR = OUT_DIR / "images"
LABELS_CSV = OUT_DIR / "labels.csv"
IMG_SIZE = 96

SOURCES = {
    "a": BASE / "Caligraphy_preprocessed_128_a_no_special",
    "b": BASE / "Caligraphy_preprocessed_128_b_full",
}


def load_authors():
    return set(l.strip() for l in (BASE / "calligraphers.txt").read_text().splitlines() if l.strip())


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
    src_root = SOURCES[key]
    authors = load_authors()
    df = pd.read_csv(src_root / "metadata.csv")
    df = df[df["author"].isin(authors)].copy()

    IMG_DIR.mkdir(parents=True, exist_ok=True)

    # Sequential filenames unique across the whole dataset: offset past rows
    # already contributed by the *other* source(s).
    offset = 0
    if LABELS_CSV.exists():
        prev = pd.read_csv(LABELS_CSV)
        offset = int((prev["source"] != key).sum())

    rows, tasks = [], []
    idx = offset
    for _, r in df.iterrows():
        src_path = Path(r["processed_path"])
        if not src_path.exists():
            continue
        fname = f"{idx:08d}.png"
        idx += 1
        tasks.append((src_path, IMG_DIR / fname))
        rows.append({
            "filename": fname,
            "author": r["author"],
            "style": r["style_label"],
            "char": r["query_char"],
            "source": key,
        })

    print(f"[{key}] resizing {len(tasks):,} images -> {IMG_DIR}")
    ok = 0
    with ThreadPoolExecutor(max_workers=8) as ex:
        for res in tqdm(ex.map(resize_one, tasks), total=len(tasks)):
            ok += res
    rows = [row for row, (_, dst) in zip(rows, tasks) if dst.exists()]
    print(f"[{key}] saved {ok:,} images")

    # append/refresh labels.csv (drop any prior rows from this source first)
    existing = []
    if LABELS_CSV.exists():
        prev = pd.read_csv(LABELS_CSV)
        existing = prev[prev["source"] != key].to_dict("records")
    all_rows = existing + rows
    with open(LABELS_CSV, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["filename", "author", "style", "char", "source"])
        w.writeheader()
        w.writerows(all_rows)
    print(f"[{key}] labels.csv now has {len(all_rows):,} rows, {len(set(x['author'] for x in all_rows))} authors")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "a")
