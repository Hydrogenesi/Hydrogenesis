#!/usr/bin/env python3
"""Generate Phoenix Codex plate markdown files."""

from pathlib import Path

PLATES = {
    0: "Origin Set: Pre-Nucleus Field",
    1: "First Contraction: Proto-Nucleus",
    2: "Tri-Toroidal Seed Geometry",
    3: "Field Curvature Initialization",
    4: "Resonance Loop Formation",
    5: "Stable Nucleus Lock",
    71: "Master Plate: Full Cosmogenic Stack",
}


def render_plate(n: int) -> str:
    title = PLATES.get(n, f"Plate {n}: Unspecified")
    return (
        f"# Plate {n}

"
        f"**Title:** {title}

"
        "---

"
        "(Insert geometry, invariants, and operators here.)
"
    )


def generate_all(output_dir: str = "Phoenix_Codex/plates") -> None:
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    for number in PLATES:
        path = output_path / f"Plate_{number}.md"
        path.write_text(render_plate(number), encoding="utf-8")


if __name__ == "__main__":
    generate_all()
