# Tables D.1 and D.2: every point and interval accounted for

Intensity grid: mu in [0, 40.0] with 8001 points. R grid: [0.1, 0.3, 0.5, 0.7, 0.8].

## Panel A. Points (Proposition 3(b))

| Distribution | Points | Valid | Excl.: owner nonconcave | Excl.: planner nonconcave | Excl.: corner | Over-release share | Ties | Criterion agrees |
|---|---|---|---|---|---|---|---|---|
| Uniform [0,40] | 2700 | 1463 | 60 | 103 | 1074 | 0.33 | 6 | 1463 of 1463 |
| Exponential | 2700 | 1300 | 260 | 282 | 858 | 0.30 | 0 | 1300 of 1300 |
| Gamma, shape 3 | 2700 | 1221 | 144 | 171 | 1164 | 0.28 | 0 | 1221 of 1221 |
| Lognormal, s = 0.5 | 2700 | 1095 | 269 | 299 | 1037 | 0.29 | 7 | 1095 of 1095 |
| Lognormal, s = 1.0 | 2700 | 1098 | 280 | 321 | 1001 | 0.23 | 0 | 1098 of 1098 |
| Pareto, tail index 2.5 | 2700 | 456 | 1354 | 543 | 347 | 0.31 | 27 | 456 of 456 |

## Panel B. R-intervals (Proposition 4(a))

| Distribution | Intervals | Excl.: an endpoint invalid | Valid | d mu_V/dR > 0 | Zero | of which degenerate | Negative |
|---|---|---|---|---|---|---|---|
| Uniform [0,40] | 2160 | 1003 | 1157 | 1157 | 0 | 0 | 0 |
| Exponential | 2160 | 1160 | 1000 | 1000 | 0 | 0 | 0 |
| Gamma, shape 3 | 2160 | 1200 | 960 | 960 | 0 | 0 | 0 |
| Lognormal, s = 0.5 | 2160 | 1323 | 837 | 800 | 37 | 37 | 0 |
| Lognormal, s = 1.0 | 2160 | 1323 | 837 | 837 | 0 | 0 | 0 |
| Pareto, tail index 2.5 | 2160 | 1839 | 321 | 5 | 316 | 316 | 0 |

Identities that hold in every row: Valid = Positive + Zero + Negative; Intervals = Valid + Excluded; Points = Valid + Excluded.
