from collections.abc import Sequence
from os import path

import cv2


def bg_transparent_to_white(
    src: str,
    dst: str | None = None,
    color: Sequence[int] = (255, 255, 255),
    drop_alpha: bool = False,
) -> str:
    """Replace the transparent pixels of an image with an opaque background.

    Args:
        src: Path to the source image, which must have an alpha channel.
        dst: Path to save the result. Defaults to ``src`` with an
            ``-opaque`` suffix.
        color: Background color in BGR order. Defaults to white.
        drop_alpha: Whether to drop the alpha channel (BGRA to BGR).

    Returns:
        The path of the saved image.

    Raises:
        FileNotFoundError: If ``src`` cannot be read as an image.
        ValueError: If the image has no alpha channel.
    """
    # use IMREAD_UNCHANGED to ensure loading of alpha channel
    image = cv2.imread(src, cv2.IMREAD_UNCHANGED)
    if image is None:
        raise FileNotFoundError(f"cannot read image: {src}")
    if image.ndim != 3 or image.shape[2] != 4:
        raise ValueError(f"image has no alpha channel: {src}")

    # make mask of where the transparent bits are
    trans_mask = image[:, :, 3] == 0

    # replace areas of transparency with the given color and not transparent
    image[trans_mask] = [*color, 255]

    if drop_alpha:
        image = cv2.cvtColor(image, cv2.COLOR_BGRA2BGR)

    if dst is None:
        root, ext = path.splitext(src)
        dst = f"{root}-opaque{ext or '.png'}"

    # save
    cv2.imwrite(dst, image)
    return dst


if __name__ == "__main__":
    fname = "big-collection"
    fpath = path.join(path.dirname(__file__), fname + ".png")
    print(bg_transparent_to_white(fpath))
