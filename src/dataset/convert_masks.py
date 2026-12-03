
from pathlib import Path

import imageio.v3 as iio
import numpy as np


def build_instance_label(mask_dir):
    """
    Combine individual binary masks into one
    instance label image.

    Background = 0
    Nucleus 1 = 1
    Nucleus 2 = 2
    ...
    """

    mask_files = sorted(
        Path(mask_dir).glob("*.png")
    )

    if not mask_files:
        raise ValueError(
            f"No PNG masks found in {mask_dir}"
        )

    if len(mask_files) > np.iinfo(np.uint16).max:
        raise ValueError("Too many instances for uint16")

    label_image = None

    for idx, mask_file in enumerate(
        mask_files, start=1
    ):

        mask = iio.imread(mask_file)

        # Convert RGB/RGBA to a 2D binary mask
        if mask.ndim == 3:
            mask = np.any(mask > 0, axis=-1)
        else:
            mask = mask > 0

        if label_image is None:

            label_image = np.zeros(
                mask.shape,
                dtype=np.uint16
            )

        elif mask.shape != label_image.shape:

            raise ValueError(
                f"Shape mismatch: {mask_file.name}"
            )

        # Check overlapping masks
        overlap = np.logical_and(
            label_image > 0,
            mask
        )

        if np.any(overlap):

            raise ValueError(
                f"Overlapping masks: {mask_file.name}"
            )

        # Assign instance ID
        label_image[mask] = idx

    return label_image
