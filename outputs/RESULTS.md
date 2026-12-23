# Verified simulation run

The default simulation was executed successfully using Python in a local environment.

## Parameters

| Quantity | Value |
|---|---:|
| Geometrized units | G = c = M = 1 |
| Schwarzschild radius | 2 |
| ISCO radius | 6 |
| Reference circular radius | 10.0 |
| Initial radius | 10.5 |
| Specific energy, E | 0.95625225 |
| Specific angular momentum, L | 3.77964473 |
| Proper-time integration limit | 1500 |
| Number of samples | 12000 |

## Generated figures

Running `python main.py` generates:

- `orbit_comparison.png` — relativistic and Newtonian trajectory comparison.
- `radial_motion.png` — radial coordinate as a function of Schwarzschild coordinate time.

The PNG outputs are generated locally and are not committed automatically by the current `.gitignore`. To include them in a future commit, remove the `outputs/*.png` ignore rule and add the generated files.
