# A cubic advantage in a short phase record

[Experiment](model.md) · [Limit and sharper bound](continuous.md) · [Finite checks](../verification/README.md)

In a short record most of the phase is shared. The two sources have identical pair correlations. The first difference uses four times, and the size of that difference grows with the gap between the middle two. A joint receiver can compare the second harmonic of the phases of two halves of the record. This one comparison already separates the receivers.

## The result

Use the [same receiver rules](model.md), but now change both known step laws with the visibility. A hidden uniform initial angle is followed either by independent centered Gaussian steps of variance $`\kappa`$ modulo $`2\pi`$, or by holding the phase with probability $`e^{-\kappa/2}`$ and otherwise resetting to an independent uniform angle at each step. Priors are equal. Conditional on the path the only inputs are independent qubits

```math
\tfrac12[I+\sqrt\kappa(X\cos\phi_i+Y\sin\phi_i)].
```

Take $`N=\lfloor T/\kappa\rfloor`$. For joint measurements and for immediate adaptive measurements, let $`P_C`$ denote optimal success. Then

```math
\begin{aligned}
\lim_{\kappa\downarrow0}P_C
 &=\tfrac12+c_C T^3+O(T^4)
 \quad(T\downarrow0),\\
\frac{c_{\mathrm{joint}}}{4}
 &\le c_{\mathrm{imm}}\le\frac1{128\sqrt{10}},\\
c_{\mathrm{joint}}&\ge\frac1{112\pi}.
\end{aligned}
```

In particular, both advantages are cubic and the joint coefficient is strictly larger. The [limit proof](continuous.md) gives the full-score formula, the lower bound for immediate readout and the sharper joint bound. Below, the simpler joint coefficient $`1/(128\pi)`$ suffices since $`\pi^2\lt10`$. That separation also holds using lower and upper limits alone. The optimal adaptive control and the numerical values of the optimal coefficients are unresolved.

The [fixed-law factor of eight](model.md) concerns a different order of limits. Here the first harmonic tends to one. The fixed-law proof's sparse, independently flagged segments need a uniform component bounded away from zero. Its normal likelihood curve need not describe this record.

## One observable for every quartet

Use $`L=(X+\mathrm iY)/2=|0\rangle\langle1|`$ and normalized trace $`\tau=2^{-N}\mathrm{Tr}`$. With identity on unused sites, set

```math
\begin{aligned}
W_{ijkl}&=L_iL_jL_k^\dagger L_l^\dagger+\mathrm{h.c.},\\
J_N&=N^{-3}\sum_{i\lt j\lt k\lt l}(k-j)W_{ijkl}.
\end{aligned}
```

The [weak-train expansion in Quantum Phase Drift Capacity](https://github.com/GoGoKo699/Quantum-Phase-Drift-Capacity/blob/49fb5faf29e0f3b88df2e7e1e4dd5bddaaff2720/science/weak-train.md) gives

```math
2^N(\rho_{\mathrm R}-\rho_{\mathrm B})
=\tfrac32(N\kappa)^3 J_N+E,\qquad
\tau(E^2)=O(T^8).
```

Indeed the [charge path](score.md) of absolute heights 1, 2, 1 has multiplier difference $`e^{-\kappa(l-i)/2}(1-e^{-3\kappa(k-j)/2})`$. Four factors of visibility supply $`\kappa^2`$. The other balanced patterns of degree four never reach height two. The linearization costs $`O(\kappa^2 T^2)`$ per quartet. All words are orthogonal in normalized trace, and the squared tail from degrees $`m\ge6`$ is bounded by $`\sum_{m\ge6}m^4T^{m+2}/m!`$. This controls all overlaps even when $`N\sqrt\kappa`$ diverges.

A signed decision $`H`$ guesses reset on the positive outcome, with effects $`(I\pm H)/2`$. Its success is

```math
\tfrac12+\tfrac38(N\kappa)^3\tau(HJ_N)+O(T^4).
```

Cauchy–Schwarz makes the error uniform for every contraction $`H`$. Jointly the spectral sign of $`J_N`$ attains $`\tau|J_N|`$ in this expression. Individual quartet signs need not commute. The squared norm is known exactly,

```math
\tau(J_N^2)=\frac{G_N}{8N^6},\qquad
G_N=\sum_{i\lt j\lt k\lt l}(k-j)^2
=\binom{N+2}6+\binom{N+1}6.
```

Indeed a middle gap of size $`d`$ permits $`\binom{N-d}3`$ choices. Summing with $`d^2`$ gives the formula by convolution, or by using $`\sum_{d\ge1}d^2x^d=x(1+x)/(1-x)^3`$. Thus $`G_N/N^6\to1/360`$. The second moment gives an upper bound on the absolute moment. A lower bound requires a test.

## All immediate measurements

Under the tracial reference distribution, write $`z_i=\mathrm{Tr}(E_i(X+\mathrm iY))/\mathrm{Tr}(E_i)`$ for the observed one-site effect chosen using the transcript so far. Include all classical coins. Positivity gives $`|z_i|\le1`$, completeness gives conditional mean zero, and effect densities handle general outcome spaces. The conditional score of $`J_N`$ on the transcript is

```math
\frac{\mathrm{Re}\,F_N}{8N^3},\qquad
F_N=\sum_{i\lt j\lt k\lt l}(k-j)
z_i z_j\overline{z_kz_l}.
```

This reference measure exactly contracts the density **difference**. No approximation of either physical law by independent outcomes is needed. Any last classical decision gives at most the expected absolute score. Group terms by final site. The last conjugated variable multiplies an earlier measurable sum. Cross terms between different final sites vanish by conditioning before the later one. In each surviving square bound that variable's squared magnitude by one. Repeat at the third, second and first ranks, as in the [chronological bound](converse.md). This proves $`\mathbb E_*|F_N|^2\le G_N`$, uniformly even for policies changing with $`N`$. Hence

```math
c_{\mathrm{imm}}\le\frac{3}{64\sqrt{360}}
=\frac1{128\sqrt{10}}.
```

The argument uses arrival order. It does not cover holding qubits and choosing their measurement axes after seeing future outcomes.

## An explicit joint measurement

Cut the train into consecutive halves of sizes $`m,n`$ differing by at most one. On each half measure phase in its total-spin ladders, using the same axes on the two halves. Guess reset when $`\cos(2(\alpha-\beta))`$ is positive for the two outcomes. The rule is invariant under a common change of phase origin.

Here are details for $`m`$ spins. In the spin basis $`|s,u,a\rangle`$, $`a`$ indexes multiplicity and $`u=-s,\ldots,s`$. Choose the usual positive ladder coefficients for $`S_+=\sum_i L_i`$. Use the phase POVM with density relative to $`d\alpha/(2\pi)`$

```math
M_\alpha=\sum_{s,a}|v_{s,a}\rangle\langle v_{s,a}|,\qquad
|v_{s,a}\rangle=\sum_{u=-s}^s e^{\mathrm i u\alpha}|s,u,a\rangle.
```

Fourier integration gives the identity. The density is permutation invariant because it acts identically on multiplicity copies. Its normalized trace is one. Thus under normalized trace the two angles are independent uniforms. For any distinct pair in this half,

```math
\tau_m(M_\alpha L_i L_j)=b_m e^{-2\mathrm i\alpha},
\qquad b_m=\frac{\tau_m|S_+^2|}{m(m-1)}.
```

Sum over the ordered pairs to obtain $`S_+^2`$. Each nonzero two-step ladder coefficient is positive, giving the stated trace of the absolute value. To estimate it set $`a_u^2=(s-u)(s+u+1)`$. Under normalized trace the average of $`a_u^2`$ is $`m/2`$ by expanding $`S_+^\dagger S_+`$, and the average of $`u^2`$ is $`m/4`$. Below the top rung,

```math
|a_u a_{u+1}-a_u^2|\le |a_{u+1}^2-a_u^2|=2|u+1|.
```

At the top both products vanish. Thus $`\tau_m|S_+^2|=m/2+O(\sqrt m)`$ and $`b_m\sim1/(2m)`$.

Quartets wholly on one side have zero relative frequency. A one-three split has frequency one. The decision has neither component. A two-two split contributes $`2b_m b_n`$ times the mean absolute double cosine $`2/\pi`$. For such splits the average middle gap is $`(N-1)/3`$, by averaging the maximum of two left sites and minimum of two right sites. Consequently

```math
\tau(HJ_N)=
\frac{4 b_m b_n}{\pi N^3}
\binom m2\binom n2\frac{N-1}3
\longrightarrow\frac1{48\pi}.
```

Multiplying by $`3/8`$ gives $`1/(128\pi)`$. This protocol uses only the received train and classical comparison of the two phases. It requires coherent processing within each half. It makes no claim of minimal storage or efficient gate synthesis.

[Continue to the full coefficient and a larger gap](continuous.md)
