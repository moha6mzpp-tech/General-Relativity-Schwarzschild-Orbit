# Geodesic Motion Around a Schwarzschild Black Hole

A computational General Relativity project exploring the motion of a massive test particle around a non-rotating, spherically symmetric black hole.

**Level:** Undergraduate physics  
**University context:** USTHB — University of Science and Technology Houari Boumediene  
**Language:** Python 3

## 1. Project question

How does the trajectory of a massive particle near a Schwarzschild black hole differ from its Newtonian orbit?

This project numerically integrates timelike geodesic equations, plots the orbit, and examines radial motion.

## 2. Physical model

In the equatorial plane (\(\theta=\pi/2\)), the Schwarzschild metric is

\[
ds^2=-\left(1-\frac{2GM}{c^2r}\right)c^2dt^2
+\left(1-\frac{2GM}{c^2r}\right)^{-1}dr^2+r^2d\phi^2.
\]

We use geometrized units \(G=c=M=1\), so

\[
f(r)=1-\frac{2}{r},\qquad
ds^2=-f(r)dt^2+f(r)^{-1}dr^2+r^2d\phi^2.
\]

For a massive particle parametrized by proper time \(\tau\), the conserved specific energy \(E\) and angular momentum \(L\) give

\[
\frac{dt}{d\tau}=\frac{E}{f(r)},\qquad
\frac{d\phi}{d\tau}=\frac{L}{r^2},
\]

and the radial equation

\[
\frac{d^2r}{d\tau^2}
=-\frac{1}{r^2}+\frac{L^2}{r^3}-\frac{3L^2}{r^4}.
\]

These equations describe equatorial timelike geodesics in the Schwarzschild spacetime.

For a circular orbit of radius \(r_c\),

\[
L_c=\frac{\sqrt{r_c}}{\sqrt{1-3/r_c}}.
\]

Timelike circular orbits exist for \(r_c>3\), and are stable for \(r_c>6\). The innermost stable circular orbit (ISCO) is at \(r=6\) in these units.

## 3. Numerical experiment

The default simulation starts at \(r=10.5\), with zero initial radial velocity. Its angular momentum is chosen from the circular-orbit expression at \(r_c=10\). The initial energy is calculated from the timelike normalization condition. This produces a small radial perturbation around a stable orbit.

A Newtonian reference orbit is also integrated using the same initial position and tangential speed \(v_\phi=L/r\). This is an illustrative comparison: relativistic proper time and Newtonian coordinate time are not physically identical.

## 4. Installation

Python 3.10 or newer is recommended.

```bash
git clone https://github.com/moha6mzpp-tech/General-Relativity-Schwarzschild-Orbit.git
cd General-Relativity-Schwarzschild-Orbit
python -m venv .venv
```

Activate the environment:

- Windows PowerShell: `.venv\\Scripts\\Activate.ps1`
- macOS/Linux: `source .venv/bin/activate`

Install dependencies:

```bash
pip install -r requirements.txt
```

## 5. Run the simulation

```bash
python main.py
```

The program saves plots in `outputs/` and displays them.

## 6. Verified example run

The default configuration was executed successfully with Python. It reported:

- Specific energy: `E = 0.95625225`
- Specific angular momentum: `L = 3.77964473`
- Schwarzschild radius: `r_s = 2`
- ISCO radius: `r_ISCO = 6`

The run generates `outputs/orbit_comparison.png` and `outputs/radial_motion.png` on your machine. See [outputs/RESULTS.md](outputs/RESULTS.md) for the run summary.

## 7. Project structure

```text
.
├── main.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
├── src/
│   ├── __init__.py
│   └── geodesics.py
└── outputs/
    └── (generated figures)
```

## 8. Exercises and questions

1. **Derivation:** Starting from the Schwarzschild metric and geodesic Lagrangian, derive the conserved quantities \(E\) and \(L\).
2. **Circular orbits:** Derive the expression for \(L_c\) and show that stable circular orbits require \(r_c>6\).
3. **ISCO:** Explain the physical meaning of the innermost stable circular orbit.
4. **Numerical experiment:** Change `CIRCULAR_RADIUS` and `INITIAL_RADIUS` in `main.py`. What happens as the orbit approaches the ISCO?
5. **Precession:** Measure the angle between successive periapsis passages and compare it with the Newtonian prediction.
6. **Interpretation:** Explain why a relativistic orbit does not generally close into a fixed ellipse.

## 9. Assumptions and limitations

- The black hole is non-rotating and uncharged.
- The particle is a test particle: its mass and gravitational field do not alter the spacetime geometry.
- Motion is restricted to the equatorial plane.
- Radiation reaction, accretion, and quantum effects are ignored.
- Schwarzschild coordinates are singular at the event horizon \(r=2\). The numerical example remains outside the horizon.

## 10. References

- S. Carroll, *Spacetime and Geometry: An Introduction to General Relativity*, Addison-Wesley.
- B. Schutz, *A First Course in General Relativity*, Cambridge University Press.
- Sean M. Carroll, lecture notes: https://arxiv.org/abs/gr-qc/9712019

## 11. License

This project is distributed under the MIT License; see [LICENSE](LICENSE).

---

**Author:** Moha (edit if you prefer a different author name)  
**University:** USTHB — University of Science and Technology Houari Boumediene  
**Subject:** General Relativity  
**Academic year:** 2026–2027
