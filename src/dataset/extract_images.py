from pathlib import Path
import shutil

ROOT = Path("data/bbbc038")

OUT = Path("data/bbbc038/images")

OUT.mkdir(
    parents=True,
    exist_ok=True
)

for sample_dir in ROOT.iterdir():

    if not sample_dir.is_dir():
        continue

    if sample_dir.name in [
        "instance_masks",
        "images"
    ]:
        continue

    image_dir = sample_dir / "images"

    if not image_dir.exists():
        continue

    image_file = next(
        image_dir.glob("*")
    )

    sample_id = sample_dir.name

    shutil.copy(
        image_file,
        OUT / f"{sample_id}.png"
    )

    print(
        f"Copied: {sample_id}"
    )