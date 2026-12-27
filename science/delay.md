# Two delayed qubits beat immediate readout

[Overview](README.md) · [Model](model.md) · [Block tests](blocks.md)

A receiver can improve on every chronological one-qubit strategy by holding **two adjacent qubits** until it has measured eight more. It then measures the two qubits separately. The advantage comes from choosing an axis using outcomes on both sides of the pair.

Take the Brownian and reset laws with $`q=1/3`$, $`k=2`$ and $`r=hN^{-1/8}`$ for fixed $`h\gt 0`$. The initial phase is uniform. Each independent increment is either drawn from the wrapped Gaussian of variance parameter $`-2\log q`$ under the Brownian law, or set to zero with probability $`q`$ and drawn uniformly otherwise under the reset law. The conditional states form a product with factors

```math
\rho_i=\tfrac12[I+r(X\cos\phi_i+Y\sin\phi_i)].
```

Only the averaged train is available. In the notation of the [model](model.md), the two benchmarks are

```math
V_{\mathrm{imm}}=D/64,\qquad
V_{\mathrm{joint}}=D/8.
```

We construct a test with limiting equal-prior success $`\Phi(h^4\sqrt{V_{\mathrm{delay}}}/2)`$ and prove $`V_{\mathrm{delay}}\gt V_{\mathrm{imm}}`$. Here $`\Phi`$ is the standard normal distribution function. The construction gives a conservative strict inequality. It leaves the optimal use of a two-qubit buffer open.

## The receiver

Divide the train into blocks of length $`L=10^6`$, discarding any incomplete block. Rotate the equatorial axes by a common uniform random angle in each block, independently across blocks. Discard the angle after use. In each rotated frame, partition the block into 50,000 cells of length 20.

1. Label a cell's sites $`-9,-8,\ldots,10`$. Hold sites $`0,1`$. Read every other site in $`X`$ as it arrives.
2. After reading site 9, check whether sites $`-8,\ldots,-1`$ all gave $`+1`$ and sites $`2,\ldots,9`$ all gave $`-1`$.
3. If so, read each held qubit in $`Y`$. Otherwise read each in $`X`$. Finish before moving to the next cell.

Choose reset if the exact likelihood ratio of the recorded signs, reset over Brownian, exceeds one. Otherwise choose Brownian. The random rotation gives each block an independent uniform initial phase relative to its axes. The internal phase increments in disjoint blocks are independent, so the block transcripts are exactly independent and identically distributed under either law.

## The score includes every quartet

Write $`a=q^4=1/81`$ for the Brownian second harmonic. Choose the likelihood difference in the order reset minus Brownian. For positive gaps $`p,j,t`$ between successive members of an ordered quartet, set

```math
\begin{aligned}
f_j&=(q^j-a^j)/(q-a),\\
W(p,j,t)&=q^{p+t-2}f_j,\\
\gamma&=q^2(q-a)/8.
\end{aligned}
```

Thus $`8\gamma W=q^{p+t}(q^j-a^j)`$ is the difference of the relevant phase moments. The sum of the squared differences over positive gap triples is $`D`$, so

```math
\gamma^2\sum_{p,j,t\ge1} W(p,j,t)^2
= D/64.
```

At $`r=0`$ all outcomes $`x_i`$ are independent fair signs, even with adaptive axis choices. Denote this reference law by $`P_*`$. For a given transcript, let $`\theta_i`$ be the angle of its selected axis in the block frame. For a quartet $`I`$ let $`\alpha_I`$ be the sum of its first two angles minus the sum of its last two, in **site order**. Define

```math
G=\sum_I W_I\cos(\alpha_I)
\prod_{i\in I}x_i .
```

The sum runs over all quartets in the block. If $`P_R,P_B`$ are its reset and Brownian transcript laws, then

```math
\frac{P_R-P_B}{P_*}
=r^4\gamma G+O_L(r^6).
```

Indeed, on any fixed path the conditional probability relative to $`P_*`$ is the product of $`1+r x_i\cos(\phi_i-\theta_i)`$. Expanding the cosines into exponentials, the uniform initial phase keeps only balanced signs. Across each gap the moment contributes the step harmonic at the cumulative sign sum, raised to the gap length. The first harmonic agrees, so a difference requires reaching charge $`2`$ or $`-2`$. At order four only the patterns $`++--`$ and $`--++`$ do this. Their sum supplies the factor $`2/2^4=1/8`$ and the cosine above. Odd orders vanish.

## What the axis switch gains

Condition under $`P_*`$ on **all ordinary outcomes** in the block. This fixes all axes. Products of distinct subsets of the held signs are orthogonal because the signs remain independent and fair. We can therefore compare conditional mean squares one subset at a time.

Focus on a single designated pair. In the all-$`X`$ score, the terms whose held sites form a nonempty subset of just this pair sum to

```math
x_0 A+x_1 B+x_{0}x_{1}(S+T).
```

The coefficients include the ordinary signs and all quartet weights. In $`S`$ the pair occupies the first two or last two ranks. In $`T`$ it occupies the middle ranks. Adjacency rules out other ranks. With both axes switched to $`Y`$, one held site alone contributes a zero cosine. Two held sites give cosine $`-1`$ in $`S`$ and $`+1`$ in $`T`$. The new expression is $`x_{0}x_{1}(T-S)`$. Its gain in conditional mean square is

```math
\Delta=-4ST-A^2-B^2.
```

This is the reason for the trigger. It makes $`S`$ and $`T`$ have opposite signs, with enough cancellation in the all-$`X`$ score to justify losing both singleton terms.

### A calculation on an infinite line

First suppose every site left of the pair is ordinary with sign $`+1`$, and every site right of it is ordinary with sign $`-1`$. Put

```math
z=\frac1{1-q},\qquad
F=\sum_{j\ge1} f_j=\frac{z}{1-a}.
```

For $`S`$, the two ordinary sites are on the same side, giving $`Fz`$ on each side. For $`T`$ they are on opposite sides and the middle gap is one. Thus $`S=2Fz`$ and $`T=-z^2`$.

For $`A`$, site 0 can occupy ranks one through four, with site 1 excluded. The four contributions, divided by $`z^2`$, are

```math
-qF,\qquad F-1,\qquad -qF,\qquad F .
```

In the first and third cases the outer gap following site 0 is at least two. In the second case the middle gap is at least two, removing $`f_1=1`$. Reflection about the midpoint preserves the weights and reverses all three ordinary signs in the singleton calculation. Hence

```math
\begin{aligned}
A&=-B=z^2[2(1-q)F-1],\\
A&=2.30625,\\
S&=4.55625,\qquad T=-2.25.
\end{aligned}
```

### Eight outcomes on each side suffice

For span $`s=p+j+t`$, write $`C=27/26`$. Since $`a/q=1/27`$, we have $`f_j\le Cq^{j-1}`$ and $`W\le C3^{3-s}`$. On the trigger, any change to the infinite-line calculation involves a site outside the specified eight on either side. This includes sites missing at a block boundary and sites omitted because they belong to another held pair.

Such a quartet has span at least nine. With one site fixed there are at most four ranks for that site and $`\binom{s-1}{2}`$ choices of the three gaps. Each sign product changes by at most two, counting deletion as replacement by zero. Thus the error in **each** of $`A,B,S,T`$ is at most

```math
\begin{aligned}
&8C\sum_{s\ge9}\binom{s-1}{2}3^{3-s}\\
&\quad\le \frac{8C\cdot28}{3^6(1-3/7)}\lt 0.56 .
\end{aligned}
```

The bound uses the ratio of successive terms, at most $`3/7`$. Consequently

```math
\begin{aligned}
\Delta &\ge 4(4.55625-0.56)(2.25-0.56)\\
&\quad -2(2.30625+0.56)^2\\
&\gt 10 .
\end{aligned}
```

The trigger has probability $`2^{-16}`$ under $`P_*`$. Off the trigger these subsets have zero change. This proves a gain exceeding $`10/2^{16}`$ per pair before accounting for quartets that involve several pairs.

## Accounting for distant pairs and block ends

Terms with no held sites do not change. For subsets meeting at least two different held pairs, bound the loss by their entire original mean square. This works even when the axis switches in different cells interact. After averaging over the ordinary outcomes too, distinct all-$`X`$ quartet products are orthogonal. Their original mean square is exactly the sum of their squared weights.

The closest held sites in distinct cells are 19 sites apart. Per site, the loss from these subsets is at most

```math
C^2\sum_{s\ge19}\binom{s-1}{2}9^{3-s}
\lt 2\cdot10^{-13},
```

using successive ratios at most $`19/(17\cdot9)`$. Finally, each gap triple has $`(L-s)_+`$ placements inside the block. Compared with $`L\sum W^2`$, the all-$`X`$ mean square loses at most

```math
\begin{aligned}
C^2\sum_{s\ge3}s\binom{s-1}{2}9^{3-s}
&=\frac{3C^2}{(1-1/9)^4}\\
&\lt 5.2 .
\end{aligned}
```

Together the bounds give

```math
\begin{aligned}
\mathbb E_*G^2-L\sum W^2
&\gt \frac{50{,}000\cdot10}{2^{16}}\\
&\quad -5.2-2\cdot10^{-7}\\
&\gt 2.4 .
\end{aligned}
```

Restoring the common score factor, we obtain the promised strict inequality

```math
V_{\mathrm{delay}}
=\frac{\gamma^2}{L}\mathbb E_*G^2
\gt V_{\mathrm{imm}}+\frac{2.4\gamma^2}{L}.
```

## From the score to success

The reference law was used to compute a leading coefficient in one **fixed** block. For the actual test set $`x=P_R/P_B-1`$ per block. Under $`P_B`$ it has exactly zero mean. Since $`P_B/P_*=1+O_L(r^2)`$ uniformly on the finite transcript space,

```math
\begin{aligned}
|x|&=O_L(r^4),\\
\mathbb E_B x^2
&=r^8\gamma^2\mathbb E_*G^2+O_L(r^{10}).
\end{aligned}
```

Over $`\lfloor N/L\rfloor`$ independent blocks the variance sum tends to $`I=h^8 V_{\mathrm{delay}}`$. The largest increment vanishes, so the central limit theorem gives a centered normal limit of variance $`I`$ for the sum of increments. The sum of squared increments $`\sum x^2`$ converges in probability to $`I`$ by the same uniform bound. Taylor expansion gives

```math
\log\mathrm{LR}=\sum\log(1+x)
\ \Longrightarrow\ \mathcal N(-I/2,I).
```

Total variation equals $`\mathbb E_B(1-\mathrm{LR})_+`$, a bounded continuous test of the log likelihood. Integrating the normal limit gives equal-prior success $`\Phi(\sqrt I/2)`$. This is strictly above the immediate optimum for every fixed $`h\gt0`$.

The [chronological bound](converse.md) removes cross terms by conditioning on all earlier sites. Here the two selected axes depend on later outcomes, so that argument no longer applies.
