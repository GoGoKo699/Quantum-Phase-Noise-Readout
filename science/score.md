# The first surviving coherence

[Experiment](model.md) · [Readout schemes](blocks.md) · [Upper bounds](converse.md)

Each off-diagonal factor contributes one power of visibility and one unit of phase. To probe harmonic $`k`$ the units have to accumulate, then cancel. This selects the matrix elements that will carry the leading signal.

## From sites to gaps

Set $`T_+=|1\rangle\langle0|`$ and $`T_-=T_+^\dagger`$. Then

```math
2R(\phi)=I+r(e^{i\phi}T_++e^{-i\phi}T_-).
```

Expand $`B_b=2^\ell\rho_{b,\ell}`$ on a contiguous block of length $`\ell`$. A term chooses $`m`$ distinct sites in increasing order $`i_1,\ldots,i_m`$ and signs $`s_a=\pm1`$. The operators on unchosen sites are identities. Put $`d_a=i_{a+1}-i_a`$ and $`S_a=\sum_{j\le a}s_j`$.

A uniform initial phase forces $`S_m=0`$. For such a word each increment in gap $`a`$ has multiplier $`-S_a`$, the charge to its right. Independence and reflection symmetry give the coefficient

```math
r^m\prod_{a=1}^{m-1}c_{b,|S_a|}^{d_a}.
```

This [phase-channel identity](../references/related-work.md) applies at every gap. Taking a partial trace simply forbids charged factors on discarded sites. A walk returning to zero cannot reach absolute height $`k`$ with fewer than $`2k`$ steps. At equality the first $`k`$ signs must be identical and the last $`k`$ opposite. Both processes therefore have **identical reduced states** on fewer than $`2k`$ sites, including nonconsecutive selections. A zero lower coefficient would kill every path reaching the first differing frequency, even in higher degrees.

For each ordered set $`I`$ of $`2k`$ sites let $`T_I`$ denote the word with the positive run first. Let $`m_a=\min(a,2k-a)`$ and define

```math
\begin{aligned}
w_I&=(u^{d_k}-v^{d_k})
\prod_{a\ne k} c_{m_a}^{d_a},\\
D_\ell&=\sum_I w_I(T_I+T_I^\dagger).
\end{aligned}
```

Thus $`B_1-B_0=r^{2k}D_\ell`$ to leading order. Taking every gap equal to one shows a nonzero coefficient on exactly $`2k`$ sites for $`r\gt0`$. Terms of higher degree cannot cancel it on this reduced state.

## The two normalizations

Write $`\tau(H)=2^{-\ell}\mathrm{Tr}(H)`$. Different supports are orthogonal for this trace because each ladder matrix has trace zero. The two orientations on a given support are orthogonal in the Hilbert–Schmidt inner product, and $`\tau(T_I^\dagger T_I)=2^{-2k}`$. Consequently

```math
\tau(D_\ell^2)=2^{1-2k}\sum_I w_I^2.
```

In a product of $`X`$ eigenstates with signs $`x_i`$, the diagonal entry of $`D_\ell`$ is

```math
2^{1-2k}\sum_I w_I\prod_{i\in I} x_i.
```

Under the maximally mixed state these signs are independent and fair, so distinct parity products are orthogonal. The second moment of the diagonal is $`2^{2-4k}\sum_I w_I^2`$. Thus the ratio of leading energies is exact even in a finite block containing an informative tuple. The [converse](converse.md) proves that adaptive measurement on arrival cannot recover the missing factor.

## Why all tuples count

Let $`s=\sum_a d_a`$ be the span and write $`w(d)`$ for the weight at these gaps. A block contains $`(\ell-s)_+`$ translations, with $`x_+=\max(x,0)`$. Geometric summation gives

```math
\begin{aligned}
\sum_d w(d)^2&=D,\\
0\le \ell D-\sum_I w_I^2
&\le\sum_d s\,w(d)^2\lt\infty.
\end{aligned}
```

Each gap is a positive integer. Each lower harmonic occurs twice and the central gap once, giving [the stated product](model.md). The rightmost bound is uniform when all nonzero-frequency coefficients stay below a fixed constant less than one in modulus, for fixed $`k`$. Keeping only consecutive tuples loses a nonvanishing fraction of the energy whenever some other weights are nonzero.

## A local expansion with a uniform error

On a fixed support of size $`m`$ the tensor of the equatorial Pauli operators has norm one before averaging. The degree contribution is therefore bounded by $`\binom{\ell}{m}r^m`$ in operator norm. For $`\ell r\le1/2`$ this yields

```math
\begin{aligned}
\|B_b-I\|&=O(\ell r),\\
\|D_\ell\|&\le2\ell^{2k},\\
\|B_1-B_0-r^{2k}D_\ell\|
&=O((\ell r)^{2k+1}).
\end{aligned}
```

These conservative bounds suffice on blocks of polylogarithmic length. They also hold after taking the expectation in **any** normalized positive effect. This uniformity matters when some measurement outcomes have tiny probability.

The full train can be very far from maximally mixed. For $`k\ge2`$ measure $`(X\otimes X+Y\otimes Y)/2`$ on disjoint adjacent pairs. Its mean is $`r^2c_1/2`$ under either source and zero under white noise. These outcomes are independent because the observable is invariant under common rotations and each pair uses a distinct increment. At fixed positive local amplitude $`\sqrt N r^2\to\infty`$. Thus even this simple test separates either source from white noise with vanishing error. Treating the entire train as a perturbation of white noise would miss the common background.

[Next, turn the block score into a decision](blocks.md)
