# Quantum Work Activation

**Can a single controller extract nearly all the available mean work when the energy levels are uncertain?** For a passive three-level system close to equilibrium, the answer depends on how many copies the controller can couple. It also depends on whether the controller exchanges pairs of states or moves probability around longer cycles.

Take identical qutrits with a known energy basis, temperature parameter $`\beta>0`$ and nominal upper level $`\alpha>1`$. The actual level $`\widetilde\alpha`$ is common to all copies. Each copy is prepared in a tilted Gibbs state of its **actual** Hamiltonian,

```math
H=\mathrm{diag}(0,1,\widetilde\alpha),\qquad
\rho\propto e^{-\beta H+\delta K},
\qquad K=\mathrm{diag}(0,0,1).
```

As $`\delta\downarrow0`$, the available work per copy is proportional to $`\delta^2`$. Choose any fixed fraction $`0\lt f\lt1`$ of that work, for instance 99%. One unitary must reach the target for every actual gap satisfying $`|\widetilde\alpha-\alpha|\le C\delta/\beta`$, with any fixed $`C\ge0`$. The case $`C=0`$ means exact calibration.

## How many copies must interact?

The [main theorem](science/model.md#4-one-controller-for-the-whole-window) gives the smallest jointly controlled block up to the precision shown.

| Nominal spectrum | Minimum block size |
|---|---|
| Rational | $`\Theta(\delta^{-2})`$ |
| Irrationality exponent two, including almost every real gap | $`\delta^{-1+o(1)}`$ |
| Badly approximable, including the golden ratio | $`\Theta(\delta^{-1})`$ |

At $`C=1/2`$ pairwise exchanges lose their small-block advantage for every positive fixed fraction. At and above this value, any single round of disjoint swaps needs $`\Theta(\delta^{-2})`$ copies even for the golden ratio. Directed cycles still need only $`\Theta(\delta^{-1})`$ there. The lower bound covers every unitary whose forward and reverse transition probabilities agree in the product energy basis. A sequence of overlapping swaps can implement a directed cycle and need not satisfy that symmetry.

More precisely, when $`n\delta^2\to0`$ the worst-case fraction for symmetric transitions is at most

```math
\max\{0,1-4C^2\}+o(1).
```

The bound is sharp to arbitrary fixed accuracy at the stated irrational scales. At $`C=1/4`$ it is 75%. An 80% target already separates symmetric transitions from longer cycles at that uncertainty.

## How the controller works

1. Group product states by their occupation counts. The [energy arithmetic](science/achievability.md#6-useful-rational-approximants) supplies integer changes of these counts that move very little energy.
2. On the smaller irrational blocks, [join two paths through likely occupations](science/directed_cycles.md). The cycle crosses between the paths twice. Increasing the number of steps on each path reduces the loss from uncertainty. [Pairwise symmetry](science/symmetric_transitions.md) prevents this cancellation.
3. On larger blocks, [select a displacement for each source type](science/typical_transport.md) using its nominal energy. Each destination has enough distinct states to accommodate all the assigned transfers. This gives an upper bound of order $`\delta^{-2}`$ at every nominal gap.

These are fixed permutations of basis states. No measurement, feedback, thermal bath, catalyst or ancillary entropy sink is supplied. The cost is the number of jointly controlled copies. Gate synthesis, duration, preparation cost and [reliable work over repeated trials](science/interpretation.md#mean-work-and-repeated-batch-reliability) are separate questions. The constants may depend on the fraction and the scaled uncertainty. No uniform limit as $`f\to1`$ is assumed.

## Results and proofs

Start with the [scientific guide](science/README.md) or the [model and precise quantifiers](science/model.md). The [thermodynamic scale](science/thermodynamic_scale.md) explains why one copy has no extractable work and why [first activation](science/activation.md) is weaker than recovering a fixed fraction.

The [all-unitary converse](science/converses.md) credits [Collective-Work-Thresholds](https://github.com/GoGoKo699/Collective-Work-Thresholds) for the fixed-lattice lower bound. For irrational spectra, extending the likelihood correction from likely occupations removes a logarithmic loss in the badly approximable case. The [primary-source comparison](references/RELATED_WORK.md) and [bibliography](references/references.bib) identify earlier results on collective work and finite-size arithmetic.

The nominal rational law is a guarantee for the entire window. A particular [detuning of a harmonic gap](science/calibration.md#5-harmonic-resonance-an-exact-two-copy-boundary) can already allow two copies to recover a tenth. At the much smaller offset $`\nu\delta^{3/2}`$ with $`\nu>0`$ fixed, the [matched-detuning theorem](science/matched_detuning.md) shows that two copies give positive work yet recover a vanishing fraction. For that path the tenth-work threshold satisfies

```math
N_{1/10}(\delta;2+\nu\delta^{3/2})=\Theta(\delta^{-2}),
\qquad \beta,\nu>0.
```

## Learning route

The [learning guide](learning/README.md) starts from John Watrous, *The Theory of Quantum Information* (Cambridge University Press, 2018), Sections 4.3 and 5.1–5.2. The [author's book page](https://jhwatrous.github.io/books-and-courses.html), [bridge](learning/ANCHOR_BRIDGE.md) and [30 milestones](learning/MILESTONES.md) connect majorization and relative entropy to the qutrit example. The [LLM guide](llms.txt) maps questions to the proofs.

## Numerical checks and reproduction

Run the calibrated checks with Python 3.11 or later.

```bash
python verification/calibrated_work.py
```

The [verification guide](verification/README.md) explains the finite checks and their limits. The original full spectral optimization uses NumPy, with Matplotlib for the plot.

```bash
python verification/ergotropy.py all --output-dir verification/data
python verification/plot_results.py
```

![Finite-size work fractions for harmonic, golden-ratio and detuned spectra](verification/figures/work_scaling.png)

The plot compares the optimum for each individually known gap with its own asymptotic benchmark. The golden-ratio samples use corresponding continued-fraction windows. The order-$`\delta`$ detuning in the last panel differs from the order-$`\delta^{3/2}`$ path. See the [caption](verification/figures_caption.md), [numerical report](verification/report.md) and [PDF figure](verification/figures/work_scaling.pdf).

## Contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
