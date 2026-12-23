# Near-total work from disjoint swaps on larger blocks

For **any** nominal upper level $`\alpha>1`$ and fixed $`C\ge0`$, one predetermined set of disjoint exchanges attains every fixed $`0\lt f\lt1`$ with $`O(\delta^{-2})`$ copies. This supplies the rational upper bound and shows what is possible once a controller [restricted to symmetric transitions](symmetric_transitions.md) can use larger blocks.

At this size the nominal energy of a type helps predict which displacement will be profitable. We use this dependence to define a single permutation of strings. The drive neither measures the type nor receives a calibration record.

## 1. Select typical source types

Use the [common window](model.md#4-one-controller-for-the-whole-window). In the count coordinates $`k=(k_1,k_2)`$ put $`E=k_1+\alpha k_2`$ and $`X=k_2`$. The actual input probability per string is proportional to

```math
\exp[-\beta E+(1-c)\delta X].
```

At the nominal one-copy Gibbs state let $`\pi,\Sigma`$ denote the mean and covariance of the two occupation indicators. Let $`v=\Sigma(0,1)^T`$, $`\bar E`$ be the one-copy mean energy and $`D=\mathrm{Cov}(H_\alpha,K)=(1,\alpha)v`$. In particular $`D=\pi_2(\alpha-\bar E)>0`$. Write $`R`$ for the [residual variance](thermodynamic_scale.md).

Choose $`f\lt\lambda\lt1`$. For a large fixed $`M`$ set

```math
n=\left\lceil M^2/(R\delta^2)\right\rceil,\qquad
q=\mathrm{round}(M^2/\delta).
```

Define a number for each type using its nominal energy,

```math
\widehat c=1-\frac{E-n\bar E}{n\delta D}.
```

Use as sources the types satisfying both

```math
|\widehat c|\le C+1,\qquad
\|k-n\pi-n\delta(1-\widehat c)v\|\le T\sqrt n .
```

For any fixed small $`\varepsilon>0`$, the actual type is within $`T_0\sqrt n`$ of its mean with probability at least $`1-\varepsilon`$, uniformly in $`c`$, by bounded variances. Call this event good. The mean equals $`n\pi+n\delta(1-c)v+O_C(n\delta^2)`$ by Taylor expansion of the tilted populations. Hence on the good event

```math
|\widehat c-c|=O(T_0/M)+O_C(\delta).
```

Substituting into the source test shows that a fixed sufficiently large multiple $`T`$ of $`T_0`$ suffices. First choose $`T_0,T`$, then $`M`$ large and then $`\delta`$ small. In particular the probability of the source set is at least $`1-\varepsilon`$ for every actual input.

## 2. Find distinct destination strings

For each source choose

```math
\ell=\left\lceil\alpha q-\frac{M^2}{\beta}
(\lambda/2-\widehat c)\right\rceil.
```

Put $`d=(-\ell,q)`$, $`h=\alpha q-\ell`$ and send each source string to a distinct string of type $`k-d`$. The nominal energy drop is $`h`$, which can have either sign. The rounding gives

```math
-\beta\lt \beta h-M^2(\lambda/2-\widehat c)\le0 .
```

We verify that this assignment fits. All types lie within bounded multiples of $`\sqrt n`$ of $`n\pi`$ for fixed $`M,T`$, so every proposed destination is valid for sufficiently small $`\delta`$.

**No destination is a source.** Replacing $`k`$ by $`k-d`$ shifts $`\widehat c`$ by $`h/(n\delta D)=O_C(\delta)`$. Thus the center of the source test changes by $`o(\sqrt n)`$ for fixed $`M`$. But $`d/\sqrt n\to M\sqrt R(-\alpha,1)`$ uniformly. For $`M`$ sufficiently large this translation exceeds twice the test radius.

**Each destination has more than enough strings.** Write $`g(k)`$ for the multinomial multiplicity. For this comparison alone, evaluate both types at the fictitious tilt parameter $`\widehat c`$, bounded by $`C+1`$. With respect to that law, the source is within $`(T+o(1))\sqrt n`$ of its mean. At both ends we can apply the [local Stirling estimate](achievability.md#3-a-uniform-gaussian-limit-for-the-matched-mass) on a fixed compact set. If $`z`$ is the centered source displacement divided by $`\sqrt n`$ and $`w=d/\sqrt n`$, the log ratio of destination to source **type masses** is

```math
z^T\Sigma^{-1}w-\tfrac12 w^T\Sigma^{-1}w+o(1)
=-M^2/2+O(TM)+o(1).
```

Here $`(-\alpha,1)\Sigma^{-1}(-\alpha,1)^T=1/R`$. The exact log ratio of source to destination **per-string** probabilities is $`(1-\widehat c)\delta q-\beta h`$. Adding the two gives

```math
\log\frac{g(k-d)}{g(k)}
\ge (1-\lambda)M^2/2-O(TM)-o(1).
```

All constants in the linear-in-$`M`$ term are independent of $`M`$. The vanishing errors are taken with $`M`$ fixed. Thus the ratio is at least $`\exp((1-\lambda)M^2/4)`$ for large enough $`M`$ and small enough $`\delta`$.

**Collisions are affordable.** Only $`O_C(1+M^2)`$ different integers $`\ell`$ occur, and a specified destination type has at most one source type for each. At any destination the fraction needed is at most

```math
b_M=O_C(1+M^2)\exp[-(1-\lambda)M^2/4].
```

Take $`M`$ large enough that this bound is below one. Assign disjoint destination strings in lexicographic order, exchange each with its source and leave all other strings fixed. Since probabilities are uniform within each type, the total probability on used destination strings is at most $`b_M`$ for **every** actual input. This controls the reverse work even when the source-based offset is far from the true one.

## 3. Evaluate the actual work

For a good source, the drop in actual energy times $`\beta`$ is

```math
\beta h+c\delta q
\ge \lambda M^2/2-O(T_0 M)-O_C(1)-o(1).
```

For every exchange its magnitude is at most a constant times $`1+M^2`$. Thus the good part carries probability at least $`1-\varepsilon`$, the other sources at most $`\varepsilon`$, and the reverse exchanges at most $`b_M`$. Since $`\beta n w_c=M^2/2+o(1)`$ uniformly, the worst-case fraction is at least

```math
\lambda-O_C(\varepsilon+b_M)-O(T_0/M)-o(1).
```

Choose the tolerance small and then the block prefactor large before taking the small-tilt limit. The margin between $`\lambda`$ and $`f`$ proves the claim. The construction needs neither a lattice gap nor an actual-gap oracle.

[Scientific guide](README.md) · [All-unitary lower bounds](converses.md) · [Finite examples](../verification/README.md#calibrated-controllers)
