# Model and main results

A passive state has no extractable work under a cyclic unitary acting on one copy. Several copies can nevertheless yield work. The question here is how many copies must belong to the same controlled block to recover a fixed fraction of the asymptotic mean work when the state approaches equilibrium.

First take the state and Hamiltonian as known. Section 4 then allows a common unknown offset in the upper energy. The resource being counted is the population of a jointly processed block. This model is the standard ergotropy setting of [Allahverdyan, Balian and Nieuwenhuizen](../references/RELATED_WORK.md#ergotropy) and [Alicki and Fannes](../references/RELATED_WORK.md#asymptotic-work).

## 1. State, energy and operations

Set the first excitation energy to one and use natural logarithms. Fix $`\alpha>1`$ and $`\beta>0`$, and write

```math
H_\alpha=\mathrm{diag}(0,1,\alpha),\qquad
K=\mathrm{diag}(0,0,1),\qquad
\rho_{\delta,\alpha}
=\frac{\exp(-\beta H_\alpha+\delta K)}{Z_{\delta,\alpha}}.
```
The perturbation parameter satisfies $`\delta>0`$ and tends to zero. For

```math
0<\delta<\beta(\alpha-1),
```
the three populations are decreasing with energy, so one copy is passive. The reference Gibbs state is $`\gamma_{\beta,\alpha}=\rho_{0,\alpha}`$.

On $`n`$ copies, the Hamiltonian is the noninteracting sum

```math
H_\alpha^{(n)}=\sum_{j=1}^{n}H_{\alpha,j}.
```
A protocol is an arbitrary prescribed unitary on these $`n`$ systems. Equivalently, an external driving term may act during a finite interval and vanish at both endpoints. There is no thermal bath, catalyst, ancillary state or feedback record in the optimization. Preparation is supplied. For a known spectrum the controller knows the input. In a calibration window it knows the family and the basis. The duration, circuit complexity and physical controller are outside the charged block-size resource.

The ergotropy is

```math
W_n(\delta;\alpha)
=\mathrm{Tr}[\rho_{\delta,\alpha}^{\otimes n}\,H_\alpha^{(n)}]
-\min_U\mathrm{Tr}[
U\,\rho_{\delta,\alpha}^{\otimes n}\,U^\dagger\,H_\alpha^{(n)}
].
```
It is an average energy decrease. At a known gap the input is diagonal, so a permutation of energy eigenstates attains the optimum. The lower bounds nevertheless apply to every unitary, including coherent operations.

## 2. The benchmark and block-size resource

Let $`\beta_*(\delta;\alpha)>0`$ be the inverse temperature whose Gibbs state has the same entropy as $`\rho_{\delta,\alpha}`$. Define

```math
w_\infty(\delta;\alpha)
=\mathrm{Tr}\!\left[
H_\alpha\left(\rho_{\delta,\alpha}
-\gamma_{\beta_*(\delta;\alpha),\alpha}\right)
\right].
```
The [established asymptotic ergotropy theorem](../references/RELATED_WORK.md#asymptotic-work) gives

```math
0\le \frac{W_n(\delta;\alpha)}{n}\le w_\infty(\delta;\alpha),
\qquad
\lim_{n\to\infty}\frac{W_n(\delta;\alpha)}{n}
=w_\infty(\delta;\alpha)
```
for each fixed positive $`\delta`$. The endpoint is inherited; the present question concerns the smallest block approaching a fixed fraction of it as $`\delta`$ vanishes.

For a fixed fraction $`f\in(0,1)`$, put

```math
N_f(\delta;\alpha)
=\min\left\{n\ge1:
W_n(\delta;\alpha)\ge f n w_\infty(\delta;\alpha)
\right\}.
```
Processing independent blocks of size $`n`$ repeats the rate $`W_n/n`$. A circuit of small-arity gates that connects an arbitrarily large collection belongs to that larger block; gate arity is not the meaning of $`N_f`$.

The [thermodynamic expansion](thermodynamic_scale.md) is

```math
w_\infty(\delta;\alpha)
=\frac{R_{\alpha,\beta}}{2\beta}\delta^2+O_{\alpha,\beta}(\delta^3),
\qquad
R_{\alpha,\beta}
=\mathrm{Var}_{\gamma}(K)
-\frac{\mathrm{Cov}_{\gamma}(H_\alpha,K)^2}
{\mathrm{Var}_{\gamma}(H_\alpha)}>0.
```
Thus all spectral cases are compared at the same order of available work per input copy.

## 3. Spectral conditions

A fixed irrational number $`\alpha`$ has irrationality exponent two in the sense used here if, for every $`\eta>0`$, some $`\kappa_\eta>0`$ satisfies

```math
\left|\alpha-\frac pq\right|
\ge \frac{\kappa_\eta}{q^{2+\eta}}
```
for all integers $`p`$ and positive integers $`q`$. This condition holds for Lebesgue-almost-every real $`\alpha`$; the [elementary measure argument](achievability.md) is included with the construction.

The stronger badly approximable condition is the existence of $`\kappa>0`$ such that

```math
\left|\alpha-\frac pq\right|
\ge \frac{\kappa}{q^2}
```
for all $`p,q`$. Quadratic irrationals, including the golden ratio, satisfy it.

## 4. One controller for the whole window

Fix nominal $`\alpha>1`$, $`\beta>0`$, $`C\ge0`$ and $`0\lt f\lt1`$. The actual gap and input are

```math
\widetilde\alpha=\alpha+c\delta/\beta,\qquad
|c|\le C,\qquad \rho_{\delta,\widetilde\alpha}^{\otimes n}.
```

The same unknown $`c`$ applies to every copy. Preparation is exactly matched to the actual Hamiltonian. The eigenbasis is fixed and known. Define $`W_c(U)`$ by the actual mean energy decrease under a single specified unitary and $`w_c=w_\infty(\delta;\widetilde\alpha)`$. The common block threshold is

```math
N_f^{(C)}
=\min\{n:\exists U\ \forall |c|\le C,\ W_c(U)\ge f n w_c\}.
```

The unitary may depend on all fixed parameters and $`\delta`$. It must be the same matrix in the known product basis throughout the window. This is an ideal unitary access assumption. We do not claim a common laboratory pulse that implements it without knowing the gap. At $`C=0`$ the threshold reduces to $`N_f(\delta;\alpha)`$. With nonzero uncertainty, optimizing independently at each gap would allow more information.

**Theorem.** As $`\delta\downarrow0`$ with the above choices fixed,

| Nominal condition | Common threshold |
|---|---|
| Rational | $`N_f^{(C)}=\Theta(\delta^{-2})`$ |
| Irrationality exponent two | $`N_f^{(C)}=\delta^{-1+o(1)}`$ |
| Badly approximable | $`N_f^{(C)}=\Theta(\delta^{-1})`$ |

The middle statement means that $`\log N_f^{(C)}/\log(1/\delta)\to1`$. Constants may depend on the nominal gap, temperature, fraction, window and any fixed exponent slack. A family of predetermined permutations suffices. The lower bounds allow arbitrary unitaries.

### Proof route

* For every nominal gap the [large-block construction](typical_transport.md) fits all likely source strings into larger destination types. This gives the rational upper bound. The instance $`c=0`$ and the [fixed-lattice converse](converses.md#corollary-4a-the-inherited-sharp-rational-bound) from Collective-Work-Thresholds give the lower bound.
* At nominal irrationality exponent two the [directed cycles](directed_cycles.md) give $`O_\epsilon(\delta^{-1-2\epsilon})`$ copies for every fixed $`0\lt\epsilon\lt1/2`$. The [entropy converse](converses.md#4-irrational-spectra-and-calibration) gives $`\Omega_\eta(\delta^{-2/(2+\eta)})`$ for each $`\eta>0`$, even at each actual gap separately. Send the two slacks to zero after taking logarithmic limits. Bad approximability permits both slacks to be zero in the power bounds themselves.
* The [single-band construction](achievability.md) gives an explicit one-third example. Its local probability estimate, occupation geometry and Farey lemma enter the multi-band proof.

## 5. The cost of symmetric transitions

Suppose the full transition probabilities satisfy $`|\langle j|U|i\rangle|^2=|\langle i|U|j\rangle|^2`$. This includes permutations made of disjoint pairs and fixed points. Write $`s_C=\max\{0,1-4C^2\}`$.

* For $`f>s_C`$ the minimum block under this restriction is $`\Theta(\delta^{-2})`$ for every nominal gap. The [endpoint bound](symmetric_transitions.md) proves necessity and the [large-block exchanges](typical_transport.md) suffice.
* For $`0\lt f\lt s_C`$ symmetric transitions attain the same block orders as in Section 4. Use [cycles of length two](directed_cycles.md) in the irrational cases. Equality at a positive ceiling is left open in the irrational cases.

Thus at $`C\ge1/2`$ and nominal golden ratio, directed cycles reduce the required size from order $`\delta^{-2}`$ to order $`\delta^{-1}`$ for **every** fixed fraction in the theorem.

The [calibration examples](calibration.md) illustrate the distinction between a guarantee over an interval and the optimum at a particular moving gap. A nominal rational lower bound need not hold at each nearby gap.

## 6. A matched path near the harmonic point

Fix $`\beta,\nu>0`$ and let $`\alpha_\delta=2+\nu\delta^{3/2}`$, with the input exactly $`\rho_{\delta,\alpha_\delta}`$. The [matched-detuning theorem](matched_detuning.md) proves

```math
N_{1/10}(\delta;\alpha_\delta)=\Theta(\delta^{-2}).
```

Writing $`\epsilon=\nu\delta^{3/2}`$ and $`t=\delta-\beta\epsilon>0`$, its new finite comparison is

```math
W_n(t;2)\le W_n(\delta;2+\epsilon)
\le W_n(t;2)+n\epsilon\delta/2.
```

The actual work benchmark is $`w_\infty(\delta;\alpha_\delta)=R_{2,\beta}\delta^2/(2\beta)+O(\delta^3)`$. Its ratio to the harmonic benchmark at $`t`$ tends to one, and the normalized comparison error is $`O(\sqrt\delta)`$ uniformly in $`n`$. The inherited harmonic converse and one-third construction therefore transfer to fraction $`1/10`$. Two copies are active but recover a vanishing fraction. This path does not replace the order-$`\delta`$ counterexample and establishes no full crossover law.

The [first-activation threshold](activation.md) concerns any positive work and is smaller than the fixed-fraction block scale. The [interpretation](interpretation.md) separates both from work reliability, gate cost and extraction time.

[Scientific guide](README.md) · [Repository overview](../README.md)
