
from pathlib import Path
from PIL import Image
import numpy as np
import pandas as pd

# Project paths
ROOT = Path("data/bbbc038")

IMAGE_DIR = ROOT / "images"
MASK_DIR = ROOT / "instance_masks"
RAW_DIR = ROOT / "bbbc038"

def count_files(directory):
    if not directory.exists():
        return 0

    return sum(
        1 for p in directory.rglob("*")
        if p.is_file()
    )

print("========== DATASET OVERVIEW ==========")

for directory in [RAW_DIR, IMAGE_DIR, MASK_DIR]:
    print(f"\n{directory}")
    print("Exists:", directory.exists())
    print("Files:", count_files(directory))

# Inspect images
image_files = sorted(
    list(IMAGE_DIR.glob("*.png"))
    + list(IMAGE_DIR.glob("*.tif"))
    + list(IMAGE_DIR.glob("*.tiff"))
)

print("\n========== IMAGE INFORMATION ==========")
print("Total images:", len(image_files))

for path in image_files[:5]:

    img = np.array(Image.open(path))

    print("\nFile:", path.name)
    print("Shape:", img.shape)
    print("Dtype:", img.dtype)
    print("Min:", img.min())
    print("Max:", img.max())

# Inspect extracted masks
mask_files = sorted(
    list(MASK_DIR.glob("*.png"))
    + list(MASK_DIR.glob("*.tif"))
)

print("\n========== MASK INFORMATION ==========")
print("Total mask files:", len(mask_files))

for path in mask_files[:5]:

    mask = np.array(Image.open(path))

    print("\nFile:", path.name)
    print("Shape:", mask.shape)
    print("Dtype:", mask.dtype)
    print("Unique values:", np.unique(mask)[:10])
