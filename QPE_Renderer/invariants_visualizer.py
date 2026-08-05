def visualize_invariants(sigma, phi, omega):
    print("🔍 Hydrogenesis Invariant Visualizer")
    print(f"Σ structural: {sigma:.4f}")
    print(f"Φ field:      {phi:.4f}")
    print(f"Ω angular:    {omega:.4f}")

    def bar(label, value):
        width = 20
        filled = int(max(0, min(1, abs(value))) * width)
        return f"{label} |" + "#" * filled + "-" * (width - filled) + "|"

    print(bar("Σ", sigma))
    print(bar("Φ", phi))
    print(bar("Ω", omega))
