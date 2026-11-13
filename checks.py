"""Checks on Supplementary Fig. S7 of PMC11443074 that need no random-number generator, plus the
bookkeeping of what the seed-42 recipe does and does not explain.

1. The three cells of column K (Y3937) that differ from the stream.
2. Summaries of the three generated columns against the recipe's parameters.
3. Group sizes and headers against the legend of Supplementary Fig. S7.
4. The published tests (all "p < 0.0001" in the figure) recomputed from the source data.
5. Columns the recipe does not explain: same-row differences between genotypes (panel a) and
   repeated values.

Run:  python checks.py      (numpy and scipy; replay.py must have been run first for check 1)
"""

import csv
from collections import defaultdict
from itertools import combinations
from pathlib import Path

import numpy as np
from scipy.stats import ttest_ind

HERE = Path(__file__).resolve().parent


def load(name):
    rows = list(csv.DictReader(open(HERE / name, encoding="utf-8")))
    cols = {k: np.array([float(r[k]) for r in rows]) for k in rows[0] if k != "sheet_row"}
    return [int(r["sheet_row"]) for r in rows], cols


rows_a, A = load("figure_s7a.csv")
rows_b, B = load("figure_s7b.csv")
names_b = list(B)
J, K, L = (B[n] for n in names_b[6:9])

# the stream: seed 42, legacy normal, positions 0-179
z = np.random.RandomState(42).standard_normal(180)
gen = {"J": 60 + 15 * z[0:60], "K": 20 + 10 * z[60:120], "L": 25 + 10 * z[120:180]}

print("1. The cells of column K (Y3937) that differ from the stream")
diff = K - gen["K"]
off = [i for i in range(60) if abs(diff[i]) > 6e-6]
for i in off:
    g, p = gen["K"][i], K[i]
    rel = "equals |generated|" if abs(p - abs(g)) < 6e-6 else f"equals generated + 1" if abs(p - (g + 1)) < 6e-6 else "unrelated"
    print(f"   K{rows_b[i]}: published {p:.5f}, generated {g:.5f}; the published value {rel}")
others = np.delete(gen["K"], off)
print(f"   These are the only {int((gen['K'] < 1).sum())} draws of column K below 1; the lowest remaining draw is {others.min():.5f}.")
print(f"   No draw of column J or L is below 1 (lowest: J {gen['J'].min():.2f}, L {gen['L'].min():.2f}).")
print(f"   Reproduced at 5 decimals: J {int((abs(J - gen['J']) < 6e-6).sum())}/60, K {int((abs(diff) < 6e-6).sum())}/60, "
      f"L {int((abs(L - gen['L']) < 6e-6).sum())}/60.")

print("\n2. Summaries of the published columns (n = 60 each)")
for (col, g), (a, b), pub in zip(gen.items(), ((60, 15), (20, 10), (25, 10)), (J, K, L)):
    print(f"   {col}: published mean {pub.mean():6.2f}, SD {pub.std(ddof=1):5.2f}; recipe mean {a}, SD {b}; "
          f"min {pub.min():.2f}, max {pub.max():.2f}")

print("\n3. Group sizes and headers")
print(f"   panel a: {len(rows_a)} rows per genotype (legend: n = 90 spermatozoa for each genotype)")
print(f"   panel b: {len(rows_b)} rows per group (legend: n = 60 spermatozoa for each group)")
print("   panel b headers, 'Normal' / patient columns: " + ", ".join(sorted({n.split('| ')[1] for n in names_b})))
print("   The legend names the patients Y3937 and Y9438; the CFAP74 patient column in the workbook is headed Y4027.")

print("\n4. The published tests (the figure prints p < 0.0001 for every comparison), recomputed")
print("   Student's t test, two-sided, equal variances (Methods: 'unpaired, parametric, two-tailed Student's t test')")
pvals = []
for i in (1, 3, 5):
    names = list(A)
    x, y = A[names[i - 1]], A[names[i]]
    t = ttest_ind(x, y)
    pvals.append(t.pvalue)
    print(f"   a {names[i - 1].split(' ')[0]:6s} +/+ vs -/-: t = {t.statistic:6.2f}, p = {t.pvalue:.1e}")
for prot in ("FSIP2", "CAFP61", "CAFP74"):
    cols = [n for n in names_b if n.startswith(prot)]
    for c1, c2 in ((0, 1), (0, 2)):
        t = ttest_ind(B[cols[c1]], B[cols[c2]])
        pvals.append(t.pvalue)
        print(f"   b {prot:6s} {cols[c1].split('| ')[1]:6s} vs {cols[c2].split('| ')[1]:5s}: t = {t.statistic:6.2f}, p = {t.pvalue:.1e}")
print(f"   {sum(p < 1e-4 for p in pvals)} of {len(pvals)} comparisons give p < 0.0001.")

print("\n5. Columns the recipe does not explain")
names_a = list(A)
print("   Panel a: share of rows in which the Cep112-/- value equals the Cep112+/+ value of the same row")
print("   minus a whole number, to within 0.01 (about 2% of rows would do so by chance):")
for i in (0, 2, 4):
    d = A[names_a[i]] - A[names_a[i + 1]]
    n = int((np.abs(d - np.round(d)) < 0.01).sum())
    print(f"   {names_a[i].split(' ')[0]:6s}: {n} of {len(d)} rows")
bad = []
for (n1, x), (n2, y) in combinations(B.items(), 2):
    d = x - y
    if int((np.abs(d - np.round(d)) < 0.01).sum()) > 0.08 * len(d) + 2:
        bad.append((n1, n2))
print(f"   Panel b: {len(bad)} of {len(list(combinations(B, 2)))} column pairs show this pattern (more than 8% of rows + 2).")
where = defaultdict(list)
for sheet, rows, cols in (("S7a", rows_a, A), ("S7b", rows_b, B)):
    letters = {"S7a": "AB FG JK", "S7b": "BCD FGH JKL"}[sheet].replace(" ", "")
    for letter, (n, v) in zip(letters, cols.items()):
        for r, val in zip(rows, v):
            where[f"{val:.5f}"].append(f"{sheet} {letter}{r}")
dups = {v: c for v, c in where.items() if len(c) > 1}
print(f"   Values that occur more than once among the {sum(len(c) for c in where.values())} values of Fig. S7: {len(dups)}")
for v, c in sorted(dups.items(), key=lambda kv: float(kv[0])):
    print(f"   {v}: {', '.join(c)}")
n_all = sum(len(c) for c in where.values())
print(f"   Rough expectation for independent 5-decimal values spread over about 100 units: "
      f"{n_all * (n_all - 1) / 2 * 1e-5 / 100:.2f} repeated values among this many.")
