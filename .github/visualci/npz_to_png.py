"""Turn every graphical test's frame data (.npz) into a PNG for VisualCI.

A last-frame test becomes one image; an animation test becomes a sheet of its
frames, four to a row, in order.
"""
from pathlib import Path

import numpy as np
from PIL import Image

src = Path("tests/test_graphical_units/control_data")
out = Path("visualci-out")
count = 0
for path in sorted(src.rglob("*.npz")):
    frames = np.load(path)["frame_data"]
    if frames.ndim == 3:
        frames = frames[None]
    n, h, w = frames.shape[:3]
    cols = min(n, 4)
    rows = (n + cols - 1) // cols
    sheet = Image.new("RGBA", (cols * w, rows * h), (255, 255, 255, 255))
    for i, frame in enumerate(frames):
        sheet.paste(Image.fromarray(np.ascontiguousarray(frame.astype(np.uint8))).convert("RGBA"), ((i % cols) * w, (i // cols) * h))
    target = out / path.relative_to(src).with_suffix(".png")
    target.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(target)
    count += 1
print(f"wrote {count} images")
