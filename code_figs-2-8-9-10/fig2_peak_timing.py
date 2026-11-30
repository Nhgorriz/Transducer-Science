"""Figure 2 and Table I: frequency of each period of the free decay at 0 A."""
import sys
import numpy as np
import matplotlib.pyplot as plt
from style import W, INK2, GRID, BLUE, ORANGE, save
from kinovea_peaks import RINGDOWN_CSV, RINGDOWN_SEGMENTS, load_kinovea_csv, find_peaks, periods, band_frequency

csv = sys.argv[1] if len(sys.argv) > 1 else RINGDOWN_CSV
t, x = load_kinovea_csv(csv)
tp, ap, x_eq = find_peaks(t, x, *RINGDOWN_SEGMENTS[0.0])
f, a = periods(tp, ap)

bands = [("Whole decay", 0.0, 1e9), ("Large amplitude", 3.0, 25.0), ("Small amplitude", 0.6, 2.0)]
res = {}
for name, lo, hi in bands:
    fr, n = band_frequency(tp, ap, lo, hi)
    res[name] = fr
    print(f"{name:16s} N = {n:2d}  f_r = {fr:.3f} Hz")
print(f"small / large - 1 = {100 * (res['Small amplitude'] / res['Large amplitude'] - 1):.1f} %")

fig, ax = plt.subplots(figsize=(W, 2.1))
ax.errorbar(a, f, yerr=0.03, fmt="o", ms=3, color=INK2, ecolor=GRID, elinewidth=0.8, capsize=0, zorder=3,
            label="One period (±0.03 Hz)")
fb, fs = res["Large amplitude"], res["Small amplitude"]
ax.plot([3, 25], [fb, fb], color=BLUE, lw=1.6, zorder=4, label=f"Mean 3–25 mm: {fb:.3f} Hz")
ax.plot([0.6, 2], [fs, fs], color=ORANGE, lw=1.6, zorder=4, label=f"Mean 2–0.6 mm: {fs:.3f} Hz")
ax.set_xscale("log")
ax.set_xlim(30, 0.15)
ax.set_xticks([20, 10, 5, 2, 1, 0.5, 0.2])
ax.set_xticklabels(["20", "10", "5", "2", "1", "0.5", "0.2"])
ax.set_xlabel("Amplitude of the period [mm] (decay runs left to right)")
ax.set_ylabel("Frequency [Hz]")
ax.legend(loc="upper left", handlelength=1.6)
save(fig, "peak_timing")
