"""Schwarzschild timelike geodesics in geometrized units G = c = M = 1."""

import numpy as np
from scipy.integrate import solve_ivp


def schwarzschild_f(r):
    """Return f(r) = 1 - 2/r."""
    return 1.0 - 2.0 / r


def circular_orbit_angular_momentum(radius):
    """Specific angular momentum for a circular timelike orbit."""
    if radius <= 3.0:
        raise ValueError("A timelike circular orbit requires radius > 3.")
    return np.sqrt(radius) / np.sqrt(1.0 - 3.0 / radius)


def specific_energy_at_turning_point(radius, angular_momentum):
    """Energy for dr/dtau = 0 at the supplied radius."""
    f = schwarzschild_f(radius)
    if f <= 0:
        raise ValueError("Initial radius must be outside the horizon (r > 2).")
    energy_squared = f * (1.0 + angular_momentum**2 / radius**2)
    return np.sqrt(energy_squared)


def relativistic_rhs(tau, state, energy, angular_momentum):
    """
    State = [r, dr/dtau, phi, t].
    Equations are for an equatorial timelike geodesic.
    """
    r, radial_velocity, phi, coordinate_time = state
    if r <= 2.0:
        raise ValueError("Integration reached the Schwarzschild horizon.")

    f = schwarzschild_f(r)
    radial_acceleration = (
        -1.0 / r**2
        + angular_momentum**2 / r**3
        - 3.0 * angular_momentum**2 / r**4
    )
    return [
        radial_velocity,
        radial_acceleration,
        angular_momentum / r**2,
        energy / f,
    ]


def horizon_guard(tau, state, energy, angular_momentum):
    """Stop before the Schwarzschild-coordinate horizon singularity."""
    return state[0] - 2.05


horizon_guard.terminal = True
horizon_guard.direction = -1


def integrate_relativistic_orbit(
    initial_radius,
    angular_momentum,
    energy,
    tau_max=1500.0,
    samples=12000,
):
    initial_state = [initial_radius, 0.0, 0.0, 0.0]
    tau_values = np.linspace(0.0, tau_max, samples)

    solution = solve_ivp(
        relativistic_rhs,
        (0.0, tau_max),
        initial_state,
        args=(energy, angular_momentum),
        t_eval=tau_values,
        events=horizon_guard,
        rtol=1e-9,
        atol=1e-11,
        max_step=0.5,
    )
    if not solution.success:
        raise RuntimeError(solution.message)

    r, radial_velocity, phi, coordinate_time = solution.y
    return {
        "tau": solution.t,
        "r": r,
        "radial_velocity": radial_velocity,
        "phi": phi,
        "coordinate_time": coordinate_time,
    }


def integrate_newtonian_orbit(initial_radius, angular_momentum, time_max, samples=12000):
    """Newtonian central-force orbit with the same initial tangential speed."""

    initial_tangential_speed = angular_momentum / initial_radius

    def rhs(time, state):
        x, y, vx, vy = state
        radius = np.hypot(x, y)
        ax = -x / radius**3
        ay = -y / radius**3
        return [vx, vy, ax, ay]

    initial_state = [initial_radius, 0.0, 0.0, initial_tangential_speed]
    times = np.linspace(0.0, time_max, samples)
    solution = solve_ivp(
        rhs,
        (0.0, time_max),
        initial_state,
        t_eval=times,
        rtol=1e-9,
        atol=1e-11,
        max_step=0.5,
    )
    if not solution.success:
        raise RuntimeError(solution.message)

    return solution.t, solution.y[0], solution.y[1]
