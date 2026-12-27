# Why the two tests are optimal

[Main theorem](model.md) · [Scores and errors](score.md) · [Attainability](blocks.md)

An arbitrary receiver can exploit correlations across the receiver's chosen block boundaries. To prove an upper bound, give it a sparse record of **actual** breaks in the phase process. Between these breaks we can bound a whole experiment by a classical one.

## Reveal a vanishing fraction of resets

For sufficiently large $`N`$, take $`\epsilon=1/\log N\lt\delta/2`$ and write

```math
\mu_b=\epsilon U+(1-\epsilon)\nu_b.
```

At each step toss an independent coin selecting the uniform component with probability $`\epsilon`$. Give the entire flag pattern to the receiver before any measurement. Marginalizing the flags recovers the original experiment exactly. Their law is identical under both hypotheses.

At a flagged step the new phase is uniform and independent of its past. Conditioned on the flags, the train is a product of segments with independent uniform starting angles and residual increment laws $`\nu_b`$. At nonzero frequency their Fourier coefficients are $`c_{b,j}/(1-\epsilon)`$. They retain the first mismatch and are bounded in modulus by a constant strictly below one. Primes below denote residual quantities. In particular $`D'\to D`$ by geometric domination.

With probability tending to one, the longest segment has length at most $`1+\lceil3\log^2 N\rceil`$ and there are at most $`1+2N/\log N`$ segments. Use a union bound on runs without a flag for the first assertion and binomial concentration for the second. Work conditionally on any such pattern. The estimates below are uniform, so averaging over flags does not change the limit. In particular the exceptional patterns cost at most their probability.

## An upper experiment for arbitrary joint measurements

On one segment write $`B_b=2^\ell\rho_b`$ for the normalized matrices with residual laws. The states are invertible since $`r\lt1`$. Diagonalize

```math
A=B_0^{-1/2}B_1 B_0^{-1/2}
```

with orthonormal eigenvectors $`e_j`$ and eigenvalues $`\lambda_j`$. Give the receiver a classical label drawn from

```math
p_j=\langle e_j|\rho_0|e_j\rangle
\quad\text{or}\quad \lambda_jp_j .
```

These two distributions, followed by the same preparation of $`\rho_0^{1/2}|e_j\rangle/\sqrt{p_j}`$, reproduce the corresponding quantum states exactly. Summing the weighted projectors gives $`\rho_0`$ for the first law and $`\rho_0^{1/2} A\rho_0^{1/2}=\rho_1`$ for the second. Applying this [reverse test](../references/related-work.md) independently per segment simulates the complete train even for an entangling measurement across all segments. The classical labels can only increase optimal success.

Use the exact equality

```math
A-I=B_0^{-1/2}(B_1-B_0)B_0^{-1/2}.
```

The spectral bound $`\|B_0-I\|=O(\ell r)`$ gives $`B_0^{-1/2}=I+O(\ell r)`$ in operator norm. Consequently

```math
A-I=r^{2k}D'_\ell+O((\ell r)^{2k+1}).
```

This expands the difference **after** subtracting the two backgrounds. No simultaneous eigenbasis is assumed. The conditional likelihood increment $`x=\lambda_j-1`$ is centered under law 0, bounded by $`C(\ell r)^{2k}`$, and has second moment

```math
\begin{aligned}
\mathbb E_0 x^2&=\tau(B_0(A-I)^2)\\
&=r^{4k}\big[\tau((D'_\ell)^2)
+O(r\ell^{4k+1})\big].
\end{aligned}
```

Here $`\tau`$ is normalized trace. The leading term inside the brackets is $`\ell V'_{\mathrm{joint}}+O(1)`$. Since the number of segments is sublinear and their lengths sum to $`N`$, the sum of conditional variances tends to $`h^{4k}V_{\mathrm{joint}}`$. The local error bound in [the likelihood calculation](blocks.md) still vanishes after summation for lengths of order $`\log^2 N`$. This proves the unrestricted upper bound.

## An upper bound for every immediate policy

Condition on the flags and all classical information preceding the segment, including any private random seed. On each path the POVM effect is a tensor product of one-site effects $`E_i`$, each selected using earlier outcomes. For continuous outcomes take the density with respect to the conditional trace measure. Zero-trace effects can be dropped.

Consider the reference distribution $`P_*`$ from an identity block divided by its dimension. Each site has conditional distribution $`\mathrm{Tr}(E_i)/2`$ in the discrete case. Define

```math
z_i=\frac{\mathrm{Tr}[E_i(X+\mathrm i Y)]}
{\mathrm{Tr}(E_i)} .
```

Positivity gives $`|z_i|\le1`$. Completeness gives $`\mathbb E_*[z_i\mid\mathcal F_{i-1}]=0`$, even when the selected measurement depends on the entire preceding transcript.

From the two orientations of the ladder words the segment's leading relative coefficient is $`d=2^{1-2k}\mathrm{Re}\,F`$, where

```math
F=\sum_I w'_I
\prod_{a=1}^k z_{i_a}
\prod_{a=k+1}^{2k}\overline{z_{i_a}} .
```

Conjugating the whole expression has no effect on its real part. We claim

```math
\mathbb E_*|F|^2\le\sum_I(w'_I)^2 .
```

Group by the final site $`j`$. Its summand is $`\overline{z_j}F_j`$ with $`F_j`$ measurable before $`j`$. Summands with distinct final sites are orthogonal by conditioning just before the later site. In a surviving square use $`|z_j|^2\le1`$, leaving $`\sum_j\mathbb E_*|F_j|^2`$. Each $`F_j`$ is a polynomial on the earlier sites with the last rank removed. At its new last rank all terms again use the same choice of conjugation. Iteration leaves precisely the sum of squared weights. This step uses the coincidence of site order and measurement order.

Taking a real part can only decrease the square. The [uniform conversion to actual probabilities](blocks.md) applies conditional on every preceding transcript, giving

```math
\begin{aligned}
\mathbb E_0[x^2\mid\mathrm{past}]
&\le r^{4k}\big[2^{2-4k}\sum_I(w'_I)^2\\
&\qquad +O(r\ell^{4k+1})\big].
\end{aligned}
```

Summing gives a pathwise bound on the predictable variance $`H_N\le J+o(1)`$, where $`J=h^{4k} V_{\mathrm{imm}}`$. The error bound is deterministic on the typical flag patterns and uniform over policies. It permits different strategies at every $`N`$.

## Why a variance ceiling suffices

An immediate receiver might toss a coin and use either only $`Z`$ or only $`X`$ measurements. The former have no signal. A deterministic limit of the accumulated variance for arbitrary strategies would therefore be too strong.

After seeing the transcript, append $`N`$ artificial signs. Under law 0 they are conditionally independent and fair. Under law 1 choose probabilities $`(1\pm a)/2`$ for the two signs, with

```math
a=\sqrt{(J-H_N)_+/N}.
```

This is a legitimate comparison experiment. The value $`H_N`$ is a known function of the path and the policy under law 0, and $`a\le1`$ for large $`N`$. Ignoring the signs recovers exactly the original transcript. Their increments are $`\pm a`$, so the new variance sum equals $`\max(H_N,J)=J+o(1)`$. The largest increment still vanishes. Apply the [likelihood limit](blocks.md) to this more informative experiment.

Its success tends to $`\Phi(\sqrt J/2)`$. The estimate holds along any sequence of policies and typical flag patterns, hence also for policies approaching the supremum. Together with the two attainable tests this proves the [sharp decision law](model.md).

[What fails when a qubit can wait?](delay.md)
