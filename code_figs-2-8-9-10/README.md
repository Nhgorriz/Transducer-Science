# Code of the report figures (Appendix B)

Language: Python 3 (tested with Python 3.12, numpy, scipy, matplotlib).

    pip install numpy scipy matplotlib

Run each script from this folder:

    python fig2_peak_timing.py        # Fig. 2  + Table I
    python fig8_stiffness_current.py  # K_small, epsilon, mu_A (Section III-G)
    python fig9_tongue.py             # Fig. 9  + fit of E18 (mu_A, zeta) and the prediction
    python fig10_osc_freq.py          # Fig. 10

Each script prints its numbers and writes `output/<name>.pdf` and `.png`.

## Data files (folder `data/`)

| File | Content | Used by |
|---|---|---|
| `ringdown.csv` | Kinovea export of the configuration-test video (pull-pull, 3 Nov 2026): ringdowns at 0, +0.4 and -0.4 A DC | fig2, fig8, fig9 |
| `tongue_edges.csv` | For each Vpp: last stable and first unstable f_p at the lower and the upper edge of the tongue | fig9 |
| `threshold.csv` | Threshold search: f_p, Vpp, whether the oscillation grows | fig9 |

`tongue_edges.csv` and `threshold.csv` are taken from the summary of the lab
session of 3 November 2026 (Tables 2 and 3). The stepped frequencies of the
edges are the edge value minus and plus half the step.

`fig10_osc_freq.py` still contains its values (slide 43); they come from the
Kinovea exports of the five pump runs at 11.05 Hz (`PR_11.05hz_<Vpp>V.csv`).

| File | Purpose |
|---|---|
| `style.py` | common plot style and `save()` |
| `kinovea_peaks.py` | reads a Kinovea CSV; peak timing with parabolic refinement; fit of an exponentially decaying cosine |
