import numpy as np


def apply_glitch_python(image_array, settings):
    """
    Apply glitch effects to an image array.

    Parameters:
        image_array: np.ndarray of shape [height, width, 4] (RGBA), dtype uint8
        settings: dict with keys:
            - rgbSplit: float (0-1)
            - displacement: float (0-1)
            - noise: float (0-1)
            - scanlines: float (0-1)
            - blockScale: float (unused currently, kept for API compatibility)
            - glitchSeed: float

    Returns:
        np.ndarray of shape [height, width, 4], dtype uint8
    """
    h, w = image_array.shape[:2]
    img = image_array.copy()

    rgb_split = settings.get("rgbSplit", 0)
    displacement = settings.get("displacement", 0)
    noise = settings.get("noise", 0)
    scanlines = settings.get("scanlines", 0)
    seed = int(settings.get("glitchSeed", 0) * 1000)

    np.random.seed(seed)

    # 1. Displacement Glitch (Matrix slicing)
    if displacement > 0:
        num_slices = int(10 + displacement * 30)
        for _ in range(num_slices):
            slice_y = np.random.randint(0, h)
            slice_h = np.random.randint(2, int(displacement * 50 + 5))
            shift_x = np.random.randint(int(-displacement * 50), int(displacement * 50 + 1))

            y_end = min(slice_y + slice_h, h)
            if y_end <= slice_y:
                continue

            # Use np.roll for efficient shifting
            img[slice_y:y_end, :, :] = np.roll(img[slice_y:y_end, :, :], shift_x, axis=1)

    # 2. RGB Split (Channel manipulation)
    if rgb_split > 0:
        offset = int(rgb_split * 20)
        if offset > 0:
            result = img.copy()
            # Red channel (Shift left)
            result[:, offset:, 0] = img[:, :-offset, 0]
            # Blue channel (Shift right)
            result[:, :-offset, 2] = img[:, offset:, 2]
            img = result

    # 3. Noise (Random matrix generation)
    if noise > 0:
        noise_mask = np.random.random((h, w)) < (noise * 0.1)
        noise_vals = np.random.randint(0, 256, (h, w), dtype=np.uint8)
        for i in range(3):
            img[noise_mask, i] = noise_vals[noise_mask]

    # 4. Scanlines
    if scanlines > 0:
        line_indices = np.arange(0, h, 2)
        mask_lines = np.random.random(len(line_indices)) < scanlines
        target_lines = line_indices[mask_lines]
        img[target_lines, :, :3] = (img[target_lines, :, :3] * 0.7).astype(np.uint8)

    return img

