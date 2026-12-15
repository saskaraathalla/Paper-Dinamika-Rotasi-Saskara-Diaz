"""Regenerate the PDF figures from the CSV files using Matplotlib.
The paper's Gnuplot scripts are provided separately for the required workflow.
"""
from pathlib import Path
import csv
import math
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle, Arc

ROOT = Path(__file__).resolve().parent
FIG = ROOT / 'figures'
DATA = ROOT / 'data'
FIG.mkdir(exist_ok=True)
plt.rcParams.update({
    'font.family': 'serif', 'font.size': 8,
    'axes.labelsize': 8, 'axes.titlesize': 9,
    'legend.fontsize': 7, 'xtick.labelsize': 7, 'ytick.labelsize': 7,
    'savefig.bbox': 'tight', 'savefig.pad_inches': 0.04,
})

# Plot 1: precession versus spin rate.
with (DATA / 'precession_vs_spin.csv').open() as f:
    rows = list(csv.DictReader(f))
x = [float(r['spin_rpm']) for r in rows]
y_fast = [float(r['precession_fast_rad_s']) for r in rows]
y_slow = [float(r['precession_slow_rad_s']) for r in rows]
fig, ax = plt.subplots(figsize=(3.35, 2.35))
ax.plot(x, y_fast, 'o-', lw=1.3, ms=4, label='Pendekatan putaran cepat')
ax.plot(x, y_slow, 's--', lw=1.1, ms=3.5, label='Akar lambat analitik')
ax.set_xlabel('Kecepatan putar, $n$ (RPM)')
ax.set_ylabel('Laju presesi, $\\Omega_p$ (rad/s)')
ax.set_title('Laju presesi terhadap kecepatan putar')
ax.grid(True, lw=.4, alpha=.45)
ax.legend(frameon=False)
fig.savefig(FIG / 'precession_vs_spin.pdf')
fig.savefig(FIG / 'precession_vs_spin.png', dpi=300)
plt.close(fig)

# Plot 2: torque against tilt angle.
with (DATA / 'torque_vs_tilt.csv').open() as f:
    rows = list(csv.DictReader(f))
x = [float(r['tilt_deg']) for r in rows]
y = [float(r['torque_Nm']) for r in rows]
fig, ax = plt.subplots(figsize=(3.35, 2.35))
ax.plot(x, y, 'o-', lw=1.3, ms=4)
ax.set_xlabel('Sudut kemiringan, $\\theta$ (derajat)')
ax.set_ylabel('Torsi gravitasi, $\\tau$ (N m)')
ax.set_title('Torsi gravitasi terhadap sudut kemiringan')
ax.grid(True, lw=.4, alpha=.45)
fig.savefig(FIG / 'torque_vs_tilt.pdf')
fig.savefig(FIG / 'torque_vs_tilt.png', dpi=300)
plt.close(fig)

# Plot 3: energy components through time.
with (DATA / 'energy_vs_time.csv').open() as f:
    rows = list(csv.DictReader(f))
t = [float(r['time_s']) for r in rows]
series = [
    ('kinetic_spin_J', 'Energi kinetik spin'),
    ('kinetic_precession_J', 'Energi kinetik presesi'),
    ('potential_J', 'Energi potensial'),
    ('total_energy_J', 'Energi mekanik total'),
]
fig, ax = plt.subplots(figsize=(3.35, 2.35))
for key, label in series:
    ax.plot(t, [float(r[key]) for r in rows], lw=1.1, label=label)
ax.set_xlabel('Waktu, $t$ (s)')
ax.set_ylabel('Energi (J)')
ax.set_title('Komponen energi terhadap waktu')
ax.grid(True, lw=.4, alpha=.45)
ax.legend(frameon=False, loc='center right')
fig.savefig(FIG / 'energy_vs_time.pdf')
fig.savefig(FIG / 'energy_vs_time.png', dpi=300)
plt.close(fig)

# Free-body sketch of the symmetric top.
fig, ax = plt.subplots(figsize=(3.35, 2.65))
ax.set_aspect('equal')
ax.set_xlim(-0.1, 1.6); ax.set_ylim(-0.08, 1.45); ax.axis('off')
O = (0.18, 0.16)
C = (0.88, 0.83)
# Vertical reference axis and tilted top axis.
ax.plot([O[0], O[0]], [O[1], 1.36], 'k:', lw=1.0)
ax.plot([O[0], C[0]], [O[1], C[1]], 'k-', lw=2.0)
# Approximate rotor disk as an ellipse across the top axis.
ax.add_patch(plt.matplotlib.patches.Ellipse(C, 0.72, 0.19, angle=43.7,
                                            fill=False, lw=1.6, ec='black'))
ax.add_patch(Circle(O, 0.025, color='black'))
ax.add_patch(Circle(C, 0.025, color='black'))
# Weight vector.
ax.add_patch(FancyArrowPatch((C[0], C[1]-0.02), (C[0], 0.24),
                             arrowstyle='-|>', mutation_scale=10, lw=1.2, color='black'))
ax.text(C[0]+0.06, 0.46, '$mg$', fontsize=9)
# r and labels.
ax.text(0.49, 0.43, '$r$', fontsize=9)
ax.text(C[0]+0.10, C[1]+0.14, 'Pusat massa', fontsize=7)
ax.text(O[0]-0.10, O[1]-0.10, '$O$ (pivot)', fontsize=7)
ax.text(O[0]-0.10, 1.36, '$\\hat{z}$', fontsize=8)
# theta arc from vertical toward rotor axis.
arc = Arc(O, 0.48, 0.48, angle=0, theta1=0, theta2=43.7, lw=1.0)
ax.add_patch(arc)
ax.text(0.39, 0.36, '$\\theta$', fontsize=9)
# Torque arrow around pivot plane.
ax.add_patch(FancyArrowPatch((0.28, 0.17), (0.50, 0.04), connectionstyle='arc3,rad=-0.55',
                             arrowstyle='-|>', mutation_scale=9, lw=1.1, color='black'))
ax.text(0.52, 0.01, '$\\tau= mgr\\sin\\theta$', fontsize=8)
ax.text(0.83, 1.27, 'Sumbu simetri', fontsize=7)
fig.savefig(FIG / 'top_model.pdf')
fig.savefig(FIG / 'top_model.png', dpi=300)
plt.close(fig)

# Measurement / data processing chain: wide layout for IEEE two-column figure.
fig, ax = plt.subplots(figsize=(7.0, 1.45))
ax.set_xlim(0, 10); ax.set_ylim(0, 2.0); ax.axis('off')
blocks = [
    (0.15, 0.75, 1.65, 0.85, 'Gasing fisik', 'objek kajian'),
    (2.20, 0.75, 1.65, 0.85, 'Instrumen', 'RPM dan sudut'),
    (4.25, 0.75, 1.65, 0.85, 'Akuisisi data', 'rekam variabel'),
    (6.30, 0.75, 1.65, 0.85, 'Python', 'model + CSV'),
    (8.35, 0.75, 1.50, 0.85, 'Gnuplot', 'grafik'),
]
for x0, y0, w, h, title, sub in blocks:
    ax.add_patch(Rectangle((x0, y0), w, h, fill=False, ec='black', lw=1.0))
    ax.text(x0+w/2, y0+0.56, title, ha='center', va='center', fontsize=8, weight='bold')
    ax.text(x0+w/2, y0+0.23, sub, ha='center', va='center', fontsize=6.3, wrap=True)
for i in range(len(blocks)-1):
    x1 = blocks[i][0] + blocks[i][2]
    x2 = blocks[i+1][0]
    ax.add_patch(FancyArrowPatch((x1+0.03, 1.17), (x2-0.03, 1.17),
                                 arrowstyle='-|>', mutation_scale=9, lw=1.0, color='black'))
ax.text(5.0, 0.25, 'Pengukuran massa dan geometri: timbangan digital dan jangka sorong; laporkan resolusi serta kalibrasi alat.',
        ha='center', va='center', fontsize=7, style='italic')
fig.savefig(FIG / 'measurement_chain.pdf')
fig.savefig(FIG / 'measurement_chain.png', dpi=300)
plt.close(fig)

print('PDF and PNG figures generated in', FIG)
