# Reproduction code and numerical results for batch allocation to two servers with known workload order

Ryo Hamamoto · Version 1.0.0 · [ORCID](https://orcid.org/0000-0002-1430-3470)

This archive accompanies *How Much More Information Is Needed for Batch Allocation to Two Servers with Known Workload Order?* It computes the number of report symbols required per server to bound the worst-case increase in total completion time. It also checks small instances directly and compares the optimal design with aligned equal-width reporting.

## Obtain the software

Use the source archive of release v1.0.0 or check out the reproduction-v1 branch. The default branch is not the reproducibility package. Check file integrity with `shasum -a 256 -c SHA256SUMS` from the extracted directory.

## Run from this directory

The numerical workflow uses only the Python standard library (Python 3.10 or newer, tested with 3.12.16). No network access or external dataset is needed. Keep assertions enabled. Each invocation requires a fresh output directory.

    python3 run.py --quick --out quick
    python3 run.py --jobs 3 --out full

The quick run builds the base and sensitivity grids, fixed-width results and selected examples. The full run additionally enumerates partitions and checks constructions. Use fewer workers to reduce concurrent memory use. Each script records its own log. A failed assertion, missing table or mismatched reference file stops the run. The comparison decompresses gzip and normalizes line endings. Logs and image bytes are excluded from the comparison.

## Optional figures

Install Matplotlib (tested with 3.10.8) for Figures 2–5. Figure 1 additionally uses the Inkscape command line (tested with 1.4) and Noto Sans CJK JP. The two switches can be used independently.

    python3 -m pip install matplotlib==3.10.8
    python3 run.py --quick --plots --system --out illustrated

Figure 1 is a schematic. Figures 2 and 3 illustrate fixed proof examples. Figure 4 plots eight values checked against the formula. Figure 5 evaluates the formula at 82 workload bounds. The runner names PDFs by article figure number. Font and renderer versions can affect appearance.

## Check the results

- Table 6 and Figures 4–5 use limits.csv and coordinates.csv. At m=14 and R=4, the savings windows in Figure 5 are H=21–22, 37–42 and 69–82.
- Table 7 uses inverse_summary.csv. Each of six widths covers 7,200 pairs. The largest two-bit gap in the minimum loss budget is 10.
- Table 8 uses audit8.log (252 nonconstant triples, 15,872 minus 7,152 = 8,720 interval tests, 2,968,064 restored states) and stress8.log (3 × 3,600 ordered pairs of residual limits). These units overlap. Do not sum the rows. coverage.log counts repeated patterns separately from triples.
- Tables 9–10 use branches.csv and sensitivity.csv. Of 295,200 triples, 80,136 need only the order. Among the remaining 215,064, separate thresholds save symbols in 46,061 and bits in 10,673. These are deterministic grid frequencies.
- Observation 3 uses cells.csv and ties.log. The losses for high bits, aligned and separate thresholds are 12, 6, 4 under strict order and 12, 9, 4 when ties are admitted with fixed thresholds.
- Tables 1–5 describe notation, formulas and proof constructions. They are not generated experiment tables. stress8.py checks weight inequalities. Finite checks do not establish the general theorems.

## Code map

src/aligned/model.py implements the capacity formulas. compare.py inverts them and sweeps the grids. audit.py cross-checks a second implementation across all triples. validate.py, classes.py and stress.py provide additional finite checks, including deliberately infeasible variants. fields.py and ties.py replay fixed reports. asymmetric.py checks selected unequal caps. limits.py generates figure coordinates and limits. system.py, figures.py and plot.py draw the figures.

src/checks/closed_12_2_6.py constructs report maps using the two verify modules. audit8.py checks the original objective and interval feasibility. stress8.py checks capacity witnesses and unequal limits. Its historical T15 calculation corresponds to Theorem 2 of the article. check_examples_12_3.py tests selected caps directly. Use run.py to supply the correct module paths and working directories.

See DATA.md for the schema. Cite the version-specific Zenodo record. Python code is MIT licensed. Numerical tables and standalone documentation are CC BY 4.0. See LICENSE.md for scope. ChatGPT assisted with code, computational checks and documentation. Claude assisted with proof checks and manuscript review.
