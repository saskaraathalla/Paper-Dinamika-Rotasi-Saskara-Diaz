#!/usr/bin/env python3
"""Reproducible ideal-top simulation for the IEEE conference paper.

Uses only the Python standard library. All exported quantities use SI units.
The model is an ideal, symmetric, rapidly spinning top in steady precession;
friction, air drag, and nutation are excluded.
"""
from __future__ import annotations

import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
DATA.mkdir(exist_ok=True)

# Illustrative assumptions (not measurements from a physical top).
MASS_KG = 0.200
ROTOR_RADIUS_M = 0.060
PIVOT_TO_CM_M = 0.040
G_M_S2 = 9.81
SPIN_RPM = (900.0, 1200.0, 1500.0, 1800.0)
TILT_DEG = (15.0, 30.0, 45.0, 60.0)
REFERENCE_RPM = 1200.0
REFERENCE_TILT_DEG = 30.0
DURATION_S = 10.0

I3 = 0.5 * MASS_KG * ROTOR_RADIUS_M**2  # symmetry-axis inertia (kg m^2)
I1 = 0.25 * MASS_KG * ROTOR_RADIUS_M**2  # transverse inertia (kg m^2)
MGR = MASS_KG * G_M_S2 * PIVOT_TO_CM_M  # N m


def rpm_to_rad_s(rpm: float) -> float:
    return rpm * 2.0 * math.pi / 60.0


def fast_precession(spin_rad_s: float) -> float:
    """Leading-order gyroscopic precession rate (rad/s)."""
    return MGR / (I3 * spin_rad_s)


def slow_root_precession(spin_rad_s: float, tilt_rad: float) -> float:
    """Slow steady-precession root retaining transverse-inertia term."""
    disc = (I3 * spin_rad_s) ** 2 - 4.0 * I1 * MGR * math.cos(tilt_rad)
    if disc < 0.0:
        raise ValueError("No real steady-precession roots for these parameters")
    # Rationalized form avoids subtractive cancellation.
    return 2.0 * MGR / (I3 * spin_rad_s + math.sqrt(disc))


def write_csv(filename: str, header: list[str], rows: list[list[object]]) -> None:
    with (DATA / filename).open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)


def main() -> None:
    # Experiment 1: spin rate sweep at a fixed tilt.
    theta_ref = math.radians(REFERENCE_TILT_DEG)
    spin_rows = []
    for rpm in SPIN_RPM:
        omega = rpm_to_rad_s(rpm)
        omega_fast = fast_precession(omega)
        omega_slow = slow_root_precession(omega, theta_ref)
        rel_diff = abs(omega_fast - omega_slow) / omega_slow * 100.0
        spin_rows.append([f"{rpm:.1f}", f"{omega:.8f}", f"{omega_fast:.8f}",
                          f"{omega_slow:.8f}", f"{rel_diff:.6f}"])
    write_csv("precession_vs_spin.csv",
              ["spin_rpm", "spin_rad_s", "precession_fast_rad_s",
               "precession_slow_rad_s", "relative_difference_percent"], spin_rows)

    # Experiment 2: tilt sweep at a fixed spin rate.
    omega_ref = rpm_to_rad_s(REFERENCE_RPM)
    omega_fast_ref = fast_precession(omega_ref)
    tilt_rows = []
    for tilt_deg in TILT_DEG:
        theta = math.radians(tilt_deg)
        torque = MGR * math.sin(theta)
        omega_slow = slow_root_precession(omega_ref, theta)
        tilt_rows.append([f"{tilt_deg:.1f}", f"{torque:.8f}",
                          f"{omega_fast_ref:.8f}", f"{omega_slow:.8f}"])
    write_csv("torque_vs_tilt.csv",
              ["tilt_deg", "torque_Nm", "precession_fast_rad_s",
               "precession_slow_rad_s"], tilt_rows)

    # Reference energy: spin + precession kinetic energy + gravitational PE.
    theta = theta_ref
    omega_p = omega_fast_ref
    k_spin = 0.5 * I3 * omega_ref**2
    k_precession = 0.5 * I1 * (omega_p * math.sin(theta))**2
    potential = MGR * math.cos(theta)
    total_energy = k_spin + k_precession + potential
    energy_rows = []
    for i in range(501):
        t = DURATION_S * i / 500.0
        energy_rows.append([f"{t:.5f}", f"{k_spin:.10f}",
                            f"{k_precession:.10f}", f"{potential:.10f}",
                            f"{total_energy:.10f}"])
    write_csv("energy_vs_time.csv",
              ["time_s", "kinetic_spin_J", "kinetic_precession_J",
               "potential_J", "total_energy_J"], energy_rows)

    # Finite-difference check of dL/dt = tau for the leading-order model.
    # A centred difference has O(dt^2) truncation error.
    verify_rows = []
    for dt in (0.020, 0.010, 0.005, 0.002, 0.001, 0.0005):
        t = [0.5 - dt, 0.5, 0.5 + dt]
        phi = [omega_p * ti for ti in t]
        n = [[math.sin(theta) * math.cos(p),
              math.sin(theta) * math.sin(p), math.cos(theta)] for p in phi]
        L = [[I3 * omega_ref * comp for comp in ni] for ni in n]
        dLdt = [(L[2][j] - L[0][j]) / (2.0 * dt) for j in range(3)]
        # tau = m g r (z_hat x n) at the centre sample.
        tau = [MGR * (-n[1][1]), MGR * n[1][0], 0.0]
        residual = math.sqrt(sum((dLdt[j] - tau[j])**2 for j in range(3)))
        tau_mag = math.sqrt(sum(v*v for v in tau))
        rel_error = residual / tau_mag
        verify_rows.append([f"{dt:.7f}", f"{rel_error:.10e}"])
    write_csv("verification.csv", ["dt_s", "max_relative_torque_residual"], verify_rows)

    # Single-row parameter metadata for reproducibility.
    write_csv("parameters.csv",
              ["parameter", "value", "unit", "status"],
              [["mass", MASS_KG, "kg", "assumed"],
               ["rotor_radius", ROTOR_RADIUS_M, "m", "assumed"],
               ["pivot_to_center_of_mass", PIVOT_TO_CM_M, "m", "assumed"],
               ["gravity", G_M_S2, "m/s^2", "standard value"],
               ["I3", f"{I3:.10g}", "kg m^2", "calculated"],
               ["I1", f"{I1:.10g}", "kg m^2", "calculated"],
               ["reference_spin", REFERENCE_RPM, "RPM", "assumed"],
               ["reference_tilt", REFERENCE_TILT_DEG, "degree", "assumed"]])

    print("Simulation complete. CSV files written to:", DATA)
    print(f"I3 = {I3:.8g} kg m^2; I1 = {I1:.8g} kg m^2")
    print(f"Reference fast-precession rate = {omega_fast_ref:.6f} rad/s")
    print(f"Reference torque = {MGR * math.sin(theta_ref):.6f} N m")
    print(f"Reference total energy = {total_energy:.6f} J")
    print("Maximum torque residual at dt=0.001 s =", verify_rows[4][1])


if __name__ == "__main__":
    main()
