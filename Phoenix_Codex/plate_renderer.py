def render_plate_ascii(n, title):
    print(f"📜 Phoenix Codex — Plate {n}")
    print(f"Title: {title}")
    print("-" * 40)
    print("ASCII Layout:")
    print(f"[ Plate {n} ] :: {title}")
    print(" ┌───────────────────────────────┐")
    print(" │  Geometry   |  Invariants     │")
    print(" │  Operators  |  Resonance      │")
    print(" └───────────────────────────────┘")


def render_plate_svg(n, title, output_path):
    svg = f"""<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"400\" height=\"160\" viewBox=\"0 0 400 160\">\n  <rect width=\"400\" height=\"160\" fill=\"white\" stroke=\"black\" />\n  <text x=\"20\" y=\"40\" font-size=\"24\">Phoenix Codex — Plate {n}</text>\n  <text x=\"20\" y=\"80\" font-size=\"18\">Title: {title}</text>\n  <rect x=\"20\" y=\"100\" width=\"360\" height=\"40\" fill=\"none\" stroke=\"black\" />\n</svg>\n"""
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"🖼 SVG plate written to {output_path}")
