# Why symmetric transitions lose work under calibration error

A disjoint set of exchanges moves basis states both ways with equal probability. Directed cycles can violate this symmetry. The distinction changes how many copies are needed to guarantee useful work.

Use the [common window](model.md#4-one-controller-for-the-whole-window). For actual upper energy $`\alpha+c\delta/\beta`$ write $`W_c(U)`$ for the work and $`w_c`$ for its asymptotic benchmark per copy. In the known product basis let $`M_{ij}=|\langle j|U|i\rangle|^2`$. Row and column sums equal one.

## Symmetric-transition theorem

If $`M_{ij}=M_{ji}`$ and $`n\delta^2\to0`$, then uniformly over such unitaries,

```math
\inf_{|c|\le C}\frac{W_c(U)}{nw_c}
\le \max\{0,1-4C^2\}+o(1).
```

There is no arithmetic hypothesis for this inequality. For nominal irrationality exponent two, [cycles with one state on each path](directed_cycles.md) attain every fixed positive fraction below the ceiling at the smaller block scale. At ceiling zero the identity suffices for zero work.

The proof averages the two endpoint yields. For each pair the calibration offset enters its energy difference and its log probability ratio with opposite signs. Their product therefore incurs a quadratic penalty.

## 1. Exact pair accounting

Let $`E_i`$ be nominal total energy, $`X_i`$ the top count, $`G_i`$ the nominal **tilted** input probability per string and $`P_c(i)`$ the actual probability. Put $`\tau=\delta\sqrt n`$ and $`F_i=\delta(X_i-\mathbb E_G X)`$. Then

```math
P_c(i)=G_i e^{-cF_i}/Z_c,\qquad
1\le Z_c\le e^{C^2\tau^2/8}.
```

Use Jensen's inequality and Hoeffding's lemma for independent indicators. For fixed $`B\ge0`$ and $`k=2,3`$,

```math
\mathbb E_G[|F|^k e^{B|F|}]=O_B(\tau^k).
```

Indeed $`\Pr_G(|F|/\tau\ge z)\le2e^{-2z^2}`$. Integrate against the derivative of $`z^k e^{Bz}`$ for $`\tau\le1`$.

Count each unordered pair once and orient it so $`G_i\le G_j`$. Write

```math
\begin{aligned}
t&=F_j-F_i,\qquad h=\beta(E_j-E_i),\\
h_c&=h+ct,\qquad s_c=t-h_c.
\end{aligned}
```

The log ratio $`\log[P_c(j)/P_c(i)]`$ equals $`s_c`$. By symmetry the pair contributes exactly

```math
M_{ij}P_c(i)\,h_c(e^{s_c}-1)
```

to $`\beta W_c(U)`$, regardless of phases in the unitary.

## 2. Summing the endpoint penalty

For an upper bound on average work at $`c=\pm C`$, discard pairs nonpositive at both endpoints. Every remaining pair has $`h_c`$ and $`s_c`$ of the same strict sign at some endpoint. Thus $`|h|\le(1+C)|t|`$. With $`A=\max(|F_i|,|F_j|)`$, both $`|h_c|`$ and $`|s_c|`$ are bounded by a constant times $`A`$.

The endpoint average of the quadratic term is

```math
\frac{h_Cs_C+h_{-C}s_{-C}}2
=(1/4-C^2)t^2-(h-t/2)^2.
```

Replacing the exact average contribution by this expression times $`M_{ij}G_i`$ costs at most

```math
K M_{ij}G_i e^{BA}(A^3+\tau^2 A^2)
```

for constants depending only on $`C`$. Expand $`e^{s_c}-1`$ to first order with remainder at most $`s_c^2e^{|s_c|}/2`$. The factor $`e^{-cF_i}/Z_c`$ differs from one by at most a constant times $`e^{CA}(A+\tau^2)`$.

Assign each error to the endpoint with larger absolute $`F`$. The chosen orientation makes $`G_i`$ no larger than the probability at that endpoint. Incident transition weights sum to at most one by symmetry and the row sum. Thus the total error is $`O_C(\tau^3+\tau^4)`$ by the moment bound. This step controls rare strings without a dimension factor.

For $`C\ge1/2`$ the quadratic term is nonpositive. Otherwise we bound the surviving positive term using only fluctuations transverse to energy.

## 3. Recovering the correct variance

Let $`b_G=\mathrm{Cov}_G(X,E)/\mathrm{Var}_G(E)`$ and define

```math
Y=X-\mathbb E_G X-b_G(E-\mathbb E_G E).
```

The regression coefficient stays bounded. Independence and continuity give $`\mathbb E_G Y^2=n(R+O(\delta))`$ with $`R`$ the nominal Gibbs [residual variance](thermodynamic_scale.md). On every retained pair,

```math
|\delta(Y_j-Y_i)-t|
=\delta|b_G h|/\beta=O(\delta)|t|.
```

Therefore $`t^2\le(2+O(\delta))\delta^2(Y_i^2+Y_j^2)`$. Summing over retained pairs once and using $`G_i\le G_j`$ gives

```math
\sum_{\mathrm{pairs}} M_{ij}G_i t^2
\le(2+O(\delta))\delta^2\mathbb E_G Y^2.
```

The smaller endpoint fraction is bounded by the ratio of summed work to summed benchmarks. The [uniform expansion](calibration.md#2-uniform-thermodynamic-normalization) gives $`\beta n w_c=\tau^2(R+O(\delta))/2`$, proving the theorem.

## What the restriction costs

For a fixed fraction strictly above the ceiling, successful symmetric controllers require $`n=\Omega(\delta^{-2})`$. Otherwise a subsequence would satisfy $`n\delta^2\to0`$. The [universal construction](typical_transport.md) uses disjoint swaps and gives the matching upper bound. At $`C\ge1/2`$ this holds for every positive fixed fraction below one. Equality at a positive ceiling is a separate finite-size question.

The restriction applies to the **full** transition matrix. Overlapping transpositions can synthesize an asymmetric permutation.

[Model](model.md) · [Scientific guide](README.md) · [Finite checks](../verification/README.md#calibrated-controllers)
