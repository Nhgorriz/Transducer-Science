"""Figure 10: oscillation frequency with the pump on and after it is switched off."""
import matplotlib.pyplot as plt
from style import W, INK, BLUE, ORANGE, save

G = 0.80
FP = 11.05
F_CENTRE = 11.117

DATA = [(1.00, 5.5249, 5.555),
        (1.12, 5.5257, 5.550),
        (1.25, 5.5268, 5.559),
        (1.38, 5.5240, 5.556),
        (1.50, 5.5259, 5.557)]

Ip = [G * v / 2 for v, _, _ in DATA]
f_on = [d[1] for d in DATA]
f_off = [d[2] for d in DATA]
for i, fo, ff in zip(Ip, f_on, f_off):
    print(f"I_p = {i:.3f} A: pump on {fo:.4f} Hz ({100 * (fo / (FP / 2) - 1):+.2f} % vs f_p/2), pump off {ff:.3f} Hz")

fig, ax = plt.subplots(figsize=(W, 2.2))
ax.axhline(FP / 2, color=BLUE, lw=1.0, ls=(0, (4, 2)), zorder=2, label=rf"$f_p/2$ = {FP / 2:.3f} Hz")
ax.axhline(F_CENTRE / 2, color=ORANGE, lw=1.0, ls=(0, (4, 2)), zorder=2,
           label=rf"$f_c/2$ = {F_CENTRE / 2:.3f} Hz (tongue centre)")
ax.plot(Ip, f_on, "o", ms=5, color=BLUE, zorder=4, label="Pump on (locked)")
ax.plot(Ip, f_off, "s", ms=4.5, color=INK, zorder=4, label="Pump off (free decay, 0.2–0.6 mm)")
ax.set_xlim(0.35, 0.65)
ax.set_ylim(5.51, 5.57)
ax.set_xlabel(r"Pump amplitude $I_p$ [A]")
ax.set_ylabel("Oscillation frequency [Hz]")
hh, ll = ax.get_legend_handles_labels()
order = [2, 3, 0, 1]
ax.legend([hh[j] for j in order], [ll[j] for j in order], loc="lower left", ncol=2, columnspacing=1.0,
          handlelength=1.8, bbox_to_anchor=(0.0, 1.0), borderaxespad=0.2)
save(fig, "osc_freq")
