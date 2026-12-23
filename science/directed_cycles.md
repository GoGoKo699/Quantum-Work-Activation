# Directed cycles through likely occupations

The [pairwise bound](symmetric_transitions.md) makes the uncertainty cost explicit. A two-way exchange pays it on every pair. Here we build a cycle that crosses between opposite occupation bands just twice while moving along each band many times. With $`m`$ states on each path, the leading fractional penalty falls from $`4C^2`$ to $`4C^2/m`$.

## 1. Guarantee and ingredients

Use the [model](model.md#4-one-controller-for-the-whole-window) with nominal $`\alpha`$ of irrationality exponent two. For every fixed positive integer $`m`$ we attain every fixed fraction

```math
0\lt f\lt 1-4C^2/m
```

uniformly over $`|c|\le C`$. The construction uses only cycles of length $`2m`$ and fixed points. For every fixed $`0\lt\epsilon\lt1/2`$ its size is $`O_\epsilon(\delta^{-1-2\epsilon})`$. For badly approximable $`\alpha`$ it uses $`O(\delta^{-1})`$ copies. Choosing $`m`$ first so that $`m(1-f)>4C^2`$ gives any desired fixed fraction below one. The claim concerns achievable fractions. We do not optimize the cycle length for $`m>1`$.

Let $`k=(k_1,k_2)`$ count levels 1 and 2, and $`k_0=n-k_1-k_2`$. Write $`g(k)=n!/(k_0!k_1!k_2!)`$, $`P_c(k)`$ for the probability of **one** string and $`\mu_c(k)=g(k)P_c(k)`$ for type mass. For a translation $`d=(-p,q)`$, the nominal energy increment is $`\alpha q-p`$. The actual log probability increment equals $`\delta q`$ minus $`\beta`$ times the actual energy increment. This [exact identity](achievability.md#2-exact-finite-type-matching) holds even when an individual step costs work.

### Two integer directions

Choose a small tolerance $`\eta>0`$ and a large fixed $`r>2`$. Find two fractions whose slopes $`\beta(\alpha-p/q)/\delta`$ lie respectively within $`\eta`$ of $`1/2`$ and within $`1/2`$ of $`r`$. Use the [Farey interval lemma](achievability.md#6-useful-rational-approximants) twice. Both reduced denominators can be taken at most the same $`Q`$, of order $`\delta^{-1/2-\epsilon}`$ or, for badly approximable spectra, $`\delta^{-1/2}`$. In the latter case use inequality (25) there with exponent two and the actual fixed interval widths. For large enough prefactor the right side is smaller than the interval width times $`\delta`$.

Multiply the first numerator and denominator by the same integer so that $`r^2 Q\le q\lt(r^2+1)Q`$. Scale the second fraction to the multiple of its denominator nearest $`q/r`$, denoted $`q'`$. These operations leave both slopes unchanged. Put

```math
\begin{aligned}
d&=(-p,q),\qquad e=(-p',q'),\\
u&=\beta(\alpha q-p)/(\delta q),\\
v&=\beta(\alpha q'-p')/(\delta q),\qquad b=q'/q.
\end{aligned}
```

Both denominators in the definitions of $`u,v`$ use $`q`$. Thus $`|u-1/2|\le\eta`$, $`b=1/r+O(1/r^2)>0`$ and $`v=1+O(1/r)`$. The step $`e`$ changes the top count much less than $`d`$ while still moving comparable energy. Crucially, $`q\to\infty`$ and $`\delta q\to0`$.

## 2. Pairing bands and fitting paths

Let $`\pi`$ and $`\Sigma`$ be the two-coordinate one-copy indicator mean and covariance at the **nominal untilted Gibbs state**. Let $`R`$ be the [residual variance](thermodynamic_scale.md). It satisfies

```math
\|\Sigma^{-1/2}(-\alpha,1)^T\|^2=1/R
```

by [the occupation identity](achievability.md#4-the-qutrit-tangent-direction-fixes-the-batch-scale). For a small fixed band width $`a>0`$ take

```math
n=\left\lceil\frac{q^2}{Ra^2}\right\rceil,\qquad
a_n=\frac{\|\Sigma^{-1/2}d\|}{\sqrt n}\to a.
```

Here and below count vectors act as columns. Express $`\Sigma^{-1/2}(k-n\pi)/\sqrt n`$ in orthonormal coordinates $`Y,Z`$ with $`Y`$ along $`\Sigma^{-1/2}d`$. Translation by $`d`$ adds exactly $`a_n`$ to $`Y`$ and leaves $`Z`$ unchanged. The mean at each actual input differs from $`n\pi`$ by $`O_C(n\delta)=o(\sqrt n)`$, even if that instance is rational. The [local Stirling estimate](achievability.md#3-a-uniform-gaussian-limit-for-the-matched-mass) therefore yields on each fixed compact set

```math
n\sqrt{\det\Sigma}\,\mu_c(k)
=\phi(Y)\phi(Z)+o(1)
```

uniformly in $`c`$. Here $`\phi`$ denotes the standard normal density. The whitened lattice has cell area $`1/(n\sqrt{\det\Sigma})`$ and mesh $`O(n^{-1/2})`$. Bounded regions with piecewise smooth boundaries thus get their Gaussian mass in the limit, also for the rotating coordinates used here since the cell diameter bound is unchanged.

Fix a cutoff $`L`$ and $`J=\lfloor L/a\rfloor`$. For $`1\le j\le J`$ use negative bands

```math
-(j+1/2)a_n\le Y\lt-(j-1/2)a_n,\qquad |Z|\le L.
```

For each $`j`$ partition the full integer lattice into paths

```math
x_i=k+ij e,\qquad 0\le i\lt m,
```

using bases with $`0\le k_2\bmod (m j q')\lt j q'`$. The index of any point is the integer part of its second-coordinate residue divided by $`j q'`$. Subtraction of $`ij e`$ then gives its unique base, even if the step has a common divisor.

Keep only paths contained entirely in band $`j`$. Their whitened diameter is $`O_{m,J}(1/r)+o(1)`$ since $`q'/q=b`$ and $`p'/q'\to\alpha`$. Any omitted point of the band is within this distance of its boundary. At fixed $`a,J,L,m`$ the omitted total probability can be made arbitrarily small by taking $`r`$ large and then $`\delta`$ small, by the area of the boundary strips and the local estimate.

For every retained path put $`y_i=x_i+2j d`$ in the translated positive band. All these bands are disjoint with the chosen half-open endpoints. Each retained type belongs to only one path pair. For small $`\delta`$ every such type is valid since the compact region lies around an interior probability vector.

## 3. Allocating actual strings

Use $`g_*=\min_i\{g(x_i),g(y_i)\}`$ cycles per path pair, each ordered as

```math
x_0\to\cdots\to x_{m-1}\to
y_{m-1}\to\cdots\to y_0\to x_0 .
```

For each type use a distinct string at the same lexicographic index around each cycle. Leave all unused strings fixed. This prescription depends only on nominal quantities and integers.

To bound the unused mass, if $`Y=-j a_n+z`$ then $`|z|\le a_n/2`$ and the change of squared coordinate under translation is $`4j a_n z`$. Its magnitude is $`O_L(a)+o(1)`$. Along a path the change of squared norm is $`O_{m,J,L}(1/r)+o(1)`$. All log per-string probabilities within a cycle differ by $`O_{m,J,C}(\delta q)=o(1)`$ by the exact shift identity. Comparing type masses via the local estimate and dividing out the per-string probabilities gives, for every $`i`$,

```math
\frac{g_*}{g(x_i)}
\ge 1-O_L(a)-O_{m,J,L}(1/r)-o(1).
```

All estimates here are on compact sets with positive limiting density. No division by a vanishing tail probability is needed.

## 4. Work from one directed cycle

Put $`t=j\delta q`$. Use $`H,B`$ for the actual energy increments in units of $`1/\beta`$ on the steps $`2j d`$ and $`j e`$ respectively. Their log probability increments are $`D,S`$.

```math
\begin{aligned}
H&=2t(u+c),& B&=t(v+cb),\\
D&=2t-H,& S&=bt-B.
\end{aligned}
```

Relative to $`P_c(x_0)`$ the two path probabilities are $`e^{iS}`$ and $`e^{D+iS}`$ at index $`i`$. On the forward path each interior step costs $`B`$, and on the reverse path each earns $`B`$. The two end steps contribute opposite signed $`H`$. Thus the exact work of one cycle satisfies

```math
\begin{aligned}
\frac{\beta W_{\mathrm{cyc}}}{P_c(x_0)}
&=B(e^{D+S}-1)\sum_{i=0}^{m-2}e^{iS}\\
&\quad+H(e^D-e^{(m-1)S}).
\end{aligned}
```

The sum is empty for $`m=1`$. In the quadratic term set $`u=1/2,v=1,b=0`$ to see the target coefficient. Then $`D/t=1-2c`$, $`S/t=-1`$. Dividing by $`t^2`$ leaves

```math
(m-1)(-2c)+(1+2c)(m-2c)=m-4c^2 .
```

The linear dependence on $`c`$ cancels between paths and end steps. For the actual choices the coefficient changes by $`O_{m,C}(\eta+1/r)`$ by smoothness on a compact set. The exponential Taylor remainder before division is $`O_{m,C}(t^3)`$ uniformly over the window. These estimates concern a whole cycle. Some individual steps can cost work.

## 5. Total yield and order of choices

For a retained path, $`m g_*P_c(x_0)`$ agrees with the summed mass of its negative types up to the relative losses in Section 3. Meanwhile $`t^2/(\beta n w_c)\to2(ja)^2`$ by the [uniform expansion](calibration.md#2-uniform-thermodynamic-normalization). Only finitely many bands are used before sending $`\delta`$ to zero. The preceding bounds therefore give a worst-case fraction at least

```math
(1-4C^2/m)\sum_{j=1}^J 2(ja)^2 \Pr(A_j)
```

up to errors bounded by $`O_L(a)+O_{m,C}(\eta)+O_{m,J,L,C}(1/r)+o(1)`$. Here $`A_j`$ is the limiting negative band with width $`a`$ under two independent standard normal coordinates. The Gaussian sum approaches the second moment one. Indeed for fixed $`L`$ and shrinking $`a`$ it approaches twice the integral of $`Y^2`$ over the negative half of the cutoff square. Symmetry and then $`L\to\infty`$ give one.

Choose $`m`$ with a strict margin above the desired fraction, then choose $`L`$ large, $`a`$ small, $`\eta`$ small and $`r`$ large. Keep them fixed while reducing $`\delta`$. The prescribed $`Q`$ gives the claimed copy count since $`n=O(Q^2)`$. This permits arbitrarily high fixed fractions without supplying a uniform cost as the fraction tends to one.

[All-unitary converse](converses.md#4-irrational-spectra-and-calibration) · [Physical interpretation](interpretation.md) · [Scientific guide](README.md)
