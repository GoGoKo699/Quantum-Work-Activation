# Numerical verification

`ergotropy.py` evaluates the full unitary ergotropy of the known product state

```math
\rho_\delta=\frac{\exp[-\beta\,\mathrm{diag}(0,1,\alpha)+\delta\,\mathrm{diag}(0,0,1)]}{Z_\delta}.
```
It solves the spectral rearrangement problem. It does not evaluate only the particular swaps used in an achievability proof.

## Calibrated controllers

Use Python 3.11 or later with only the standard library.

```bash
python verification/calibrated_work.py
```

The script checks the following parts of the proofs.

* [Cycle work](../science/directed_cycles.md). For 18 cases it sums actual energy drops weighted by probabilities relative to the first string, using 65-digit decimal arithmetic. Integer steps with $`q=10^8`$ give a local example close to the two limiting slopes. Agreement with the exact cycle formula is tested to absolute tolerance $`10^{-50}`$. For $`m=80`$ and $`c=\pm1`$ the rescaled cycle work is about 0.95 and disjoint exchanges on those same strings give about −3. The rescaling divides by $`m(\delta q)^2`$ after factoring out the first string probability. These are local coefficients, **not** fractions of an entire block's benchmark. The finite-step comparison tolerance is $`3\times10^{-6}`$.
* [Path allocation](../science/directed_cycles.md#2-pairing-bands-and-fitting-paths). Independent assignment from each point agrees with forward construction of 3,150 disjoint whole paths in a bounded integer grid.
* [Likelihood extension](../science/converses.md#4-irrational-spectra-and-calibration). At the golden ratio, $`n=48`$ and $`\delta=0.01`$, the central fit and the order of the comparison observable hold over all 1,225 types to tolerance $`10^{-12}`$.
* [Large-block exchanges](../science/typical_transport.md). At three rounded mean types the ratio of integer multiplicities is checked by exact cancelled factorial products. Nominal parameters and reported logarithms use floating point.

Successful execution ends with `Calibrated work checks passed.` These tests cover selected components. Uniform coverage of typical probability and the limiting block laws rely on the analytic arguments.

## Reproduce

Python 3.11 or later and NumPy are sufficient for the numerical calculation. The recorded run used Python 3.12.14 and NumPy 2.3.5. The optional figure also needs Matplotlib.

```bash
python verification/ergotropy.py all --output-dir verification/data
python verification/plot_results.py
```

These commands assume the current directory contains `verification/`. Each completed scaling case is checkpointed to JSON. The CSV is written when the suite finishes. To run one case:

```bash
python verification/ergotropy.py case --alpha 2 --beta 1 --delta 0.05 --n 1280
python verification/ergotropy.py case --alpha golden --beta 1 --delta 0.0052987467305589 --n 338
```

Input decimals and fractions are interpreted as exact rational numbers. The string `golden` denotes the algebraic number $`(1+\sqrt5)/2`$, rather than its floating-point approximation.

## What is exact

There are $`(n+1)(n+2)/2`$ occupation types. Their multinomial multiplicities are arbitrary-precision integers, computed by recurrences and checked to sum exactly to $`3^n`$. The algorithm transports integer numbers of eigenvalues between sorted type blocks; splitting a multiplicity block involves no approximation of its integer size.

For rational $`\alpha,\beta,\delta`$, both energy and probability ranks use integer keys. For the golden spectrum, floating-point sorting proposes an order, after which **every adjacent pair is checked using the exact sign of an integer expression $`a+b\sqrt5`$**. An incorrect order raises an error. Exact probability ties are resolved in energy order and do not create spurious work at a passivity boundary.

## What is numerical

Probability masses use normalized binomial recurrences centered at their modes, evaluated in NumPy's `longdouble` type. This avoids factorial overflow and exponentiating differences between large logarithms. Energy differences for the golden spectrum use rationalization when direct subtraction would lose precision. Signed transported work is accumulated with `math.fsum`. The equal-entropy Gibbs normalization is calculated with 70 decimal digits using Python's standard-library `Decimal` module.

The final energy and work values are numerical approximations, not rigorous interval enclosures. The `diagnostic_absolute_tolerance` field is a conservative consistency threshold, not a proved error bar. The brute-force checks and the probability/energy diagnostics quantify the observed accuracy. Platforms on which `longdouble` equals `double` may have somewhat different rounding errors; its machine epsilon is recorded in the JSON metadata.

The run includes a case at $`n=1280`$, with 821,121 types. Although the number of types is quadratic, their integer multiplicities have up to order $`n`$ bits. Consequently the exact-count representation can require order $`n^3`$ bits of storage; this implementation makes no near-linear memory claim.

## Files

- `data/checks.json`: 28 definition-level, thermal, and activation-boundary checks.
- `data/scaling.json` and `data/scaling.csv`: the 16 selected scaling and detuning cases, including parameters and diagnostics.
- `report.md`: the results, their interpretation, and the limits of the numerical evidence.
- `plot_results.py`: reproduces `figures/work_scaling.png` and `figures/work_scaling.pdf` from the saved JSON.

The data support finite-size consistency checks. They do not prove a limiting exponent, eliminate logarithmic gaps, or establish a universal crossover curve.

## Entropy comparison and two-copy checks

Run the independent standard-library suite from the repository root:

```bash
python verification/verify_comparison.py --output verification/comparison_results.json
```

It explicitly enumerates all microstates for blocks of at most eight copies, sorts energies and log-population keys with exact rational arithmetic, and evaluates probabilities and equal-entropy Gibbs benchmarks with 80-digit decimal arithmetic. The recorded output contains 18 sandwich checks (12 with positive harmonic work), 12 actual/effective benchmark calculations, and 18 comparisons with the exact two-copy formula. All sandwich and formula assertions pass. The maximum observed two-copy formula difference is approximately $`3.80\times10^{-80}`$.

The sandwich checks compare the **same matched input** under the harmonic and actual energy objectives. The benchmark checks retain each Hamiltonian's own equal-entropy Gibbs reference. The two-copy checks include both the retained order-$`\delta`$ counterexample and the separately proved order-$`\delta^{3/2}`$ path. They test numerical consistency of the [entropy-comparison account](../science/matched_detuning.md); they are not interval certificates, asymptotic proofs or evidence for a full crossover law.
