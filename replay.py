"""Regenerate the CFAP74 fluorescence-intensity values of Supplementary Fig. S7b in PMC11443074
from a seeded NumPy random stream and compare them with the published Source Data.

Paper: Zhang X., Huang G., Jiang T., et al. "CEP112 coordinates translational regulation of
essential fertility genes during spermiogenesis through phase separation in humans and mice."
Nature Communications 2024; 15: 8465. https://doi.org/10.1038/s41467-024-52705-8

Source data: 41467_2024_52705_MOESM11_ESM.xlsx, sheet "Figure S7", panel "Figure S7b", columns
J, K and L (rows 99-158; headers "Normal", "Y3937" and "Y4027" under "CAFP74 fluorescence
itensity"), transcribed to figure_s7b.csv.

The recipe is three consecutive calls of NumPy's legacy normal generator after one seeding:

    np.random.seed(42)
    J = np.random.normal(60, 15, 60)     # Normal
    K = np.random.normal(20, 10, 60)     # Y3937
    L = np.random.normal(25, 10, 60)     # Y4027

A published cell counts as reproduced when it equals the generated value at the precision printed
in the workbook (5 decimals, so within 5e-6). Three cells of column K differ from the stream and
are not claimed; they are listed and written to compare.csv like the others.

Run:  python replay.py      (needs only numpy; exits non-zero if any claimed cell fails)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
TOL = 5e-6 + 1e-9          # half the 5-decimal printing step
SET_ASIDE = {"K113", "K118", "K149"}   # cells of column K that differ from the stream (see README)

# --- the generating recipe ---------------------------------------------------------------
np.random.seed(42)
GENERATED = {
    "J": np.random.normal(60, 15, 60),   # stream positions   0-59
    "K": np.random.normal(20, 10, 60),   # stream positions  60-119
    "L": np.random.normal(25, 10, 60),   # stream positions 120-179
}
COLUMNS = {   # sheet column -> (CSV header, short name used in compare.csv)
    "J": ("CAFP74 fluorescence itensity | Normal", "CAFP74_Normal"),
    "K": ("CAFP74 fluorescence itensity | Y3937", "CAFP74_Y3937"),
    "L": ("CAFP74 fluorescence itensity | Y4027", "CAFP74_Y4027"),
}

# --- compare with the published values ---------------------------------------------------
rows = list(csv.DictReader(open(HERE / "figure_s7b.csv", encoding="utf-8")))
rows = [r for r in rows if r["sheet_row"]]
assert [int(r["sheet_row"]) for r in rows] == list(range(99, 159)), "expected sheet rows 99-158"

out, claimed, reproduced, set_aside, worst = [], 0, 0, [], 0.0
for i, r in enumerate(rows):
    rec = {"sheet_row": r["sheet_row"], "draw_index_in_column": i}
    for col, (header, short) in COLUMNS.items():
        pub, gen = float(r[header]), float(GENERATED[col][i])
        d = pub - gen
        rec[f"{short}_published"] = r[header]
        rec[f"{short}_generated"] = repr(gen)
        rec[f"{short}_diff"] = "0" if d == 0 else f"{d:.2e}"
        if abs(d) <= TOL:
            claimed += 1
            reproduced += 1
            worst = max(worst, abs(d))
        else:
            set_aside.append((f"{col}{r['sheet_row']}", pub, gen))
    out.append(rec)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

total = 3 * len(rows)
for col in "JKL":
    n = sum(abs(float(r[COLUMNS[col][0]]) - GENERATED[col][i]) <= TOL for i, r in enumerate(rows))
    print(f"column {col} ({COLUMNS[col][0].split('| ')[1]}): {n} of {len(rows)} cells reproduced")
print(f"largest difference among reproduced cells: {worst:.2e}")
for cell, pub, gen in set_aside:
    print(f"set aside (not claimed): {cell} published {pub}, generated {gen:.5f}")
print(f"{reproduced} of {claimed} claimed cells reproduced "
      f"({total} values in the three columns; {len(set_aside)} set aside)")
ok = reproduced == claimed > 0 and {c for c, _, _ in set_aside} == SET_ASIDE
sys.exit(0 if ok else 1)
