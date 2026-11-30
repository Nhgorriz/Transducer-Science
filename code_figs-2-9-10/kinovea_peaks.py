"""Kinovea ringdowns: reading, peak timing and decay fit."""
import numpy as np
from scipy.optimize import curve_fit

RINGDOWN_CSV = "data/ringdown.csv"
RINGDOWN_SEGMENTS = {0.0: (2.6, 19.5), +0.4: (20.5, 37.5), -0.4: (38.3, 51.1)}


def load_kinovea_csv(path):
    t, x = [], []
    with open(path, encoding="utf-8-sig") as fh:
        next(fh)
        for line in fh:
            a, b = line.strip().replace('"', "").split(";")
            t.append(float(a.replace(",", ".")) / 1000.0)
            x.append(float(b.replace(",", ".")) * 10.0)
    return np.array(t), np.array(x)


def find_peaks(t, x, t0, t1, a_min=0.15):
    m = (t > t0) & (t < t1)
    tt, xx = t[m], x[m]
    x_eq = np.median(xx[-200:])
    tp, ap = [], []
    for i in range(1, len(xx) - 1):
        if xx[i] > xx[i - 1] and xx[i] >= xx[i + 1]:
            den = xx[i - 1] - 2 * xx[i] + xx[i + 1]
            d = 0.5 * (xx[i - 1] - xx[i + 1]) / den if den != 0 else 0.0
            tp.append(tt[i] + d * (tt[i + 1] - tt[i]))
            ap.append(xx[i] - 0.25 * (xx[i - 1] - xx[i + 1]) * d - x_eq)
    tp, ap = np.array(tp), np.array(ap)
    keep = ap > a_min
    return tp[keep], ap[keep], x_eq


def periods(tp, ap):
    return 1.0 / np.diff(tp), ap[:-1]


def band_frequency(tp, ap, a_lo, a_hi):
    f, a = periods(tp, ap)
    sel = (a >= a_lo) & (a <= a_hi)
    n = int(sel.sum())
    return n / np.sum(1.0 / f[sel]), n


def fit_decay(t, x, t0, t1, a_hi=2.0, a_lo=0.6):
    tp, ap, x_eq = find_peaks(t, x, t0, t1)
    i0 = np.argmax(ap <= a_hi)
    i1 = np.argmax(ap <= a_lo)
    ta, tb = tp[i0], tp[i1]
    m = (t >= ta) & (t <= tb)

    def model(tt, c, A, s, f, ph):
        return c + A * np.exp(-s * tt) * np.cos(2 * np.pi * f * tt + ph)

    p0 = [x_eq, ap[i0], 0.5, (i1 - i0) / (tb - ta), 0.0]
    (c, A, s, f, ph), _ = curve_fit(model, t[m] - ta, x[m], p0=p0, maxfev=20000)
    return f, s / np.sqrt((2 * np.pi * f) ** 2 + s ** 2)
