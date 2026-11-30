"""Figure 9: instability tongue, fitted model and predicted model."""
import csv
import numpy as np
import matplotlib.pyplot as plt
from style import W, INK, INK2, MUTED, BLUE, ORANGE, save
from kinovea_peaks import (RINGDOWN_CSV, RINGDOWN_SEGMENTS, load_kinovea_csv, find_peaks,
                           band_frequency, fit_decay)

G = 0.80


def read_csv(path):
    with open(path, newline="") as fh:
        return list(csv.DictReader(fh))


# Measured edges
Ip, fl, el, fu, eu = [], [], [], [], []
for r in read_csv("data/tongue_edges.csv"):
    lo = float(r["lower_last_stable_Hz"]), float(r["lower_first_unstable_Hz"])
    up = float(r["upper_first_unstable_Hz"]), float(r["upper_last_stable_Hz"])
    Ip.append(G * float(r["Vpp_V"]) / 2)
    fl.append(np.mean(lo)); el.append(abs(lo[1] - lo[0]) / 2)
    fu.append(np.mean(up)); eu.append(abs(up[1] - up[0]) / 2)
Ip, fl, el, fu, eu = map(np.array, (Ip, fl, el, fu, eu))
centre = np.mean((fl + fu) / 2)
f0 = centre / 2

# Threshold
thr = {}
for r in read_csv("data/threshold.csv"):
    fp, I = float(r["fp_Hz"]), G * float(r["Vpp_V"]) / 2
    stable, unstable = thr.setdefault(fp, ([], []))
    (unstable if r["grows"].strip() == "yes" else stable).append(I)

# Predicted model
t, x = load_kinovea_csv(RINGDOWN_CSV)
f_small = {}
for I, (t0, t1) in RINGDOWN_SEGMENTS.items():
    tp, ap, _ = find_peaks(t, x, t0, t1)
    f_small[I], _ = band_frequency(tp, ap, 0.6, 2.0)
I_dc = max(RINGDOWN_SEGMENTS)
eps = {I: (f_small[I] / f_small[0.0]) ** 2 - 1 for I in f_small}
MU_A = abs(eps[I_dc] - eps[-I_dc]) / (2 * I_dc)
F_SMALL = f_small[0.0]
_, ZETA_SMALL = fit_decay(t, x, *RINGDOWN_SEGMENTS[0.0])

# Fitted model
h = (fu - fl) / (4 * f0)
eh = np.hypot(el, eu) / (4 * f0)
y, ey, xI = h**2, 2 * h * eh, Ip**2
w = 1 / ey**2
A = np.vstack([xI, np.ones_like(xI)]).T
cov = np.linalg.inv(A.T @ (A * w[:, None]))
a, b = cov @ (A.T @ (w * y))
ea, eb = np.sqrt(np.diag(cov))
mu_fit, emu = 4 * np.sqrt(a), 2 * ea / np.sqrt(a)
z_fit, ez = np.sqrt(-b), eb / (2 * np.sqrt(-b))
print(f"tongue centre {centre:.3f} Hz ({100 * (centre / (2 * F_SMALL) - 1):+.1f} % from 2 f_r,small)")
print(f"fit: mu_A = {mu_fit:.3f} +- {emu:.3f} 1/A, zeta = {z_fit:.4f} +- {ez:.4f}, vertex {4 * z_fit / mu_fit:.2f} A")
print(f"ringdowns: f_r,small = {F_SMALL:.4f} Hz, mu_A = {MU_A:.3f} 1/A, zeta_small = {ZETA_SMALL:.4f}")
print(f"prediction: threshold 4 zeta / mu_A = {4 * ZETA_SMALL / MU_A:.2f} A, centre {2 * F_SMALL:.2f} Hz")

# Figure 9
I = np.linspace(0.3, 0.86, 400)
fig, ax = plt.subplots(figsize=(W, 2.5))
h2 = a * I**2 + b
m = h2 > 0
for sgn in (-1, 1):
    ax.plot(centre * (1 + sgn * np.sqrt(h2[m])), I[m], color=BLUE, lw=1.3,
            label="Fitted model" if sgn == 1 else None)
h2r = (MU_A * I / 4) ** 2 - ZETA_SMALL**2
m = h2r > 0
for sgn in (-1, 1):
    ax.plot(2 * F_SMALL * (1 + sgn * np.sqrt(h2r[m])), I[m], color=ORANGE, lw=1.3, ls=(0, (4, 2)),
            label="Predicted model" if sgn == 1 else None)
ax.errorbar(np.r_[fl, fu], np.r_[Ip, Ip], xerr=np.r_[el, eu], fmt="o", ms=3.5, color=INK, ecolor=INK2,
            elinewidth=0.7, capsize=1.5, zorder=5, label="Measured edges")
for fp, (stable, unstable) in sorted(thr.items()):
    if stable and unstable:
        lo, hi = max(stable), min(unstable)
        ax.errorbar([fp], [(lo + hi) / 2], yerr=[(hi - lo) / 2], fmt="s", ms=4, mfc="white", mec=INK,
                    ecolor=INK, elinewidth=0.8, capsize=1.5, zorder=6, label=f"Threshold at {fp:.2f} Hz")
    elif unstable:
        ax.plot([fp], [min(unstable)], "^", ms=4.5, mfc=INK, mec=INK, zorder=6, label=f"Grows at {fp:.2f} Hz")
ax.axvline(centre, color=MUTED, lw=0.6, ls=":", zorder=1)
ax.text(centre + 0.008, 0.865, f"{centre:.3f} Hz", color=INK2, fontsize=6.5, va="top")
ax.set_xlim(10.7, 11.55)
ax.set_ylim(0.3, 0.88)
ax.set_xlabel(r"Pump frequency $f_p$ [Hz]")
ax.set_ylabel(r"Pump amplitude $I_p$ [A]")
ax.legend(loc="upper center", ncol=2, columnspacing=1.0, handlelength=1.8, bbox_to_anchor=(0.5, 1.30))
save(fig, "tongue")
