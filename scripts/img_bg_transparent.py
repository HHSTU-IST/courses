from os import path
from typing import Optional

import cv2
import numpy as np


def bg_to_transparent(
    src: str, dst: Optional[str] = None, threshold: int = 0
) -> str:
    """Turn the dark (black) background of an image into transparency.

    Every pixel whose BGR sum is not greater than ``threshold`` is treated as
    background and gets a zero alpha value.

    Args:
        src: Path to the source image, read as BGR (3 channels).
        dst: Path to save the result. Defaults to ``src`` with an
            ``-alpha`` suffix.
        threshold: Lower bound of the BGR sum for a pixel to stay opaque.

    Returns:
        The path of the saved image.

    Raises:
        FileNotFoundError: If ``src`` cannot be read as an image.
        ValueError: If the image is not a 3-channel BGR image.
    """
    # Read the image
    image = cv2.imread(src)
    if image is None:
        raise FileNotFoundError(f"cannot read image: {src}")
    if image.ndim != 3 or image.shape[2] != 3:
        raise ValueError(f"image is not a 3-channel BGR image: {src}")

    # Make a True/False mask of pixels whose BGR values sum to more than zero
    alpha = np.sum(image, axis=-1, dtype=np.int32) > threshold

    # Convert True/False to 0/255 and change type to "uint8" to match "na"
    alpha = np.uint8(alpha * 255)

    # Stack new alpha layer with existing image to go from BGR to BGRA, i.e. 3 channels to 4 channels
    result = np.dstack((image, alpha))

    if dst is None:
        root, ext = path.splitext(src)
        dst = f"{root}-alpha{ext or '.png'}"

    # save
    cv2.imwrite(dst, result)
    return dst


if __name__ == "__main__":
    fname = "big-collection"
    fpath = path.join(path.dirname(__file__), fname + ".png")
    print(bg_to_transparent(fpath))
