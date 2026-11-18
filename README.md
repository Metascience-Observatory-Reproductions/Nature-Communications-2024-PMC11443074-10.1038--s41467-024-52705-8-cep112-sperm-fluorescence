# Reproducing data in "CEP112 coordinates translational regulation of essential fertility genes during spermiogenesis through phase separation in humans and mice" with a random number generator

**Summary**

- **177 of 180 cells** in the three CFAP74 columns of Supplementary Fig. S7b (rows 99-158 of sheet "Figure S7" in the Source Data file) equal the output of NumPy's legacy generator after `np.random.seed(42)`, to the 5 decimals the workbook stores.
- The recipe is three consecutive normal draws of 60: mean 60 / SD 15 ("Normal"), mean 20 / SD 10 ("Y3937") and mean 25 / SD 10 ("Y4027"), stream positions 0-179 in order.
- The figure legend presents these as immunofluorescence "quantification of fluorescence intensity" in spermatozoa from a control donor and patients; the paper does not say the values were simulated.
- The 3 cells of the Y3937 column that do not equal the stream are exactly the 3 draws below 1: one is the draw with its sign dropped, two are the draw plus 1.
- The other 12 columns of Supplementary Fig. S7 are not reproduced by any indexed generator.

## Paper

Zhang X., Huang G., Jiang T., Meng L., Li T., Zhang G., Wu N., Chen X., Zhao B., Li N., Wu S., Guo J., Zheng R., Ji Z., Xu Z., Wang Z., Deng D., Tan Y., Xu W. "CEP112 coordinates translational regulation of essential fertility genes during spermiogenesis through phase separation in humans and mice." *Nature Communications* 2024; 15: 8465. [doi:10.1038/s41467-024-52705-8](https://doi.org/10.1038/s41467-024-52705-8) · [Europe PMC](https://europepmc.org/article/PMC/PMC11443074).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The Source Data file (`41467_2024_52705_MOESM11_ESM.xlsx`), sheet `Figure S7`, holds the points plotted in Supplementary Fig. S7. Panel S7a (rows 5-94) lists "fluorescence itensity" of FSIP2, CAFP61 and CAFP74 for Cep112+/+ and Cep112-/- mouse spermatozoa. Panel S7b (rows 99-158) lists the same three proteins for a "Normal" control and two patient columns. `figure_s7a.csv` and `figure_s7b.csv` transcribe the two panels with the workbook's own headers and row numbers.

What the paper says about them:

- Results: "Immunofluorescence staining corroborated lower expression levels of these proteins in spermatozoa from both infertile patients with CEP112 variants and Cep112−/− mice" (Supplementary Fig. S7a, b).
- Supplementary Information (MOESM1, p. 14), Fig. S7 legend: "Right panels show quantification of fluorescence intensity for each protein. n = 90 spermatozoa for each genotype from 3 independent mice." for panel a, and for panel b "human spermatozoa from a control donor and two individuals (Y3937 and Y9438) harboring biallelic CEP112 mutations ... n = 60 spermatozoa for each group."
- Data availability: "All other data supporting the findings of this study are available within the article and its Supplementary Information files. Source data are provided with this paper."
- The Methods section "Immunofluorescence staining" describes the staining and the microscopes (SIM, confocal) but, does not appear to say how fluorescence intensity was measured. No sentence of the article says the S7 values are simulated, random or illustrative; its words "simulation" and "random" refer to molecular dynamics and to the random bases of a sequencing barcode.

## Finding

```python
import numpy as np
np.random.seed(42)
normal = np.random.normal(60, 15, 60)   # CAFP74, "Normal",  J99:J158
y3937  = np.random.normal(20, 10, 60)   # CAFP74, "Y3937",   K99:K158
y4027  = np.random.normal(25, 10, 60)   # CAFP74, "Y4027",   L99:L158
```

- Each column is a normal draw with a round mean and SD, in column order: the three columns are consecutive blocks of one stream (positions 0-59, 60-119, 120-179).
- Reproduced at the printed precision (largest difference 4.97 x 10^-6): "Normal" 60 of 60, "Y3937" 57 of 60, "Y4027" 60 of 60 cells.
- The 3 cells that differ are K113, K118 and K149; see "Y3937: three cells that differ" below.
- Nothing in the article says the values were simulated.
- The workbook screen found no other match among its 556 sequences (`screen/workbook_run_meta.json`), and the other 12 columns of Fig. S7 give none (`screen/`).

Run `python replay.py` (NumPy only). It writes `compare.csv` and exits non-zero if a claimed cell fails or the set of unclaimed cells changes. Its last line:

    177 of 177 claimed cells reproduced (180 values in the three columns; 3 set aside)

### Published vs generated values

Rows of `compare.csv`, generated values rounded to the 5 decimals printed. Rows 113, 118 and 149 (bold) are the three cells that differ.

<table>
<thead>
<tr><th rowspan="2">sheet row</th><th colspan="2">Normal (J, draws 0-59, <code>60 + 15 z</code>)</th><th colspan="2">Y3937 (K, draws 60-119, <code>20 + 10 z</code>)</th><th colspan="2">Y4027 (L, draws 120-179, <code>25 + 10 z</code>)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
</thead>
<tbody>
<tr><td>99</td><td>67.45071</td><td>67.45071</td><td>15.20826</td><td>15.20826</td><td>32.91032</td><td>32.91032</td></tr>
<tr><td>100</td><td>57.92604</td><td>57.92604</td><td>18.14341</td><td>18.14341</td><td>15.90613</td><td>15.90613</td></tr>
<tr><td>101</td><td>69.71533</td><td>69.71533</td><td>8.93665</td><td>8.93665</td><td>39.02794</td><td>39.02794</td></tr>
<tr><td>113</td><td>34.12623</td><td>34.12623</td><td><b>6.19745</b></td><td><b>-6.19745</b></td><td>15.80576</td><td>15.80576</td></tr>
<tr><td>118</td><td>38.81544</td><td>38.81544</td><td><b>1.12431</b></td><td><b>0.12431</b></td><td>12.69136</td><td>12.69136</td></tr>
<tr><td>149</td><td>64.86126</td><td>64.86126</td><td><b>1.81229</b></td><td><b>0.81229</b></td><td>16.10486</td><td>16.10486</td></tr>
<tr><td>158</td><td>74.63318</td><td>74.63318</td><td>27.51933</td><td>27.51933</td><td>52.20169</td><td>52.20169</td></tr>
</tbody>
</table>

`compare.csv` has all 60 rows with the exact generated values and the differences.

### Y3937: three cells that differ

K113, K118 and K149 are the only three draws of that block below 1 (the next lowest is 5.36485). K113 is the draw with its sign removed (-6.19745 published as 6.19745); K118 and K149 are the draw plus 1 (0.12431 as 1.12431, 0.81229 as 1.81229). `python checks.py` prints the check. A rule such as "keep intensities positive" would fit but is a guess; these cells are not counted as reproduced.

## Supporting observations (`python checks.py`, needs scipy)

1. **The set-aside cells follow a pattern.** See above: all three are the lowest draws, and every other draw of the column is at least 5.36.
2. **Summaries match the recipe.** Published means and SDs are 57.68 / 13.63, 20.20 / 8.90 and 25.92 / 9.96, against recipe means 60, 20, 25 and SDs 15, 10, 10.
3. **Sizes match the legend, one header does not.** Panel a has 90 rows per genotype and panel b 60 per group, as the legend says. The legend names the patients Y3937 and Y9438; the CFAP74 patient column in the workbook is headed Y4027, while the FSIP2 and CFAP61 columns say Y9438. "Y4027" does not occur in the article XML or in MOESM1.
4. **The published tests do not depend on the matched columns.** The figure prints p < 0.0001 for each comparison. Student's t tests recomputed from the source data give p between 3.8 x 10^-28 and 4.9 x 10^-68 for all 9 comparisons.
5. **Panel a, other columns.** In FSIP2 the Cep112-/- value equals the Cep112+/+ value of the same row minus a whole number, to within 0.01, in 87 of 90 rows (about 2% would by chance); in CAFP61 and CAFP74 it holds in 22 and 28 of 90. None of the 36 column pairs in panel b shows it.
6. **Repeated values.** Four values occur twice in the 1,080 values of Fig. S7, all in the CAFP74 Cep112+/+ column of panel a (62.10934, 67.65391, 73.34629, 78.32164); about 0.06 repeats would be expected for independent 5-decimal values.

## Not explained

- **The other 12 columns of Fig. S7** (panel a: six; panel b: FSIP2 and CFAP61, six). `rngdetect screen --deep` on `figure_s7a.csv` and `figure_s7b.csv` (`screen/`) found no generator and seed for them. Observation 5 says some are related to each other by whole-number offsets; that is not a generator match.
- **Stream positions 180 onward.** No other column of the workbook continues the stream.
- **Why K113, K118 and K149 differ**, and whether the column was edited after drawing.
- **Why the CFAP74 patient column is headed Y4027** rather than Y9438.
- **What the values are.** A placeholder that was not replaced, or a stand-in for unavailable measurements, would fit a reproduced column; neither is established.

## Open checks

- Whether the points plotted in the printed Fig. S7b (CFAP74 panel: control, Y3937, Y9438) are these 180 cells. The panel layout and n match; the points were not digitised.
- Whether an earlier version of the work (thesis, preprint) holds these measurements. None was searched for.
- Whether the raw microscopy images and measurement files exist; none is deposited.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match. It does not establish how or why the values entered the source data and the paper.

## Technical notes

- `np.random.normal(loc, scale, size)` in the legacy generator is `loc + scale * z` with `z` from the polar method; `size` of 60 is even, so three calls in a row equal slices 0-59, 60-119 and 120-179 of one `standard_normal(180)` stream.
- The generator is `numpy_legacy:normal:even`, seed 42, with no words consumed first.
- In the generator-details table below, the screen labels blocks by the nearest header: F1B1 is column J ("Normal"), F1B2 is column L ("Y4027"), and F1B3-F1B5 are column K ("Y3937", labelled 'Cep112-/-' after the header of the same column in panel a): F1B4 is K99-K112, F1B3 is K114-K148 and F1B5 is K150-K158. The screen left K118 out of its fit, and K113 and K149 between the blocks, which are the three cells set aside above.
- The screen's published-cell tolerance is half the printed step, 5 x 10^-6.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper
presents as data or results exactly from a standard random-number generator with a
well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
authors probably used that language), so you do not need to trust any detection tool: run
them and compare the output with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does
not reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is
still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41467_2024_52705_MOESM11_ESM.xlsx [Figure S7], column 'CAFP74 fluorescence itensity' | `np.random.seed(42)`, then `np.random.normal(60, 15, 60)` | — | 0–59 | 60 of 60 |
| F1B2 | 41467_2024_52705_MOESM11_ESM.xlsx [Figure S7], column 'Y4027' | `np.random.seed(42)`, then `np.random.normal(25, 10, 180)` | — | 120–179 | 60 of 60 |
| F1B3 | 41467_2024_52705_MOESM11_ESM.xlsx [Figure S7], column 'Cep112-/-' | `np.random.seed(42)`, then `np.random.normal(20, 10, 110)` | — | 75–109 | 34 of 34 |
| F1B4 | 41467_2024_52705_MOESM11_ESM.xlsx [Figure S7], column 'Cep112-/-' | `np.random.seed(42)`, then `np.random.normal(20, 10, 74)` | — | 60–73 | 14 of 14 |
| F1B5 | 41467_2024_52705_MOESM11_ESM.xlsx [Figure S7], column 'Cep112-/-' | `np.random.seed(42)`, then `np.random.normal(20, 10, 120)` | — | 111–119 | 9 of 9 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | the paper, the values, the generating recipe, checks, what is not explained, status |
| `figure_s7a.csv`, `figure_s7b.csv` | the Source Data of Supplementary Fig. S7a and S7b, transcribed with the workbook's headers and row numbers |
| `replay.py` | regenerates the three CFAP74 columns with NumPy and compares every cell; writes `compare.csv`; exits non-zero on a mismatch of a claimed cell |
| `compare.csv` | published, generated and difference for the 180 cells (rows 99-158, columns J, K, L) |
| `checks.py` | the checks listed above (numpy and scipy) |
| `screen/` | saved `rngdetect screen` output for the two CSVs, and the run record of the whole-workbook screen |
| `requirements.txt` | `numpy`, `scipy` |
| `sources/` | not committed: the Source Data workbook, the Supplementary Information PDF, the article PDF and XML |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Acknowledgements). "This work was supported partly by the National Key R&D Program of China (2022YFC2702603 to W.X.), National Natural Science Foundation of China (82371624 to W.X.)."
