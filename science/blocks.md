# Two tests and their limiting accuracy

[Model](model.md) · [Block score](score.md) · [Optimality](converse.md)

Take consecutive blocks of length $`\ell=\lfloor\log N\rfloor`$ for sufficiently large $`N`$. Ignore the last incomplete block. The receiver uses an independent random azimuth per block, measures a suitable observable, and combines classical records from different blocks. The azimuth removes the shared starting phase across a cut. It preserves every balanced coherence inside the block.

## Cutting the stream exactly

Rotate each block by its own uniform angle about the $`Z`$ axis and forget that angle. Equivalently rotate its measurement apparatus. Conditional on all physical increments and the original phase, the rotated initial angles are independent uniforms. The increments inside disjoint blocks are independent under each hypothesis. Thus each rotated block has the original marginal and the blocks are exactly independent given the hypothesis.

One may use a uniform grid of $`\ell+1`$ rotations instead. In the matrix expansion all uncompensated total charges have magnitude between one and $`\ell`$ and average to zero on this grid. The immediate test can draw a single classical setting at the start of each block.

## Readout and decision

* **Joint.** Form $`D_\ell`$ from the two known laws as in the [score calculation](score.md). Choose an orthonormal eigenbasis and measure in that basis. The observable is a sum of transitions, including transitions that share sites. A sequence of measurements of the individual terms can disturb later terms.
* **Immediate.** Measure every qubit in the rotated $`X`$ basis and retain the string of signs. This uses no coherent storage across arrivals.

In either case let $`p_b(y)`$ be the probability of the resulting label or sign string on one block. These probabilities follow from the known $`\rho_{b,\ell}`$ by the Born rule. Sum $`\log(p_1(y)/p_0(y))`$ over blocks. Guess 1 if the sum is positive and 0 otherwise. One may use the exact block likelihood even when its evaluation is expensive. The leading score determines the **choice of measurement**. The exact likelihood takes care of background terms that the two laws share.

Any diverging block length at most logarithmic gives the same joint limit. Thus one need not retain a fixed fraction of the stream. This is a sufficient memory bound. It does not prove that growing storage is necessary.

## A likelihood calculation used in both directions

Under law 0 let $`x_j`$ be the conditional probability ratio for the next record minus one. Include retained classical settings in the history. Integrate out the discarded block rotations before forming these ratios. All the ratios below have common support for sufficiently small $`r`$. With $`\mathcal F_{j-1}`$ the past record,

```math
\begin{aligned}
\mathbb E_0(x_j\mid\mathcal F_{j-1})&=0,\\
H_N&=\sum_j\mathbb E_0(x_j^2\mid\mathcal F_{j-1}).
\end{aligned}
```

Suppose $`|x_j|\le b_N\to0`$ deterministically, $`H_N`$ is uniformly bounded, and $`H_N\to J`$ in probability. The difference between the sum of realized squares and $`H_N`$ is a martingale sum with second moment at most $`b_N^2\mathbb E_0 H_N`$. Hence the realized squares also sum to $`J+o_P(1)`$.

For $`J\gt0`$, apply [McLeish's martingale central limit theorem](../references/related-work.md) to $`x_j/\sqrt J`$. The maximum is uniformly bounded in mean square and tends to zero, and the sum of normalized squares tends to one. For $`J=0`$, use the second moment of the sum directly. Taylor expansion now gives, under law 0,

```math
\begin{aligned}
Z_N&=\sum_j\log(1+x_j)\\
&=\sum_j x_j-\tfrac12\sum_j x_j^2+o_P(1)\\
&\Longrightarrow\mathcal N(-J/2,J).
\end{aligned}
```

Indeed, the absolute cubic remainder is bounded by a constant times $`b_N\sum_j x_j^2`$. The optimal equal-prior success on these records is

```math
\frac{1+\mathbb E_0(1-e^{Z_N})_+}{2}.
```

The integrand is bounded and continuous. In the normal limit the probability below zero is $`\Phi(\sqrt J/2)`$. Weighting by $`e^Z`$ shifts the mean to $`J/2`$, giving mass $`\Phi(-\sqrt J/2)`$ below zero. Their difference is the limiting total variation. Success tends to $`\Phi(\sqrt J/2)`$, also at zero by continuity.

## Apply the calculation to the two tests

Let $`P_*`$ be the outcome distribution of a maximally mixed block. For a nonzero effect $`E_y`$ define

```math
d_y=\frac{\mathrm{Tr}(E_yD_\ell)}
{\mathrm{Tr}(E_y)}.
```

The [operator bounds](score.md) imply uniformly in the outcome

```math
\begin{aligned}
p_0/P_* &=1+O(\ell r),\\
(p_1-p_0)/P_* &=r^{2k}d_y+O((\ell r)^{2k+1}),\\
|d_y|&\le 2\ell^{2k}.
\end{aligned}
```

Here and below probability ratios denote densities when needed. Dividing by the first line gives $`|x|\le C(\ell r)^{2k}`$. Squaring and integrating with respect to law 0 gives

```math
\mathbb E_0 x^2=r^{4k}\left[
\mathbb E_* d_y^2+O(r\ell^{4k+1})
\right].
```

For the joint basis $`d_y`$ is the corresponding eigenvalue. For the individual signs it is the parity sum in the score calculation. In either case its second moment is $`\ell V_C+O(1)`$ by the translation count. The total endpoint loss in the variance sum is $`O(Nr^{4k}/\ell)`$. Even if the number of records is bounded crudely by $`N`$, the summed remainder is $`O(Nr^{4k+1}\ell^{4k+1})=o(1)`$ on the stated scale.

The discarded tail is shorter than $`\ell`$, so $`H_N\to h^{4k}V_C`$. This proves both [claimed success probabilities](model.md) are attainable. The same argument permits fixed blocks, with $`V_C`$ replaced by the exact second moment per site of the fixed-block score. This version is useful for the [delayed receiver](delay.md).

[Next, bound all measurements including adaptive policies](converse.md)
