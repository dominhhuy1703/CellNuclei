from pathlib import Path
import tifffile

from convert_masks import build_instance_label


ROOT = Path(
    "data/bbbc038/"
)

OUT = Path(
    "data/bbbc038/instance_masks"
)

OUT.mkdir(
    parents=True,
    exist_ok=True
)


from pathlib import Path
import tifffile

from convert_masks import build_instance_label


ROOT = Path("data/bbbc038")

OUT = Path("data/bbbc038/instance_masks")

OUT.mkdir(
    parents=True,
    exist_ok=True
)


for sample_dir in ROOT.iterdir():

    # Bỏ qua file
    if not sample_dir.is_dir():
        continue

    # Bỏ qua thư mục output
    if sample_dir.name == "instance_masks":
        continue

    # Chỉ xử lý các sample hợp lệ
    if not (sample_dir / "masks").exists():
        continue

    sample_id = sample_dir.name

    print(f"Processing: {sample_id}")

    label_img = build_instance_label(
        sample_dir / "masks"
    )

    # Kiểm tra lỗi
    if label_img is None:
        print(
            f"Skipping {sample_id}: no masks found"
        )
        continue

    print(
        f"Shape: {label_img.shape}, "
        f"Instances: {label_img.max()}"
    )

    tifffile.imwrite(
        OUT / f"{sample_id}.tif",
        label_img.astype("uint16")
    )

    print(
        f"Saved: {sample_id}.tif"
    )
