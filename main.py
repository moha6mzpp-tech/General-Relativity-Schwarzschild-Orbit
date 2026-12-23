"""Run the Schwarzschild geodesic numerical experiment."""

from pathlib import Path

import matplotlib.pyplot as plt

from src.geodesics import (
    circular_orbit_angular_momentum,
    integrate_newtonian_orbit,
    integrate_relativistic_orbit,
    specific_energy_at_turning_point,
)

# -------------------- Experiment parameters --------------------
CIRCULAR_RADIUS = 10.0
INITIAL_RADIUS = 10.5
PROPER_TIME_MAX = 1500.0
NUMBER_OF_SAMPLES = 12000

OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

# -------------------- Initial conditions --------------------
# Geometrized units: G = c = M = 1; horizon at r = 2.
L = circular_orbit_angular_momentum(CIRCULAR_RADIUS)
E = specific_energy_at_turning_point(INITIAL_RADIUS, L)

print("Schwarzschild geodesic simulation")
print("---------------------------------")
print("Units: G = c = M = 1")
print("Schwarzschild radius: r_s = 2")
print("ISCO radius:          r_ISCO = 6")
print(f"Reference circular radius: {CIRCULAR_RADIUS:.3f}")
print(f"Initial radius:            {INITIAL_RADIUS:.3f}")
print(f"Specific energy E:         {E:.8f}")
print(f"Specific angular momentum L: {L:.8f}")

# -------------------- Relativistic integration --------------------
orbit = integrate_relativistic_orbit(
    initial_radius=INITIAL_RADIUS,
    angular_momentum=L,
    energy=E,
    tau_max=PROPER_TIME_MAX,
    samples=NUMBER_OF_SAMPLES,
)

r = orbit["r"]
phi = orbit["phi"]
coordinate_time = orbit["coordinate_time"]

x_rel = r * __import__("numpy").cos(phi)
y_rel = r * __import__("numpy").sin(phi)

# -------------------- Newtonian reference --------------------
# Compare over the same numerical coordinate-time interval.
newtonian_time, x_newt, y_newt = integrate_newtonian_orbit(
    INITIAL_RADIUS, L, coordinate_time[-1], samples=len(coordinate_time)
)

# -------------------- Plot 1: orbital trajectories --------------------
fig, ax = plt.subplots(figsize=(8, 8))
ax.plot(x_rel, y_rel, label="General Relativity", linewidth=1.5)
ax.plot(x_newt, y_newt, "--", label="Newtonian mechanics", linewidth=1.2)
ax.add_patch(plt.Circle((0, 0), 2, color="black", label="Event horizon (r = 2)"))
ax.set_aspect("equal", adjustable="box")
ax.set_xlabel("x (geometrized length units)")
ax.set_ylabel("y (geometrized length units)")
ax.set_title("Particle orbit around a Schwarzschild black hole")
ax.grid(True, alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig(OUTPUT_DIR / "orbit_comparison.png", dpi=200)

# -------------------- Plot 2: radial coordinate vs coordinate time --------------------
fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(coordinate_time, r, label="Relativistic radial coordinate")
ax.axhline(6, linestyle=":", color="gray", label="ISCO (r = 6)")
ax.axhline(2, linestyle="--", color="black", label="Horizon (r = 2)")
ax.set_xlabel("Schwarzschild coordinate time t")
ax.set_ylabel("Radial coordinate r")
ax.set_title("Radial motion of the test particle")
ax.grid(True, alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig(OUTPUT_DIR / "radial_motion.png", dpi=200)

print("\nSimulation completed.")
print(f"Figures saved in: {OUTPUT_DIR.resolve()}")

plt.show()
