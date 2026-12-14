# A reusable studio-photo prompt: first the blank template,
# then the same slots filled in for one imaginary mug.
# Parts live in a dict keyed by role, assembled in a fixed order.
import os
from pathlib import Path

PARTS = {
    "head": "Formula: 'Studio photo of ",
    "slots": "[product + material + color] on [surface], [background], ",
    "scene": "[lighting: softbox left, fill right], ",
    "camera": "[angle], [lens], [style], ",
    "rules": "sharp label, true color, gentle shadow, no props, ",
    "close_formula": "no text, no hands.' ",
    "example_open": "Example: 'Studio photo of a matte sage ceramic mug ",
    "example_scene": "on pale oak, warm white backdrop, softbox left ",
    "example_light": "with weak fill, 45-degree three-quarter view, ",
    "example_camera": "85mm, minimal Scandinavian e-commerce, ",
    "example_rules": "sharp glaze, true sage color, soft shadow, ",
    "example_close": "no props, no text, no hands.'",
}
ORDER = list(PARTS)  # dict insertion order doubles as reading order

def assemble(parts, order):
    # Refuse to emit anything with unbalanced template brackets.
    text = "".join(parts[key] for key in order)
    assert text.count("[") == text.count("]"), "bracket mismatch"
    assert text.count("'") == 4, "both quoted prompts must close"
    assert "  " not in text, "a part boundary introduced a double space"
    return text


def run():
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    body = assemble(PARTS, ORDER) + "\n"
    (folder / "entry.txt").write_text(body, encoding="utf-8")


if __name__ == "__main__":
    run()
