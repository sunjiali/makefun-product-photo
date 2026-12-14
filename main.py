"""The product photo prompt formula, template plus one filled example."""

import os
from pathlib import Path

ENTRY = (
    "Formula: 'Studio photo of [product + material + color] on [surface], "
    "[background], [lighting: softbox left, fill right], [angle], "
    "[lens], [style], sharp label, true color, gentle shadow, no props, "
    "no text, no hands.' Example: 'Studio photo of a matte sage ceramic "
    "mug on pale oak, warm white backdrop, softbox left with weak fill, "
    "45-degree three-quarter view, 85mm, minimal Scandinavian e-commerce, "
    "sharp glaze, true sage color, soft shadow, no props, no text, no hands.'"
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
