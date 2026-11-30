# Code of Figs. 2, 9 and 10

Language: Python 3 (tested with Python 3.12, numpy, scipy, matplotlib).

    pip install numpy scipy matplotlib

Run each script from this folder:

    python fig2_peak_timing.py   # Fig. 2 and Table I
    python fig9_tongue.py        # Fig. 9, fit of the tongue and prediction from the ringdowns
    python fig10_osc_freq.py     # Fig. 10

Each script prints its numbers and writes `output/<name>.pdf` and `.png`.

## Data files (folder `data/`)

| File | Content | Used by |
|---|---|---|
| `ringdown.csv` | Kinovea export of the configuration-test video (pull-pull, 3 Nov 2026): ringdowns at 0, +0.4 and -0.4 A DC | fig2, fig9 |
| `tongue_edges.csv` | For each Vpp: last stable and first unstable f_p at the lower and the upper edge of the tongue | fig9 |
| `threshold.csv` | Threshold search: f_p, Vpp, whether the oscillation grows | fig9 |

`tongue_edges.csv` and `threshold.csv` are taken from the summary of the lab
session of 3 November 2026 (Tables 2 and 3).

`fig10_osc_freq.py` contains its values (slide 43); they come from the
Kinovea exports of the five pump runs at 11.05 Hz.

| File | Purpose |
|---|---|
| `style.py` | common plot style and `save()` |
| `kinovea_peaks.py` | reads a Kinovea CSV; peak timing; fit of an exponentially decaying cosine |
