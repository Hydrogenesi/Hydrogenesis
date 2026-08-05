from QPE_Core.engine import run_engine_core
from QPE_Renderer.invariants_visualizer import visualize_invariants


def simulate_qpe(iterations=10):
    print(f"🚀 QPE Simulation Loop — {iterations} iterations")

    sigma, phi, omega = 0.5, 0.5, 0.5

    for i in range(1, iterations + 1):
        print(f"\nIteration {i}:")
        atom = run_engine_core()
        _ = atom

        sigma *= 0.99
        phi *= 1.01
        omega *= 0.98

        visualize_invariants(sigma, phi, omega)


if __name__ == "__main__":
    simulate_qpe()
