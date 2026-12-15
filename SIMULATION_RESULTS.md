# Simulation Results and Reproducibility Notes

## Scope

This work is a numerical simulation of an ideal, symmetric spinning top in steady precession. It does not include measured data from a physical top.

## Assumed model inputs

| Parameter | Value | Unit | Status |
|---|---:|---|---|
| Mass | 0.200 | kg | Assumed |
| Rotor radius | 0.060 | m | Assumed |
| Pivot-to-centre-of-mass distance | 0.040 | m | Assumed |
| Gravitational acceleration | 9.81 | m/s^2 | Standard value |
| Reference spin | 1200 | RPM | Assumed |
| Reference tilt | 30 | degree | Assumed |

## Reference output

| Quantity | Result |
|---|---:|
| Axial moment of inertia, I3 | 3.60e-4 kg m^2 |
| Transverse moment of inertia, I1 | 1.80e-4 kg m^2 |
| Fast-precession approximation | 1.734789 rad/s |
| Gravitational torque | 0.039240 N m |
| Total model energy | 2.910479 J |
| Relative torque residual at dt = 0.001 s | 5.01582e-7 |

## Important interpretation

- Increasing the spin from 900 to 1800 RPM lowers the fast-precession approximation from 2.3131 to 1.1565 rad/s at a fixed tilt of 30 degrees.
- Increasing the tilt from 15 to 60 degrees raises gravitational torque from 0.02031 to 0.06797 N m at 1200 RPM.
- The model energy remains constant because spin, precession rate, and tilt are fixed by construction and dissipative effects are omitted.
- The centred finite-difference residual decreases by approximately a factor of four when the time step is halved, consistent with second-order truncation error.
- This numerical consistency check is not an experimental validation of a real spinning top.

## Figure provenance

The included figure PDFs and PNGs were generated using Matplotlib from the Python-generated CSV data. Gnuplot scripts are included for independent regeneration, but Gnuplot itself was not available in the preparation environment and the scripts were not executed here.
