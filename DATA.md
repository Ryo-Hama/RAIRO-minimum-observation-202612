# Numerical files

All files in reference/ are comma-delimited with headers, one observation per row. grid.csv.gz is a gzip-compressed CSV. There are no externally sourced measurements. Workloads are integers with 0 ≤ a < b ≤ H unless a tie check is explicitly indicated. The dispatcher sends r of m unit jobs to server B and the rest to A. R bounds excess total completion time over the best split for the given state. H is the inclusive maximum workload. A bit count is the ceiling of the binary logarithm of the number of symbols per server. Equal-width results use translated coordinates and reserved ends.

| File | Interpretation |
|---|---|
| grid.csv.gz | One row per nonconstant (m,H,R) for m=1…60, H=1…120, R=0…40. Omitted triples inside this box have optimal=equal=1 and both bit counts zero. optimal and equal are symbol counts. bits_opt and bits_equal are the corresponding field widths. |
| branches.csv | Rows by branch of the capacity formula. N counts nonconstant triples, same counts equal alphabets, symbol_only counts smaller alphabets with equal field width, bit_saved counts smaller field widths. pct_symbols combines both savings categories. Percentages use row N. |
| bits.csv | Same columns grouped by optimal bit width. |
| symbol_gaps.csv | Histogram of delta = equal minus optimal over nonconstant triples. |
| windows.csv | At b bits, H_eq and H_opt are inclusive limits. first_H through last_H_clipped is the savings range intersected with H ≤ 120. |
| sensitivity.csv | Seven grid bounds. active excludes order-only cases. symbol_saving includes bit_saving. Percentages use active as denominator. |
| inverse.csv | For each m,H and b=1…6, the least tolerances for separate and aligned thresholds, plus R_eq minus R_opt. The scan is not capped at 40. |
| inverse_summary.csv | Counts of positive differences and the largest gap by width with one maximizing pair. |
| cells.csv | A and B are report indices for each scheme. n counts states. min_gap and max_gap bound b−a. loss_i is the worst excess for split i within that cell. r is a minimizing split and worst is its loss. |
| audit.csv | Fixed-side symbol cap and smallest opposing cap in a bounded unequal-limit check. Compare min_other with predicted. |
| examples_12_3.csv | Direct tests at report caps i,j. feasible is 1 for feasible, 0 otherwise. |
| coordinates.csv | The eight Figure 4 cases and 82 Figure 5 cases, with m,H,R, symbol counts and bit widths. Figure 4 displays only optimal. |
| limits.csv | Table 6. k is the number of residual symbols per server after reserving an end symbol. |

D = floor(sqrt(4R+3)), T = max(0,floor((m−D)/2)), q is the first H requiring extra information, C = H−q+1 for active cases, and W is the maximum common residual interval width. The branch tags zero, short1 through short4, odd, even0, even1 and even2 follow Table 9 in order. The last tag includes all even-D long cases with eta at least two. In grid and inverse files b denotes bits only when used as a column heading for a field width.

The summary files are computed from the model. Checks by direct enumeration are restricted to the ranges in the source and the article. In particular the full grid is not an exhaustive search over arbitrary encoders.
