"""Figure 8 and Section III-G: small-amplitude stiffness against the DC current."""
import sys
import numpy as np
import matplotlib.pyplot as plt
from style import W, INK2, TERRA, save
from kinovea_peaks import RINGDOWN_CSV, RINGDOWN_SEGMENTS, load_kinovea_csv, find_peaks, band_frequency

M_EFF = 0.1145
I_DC = 0.4

csv = sys.argv[1] if len(sys.argv) > 1 else RINGDOWN_CSV
t, x = load_kinovea_csv(csv)
K = {}
for I, (t0, t1) in RINGDOWN_SEGMENTS.items():
    tp, ap, _ = find_peaks(t, x, t0, t1)
    f_small, n = band_frequency(tp, ap, 0.6, 2.0)
    K[I] = M_EFF * (2 * np.pi * f_small) ** 2
    print(f"I = {I:+.1f} A: f_r,small = {f_small:.4f} Hz ({n} periods), K_small = {K[I]:.1f} N/m")

eps_p = K[+I_DC] / K[0.0] - 1
eps_m = K[-I_DC] / K[0.0] - 1
mu_A = abs(eps_p - eps_m) / (2 * I_DC)
print(f"epsilon(+I) = {100 * eps_p:+.1f} %, epsilon(-I) = {100 * eps_m:+.1f} %")
print(f"mu_A = {mu_A:.3f} 1/A, sum f'' = mu_A K(0) = {mu_A * K[0.0]:.2f} N/(A m)")

fig, ax = plt.subplots(figsize=(W, 2.1))
I = sorted(K)
ax.plot(I, [K[i] for i in I], "-o", color=TERRA, lw=1.4, ms=5, mec="white", mew=1.0, zorder=3)
for i in I:
    ax.annotate(f"{K[i]:.1f}", (i, K[i]), textcoords="offset points", xytext=(-6, 4), ha="right",
                fontsize=7, color=INK2)
ax.set_xlim(-0.5, 0.5)
ax.set_ylim(125, 150)
ax.set_xticks([-0.50, -0.25, 0.0, 0.25, 0.50])
ax.set_xlabel("DC current $I$ [A]")
ax.set_ylabel(r"$K_{\mathrm{small}}$ [N/m]")
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
save(fig, "stiffness_current")
