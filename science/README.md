# Scientific guide

How large a block of nearly thermal qutrits must a single controller process to extract, for example, 99% of their available average work? The [model and theorem](model.md#4-one-controller-for-the-whole-window) allow any fixed target below one and any fixed uncertainty in units of $`\delta/\beta`$. One unknown upper level is common to the whole block. Each input is matched to the actual Hamiltonian.

## Proof route

1. The [equal-entropy expansion](thermodynamic_scale.md) gives a quadratic benchmark. [First activation](activation.md) explains why one rare inversion is insufficient.
2. The [single-band construction](achievability.md) provides exact occupation matching, a local Gaussian estimate, a one-third example and a Farey interval lemma. These are the ingredients needed to work at smaller blocks for irrational spectra.
3. The [all-unitary lower bounds](converses.md) treat fixed lattices and Diophantine calibration windows. The latter use a Lipschitz correction on central occupations. The fixed-lattice argument is credited to [Collective-Work-Thresholds](https://github.com/GoGoKo699/Collective-Work-Thresholds).
4. The [large-block construction](typical_transport.md) gives order $`\delta^{-2}`$ copies for every nominal spectrum, using only disjoint exchanges. Its placement of strings avoids both collisions and excessive reverse probability.
5. For smaller blocks a [two-endpoint upper bound](symmetric_transitions.md) identifies the fundamental cost of symmetry. At scaled radius $`C\ge1/2`$ symmetric transition probabilities prevent any positive limiting guaranteed fraction.
6. [Directed cycles](directed_cycles.md) remove this obstruction. A single permutation reaches any fixed fraction below one on $`\delta^{-1+o(1)}`$ copies for nominal irrationality exponent two, and on order $`\delta^{-1}`$ copies under bad approximability.

## Interpreting the bounds

The [calibration examples](calibration.md) include an explicit narrow-window protocol, and a two-copy resonance close to a harmonic spectrum. The [matched-detuning comparison](matched_detuning.md) shows why order-$`\delta^{3/2}`$ detuning can behave differently. The [physical interpretation](interpretation.md) separates achievable mean fractions from absolute output, fluctuations and reliable work.

The [related work](../references/RELATED_WORK.md) identifies imported results. The [verification guide](../verification/README.md) distinguishes finite checks of the calibrated controllers from individually optimized spectral sorting. Equation numbers are local to their pages.

[Learning route](../learning/README.md) · [Repository overview](../README.md)
