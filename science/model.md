# How much of the phase history reaches the receiver?

[Reading route](README.md) · [Derive the score](score.md) · [Build the tests](blocks.md)

## A source with two explanations

One source drifts on every clock tick. Another keeps its orientation exactly until a reset erases it. If both lose the same fraction of their first harmonic per tick, even ideal measurements on any two or three outputs have identical statistics. The distinction appears in how a phase difference winds **twice** around the circle.

Take $`0\lt q\lt1`$. Under the first law, add an independent wrapped normal step with variance parameter $`-2\log q`$. Under the second, use a zero step with probability $`q`$ and a uniform step otherwise. At nonzero integer frequency $`j`$ the respective Fourier coefficients are $`q^{j^2}`$ and $`q`$. The first harmonic across a gap of $`d`$ ticks is $`q^d`$ in both cases.

Suppose four qubits arrive at gaps $`p,j,t`$. The coherence between the strings 0011 and 1100 differs by

```math
\frac{r^4}{16} q^{p+t}(q^j-q^{4j})
```

in the reset state minus the diffusing state. The visibility $`r`$ is the length of the Bloch vector before averaging. Measuring this one coherence already distinguishes the sources. How much more can the receiver extract by using the entire stream?

## Experiment

A fair bit $`b`$ selects one of two **known**, fixed laws $`\mu_0,\mu_1`$ for independent phase increments. The starting angle is uniform, independent of the increments. All angles are taken modulo $`2\pi`$. At unit spacing the receiver gets the state

```math
\begin{aligned}
\rho_{b,N}&=\mathbb E_b\bigotimes_{i=1}^N R(\phi_i),\\
R(\phi)&=\tfrac12[I+r(X\cos\phi+Y\sin\phi)].
\end{aligned}
```

Here $`X,Y`$ are Pauli matrices and $`0\le r\le1`$ is known. The states are separable. Each individual marginal is maximally mixed. The receiver has stable local axes and knows site order, with no phase record, labeled resets, control of the source or access to purifications. The receiver must guess the bit on every run. Every supplied qubit counts.

* **Joint readout** allows any measurement of all outputs.
* **Immediate readout** measures one qubit before the next is available. Arbitrary positive operator-valued measures (POVMs), fresh local auxiliaries, classical randomness and unlimited classical feedback are allowed. Only classical information passes to the next step.
* **Delayed individual readout** may retain specified qubits unmeasured. The [two-qubit example](delay.md) never applies a joint measurement.

We charge sample count. The joint bound assumes ideal coherent operations within a block. We make no efficiency claim about compiling the required basis change or computing an exact likelihood.

## Which phase differences are visible?

Write $`c_{b,j}=\int e^{ij\theta}\,\mu_b(d\theta)`$. Assume the laws are symmetric under reflection, so the coefficients are real. Each dominates $`\delta U`$ as a measure for some common $`\delta\gt0`$, where $`U`$ is uniform on the circle. This allows atoms. In particular, $`|c_{b,j}|\le1-\delta`$ at every nonzero frequency.

Let $`k\ge1`$ be the first positive frequency where the coefficients differ. For $`1\le j\lt k`$ the common coefficients $`c_j`$ must be nonzero. Set $`u=c_{1,k}`$ and $`v=c_{0,k}`$. Define

```math
\begin{aligned}
D&=A^2\sum_{d\ge1}(u^d-v^d)^2,\\
A&=\prod_{j=1}^{k-1}\frac{c_j^2}{1-c_j^2}.
\end{aligned}
```

The empty product is one. The sum equals

```math
\frac{u^2}{1-u^2}+\frac{v^2}{1-v^2}
-\frac{2uv}{1-uv}.
```

In particular $`0\lt D\lt\infty`$. If a matched lower coefficient vanishes, a unit-step charge path cannot reach the differing harmonic without passing through that zero for at least one gap. In that case the entire output states coincide at every length. The [charge calculation](score.md) explains why.

## Sharp decision law

Let $`P_C(N,r)`$ be the optimal equal-prior success in class $`C`$, and let $`\Phi`$ be the standard normal cumulative distribution function. For fixed laws, fixed $`k`$ and $`h\gt0`$, take $`r=hN^{-1/(4k)}`$. Then

```math
\begin{aligned}
P_C(N,r)&\longrightarrow
\Phi\!\left(\frac{h^{2k}\sqrt{V_C}}2\right),\\
V_{\mathrm{joint}}&=2^{1-2k}D,\\
V_{\mathrm{imm}}&=2^{2-4k}D.
\end{aligned}
```

The same formulas hold whenever $`Nr^{4k}\to h^{4k}`$. At $`h=0`$ both limits are one half. At diverging $`Nr^{4k}`$ both tend to one. For the latter assertion, take any fixed large local amplitude and reduce visibility to it by independent depolarization, then let that amplitude increase.

For target success $`1/2\lt s\lt1`$, let $`N_C(r,s)`$ be the smallest sufficient length. Then as $`r\downarrow0`$,

```math
N_C(r,s)\sim
\frac{4[\Phi^{-1}(s)]^2}{V_C}\,r^{-4k}.
```

Indeed, ignore a suffix to see monotonicity in length. Round the right side multiplied by $`1\pm\eta`$ to integers. The two success limits strictly straddle $`s`$ for every $`0\lt\eta\lt1`$. Send $`\eta`$ to zero.

The ratio $`N_{\mathrm{imm}}/N_{\mathrm{joint}}`$ thus tends to $`2^{2k-1}`$. This is a sequence of fixed-order results. Neither the convergence rate nor the absolute budget is uniform in the harmonic order or the phase correlation time.

## Examples and scale

For the two sources above $`k=2`$. At $`q=1/3`$,

```math
D=\frac{92781}{50800640}.
```

For $`s=\Phi(1)`$, joint readout needs approximately $`17521\,r^{-8}`$ samples to leading order. Immediate readout needs approximately $`140168\,r^{-8}`$. The relative gain can coexist with a large absolute cost.

Any fixed order occurs. Start with the reset step law $`q\delta_0+(1-q)U`$. Add $`2a\cos(k\theta)\,U(d\theta)`$ to one law only, where $`0\lt2|a|\lt1-q`$. This changes just the coefficients at $`\pm k`$ and leaves a positive uniform component. For $`k=1`$ one can also compare uniform steps with diffusion. Then the ordinary pair correlations already carry the signal.

[Proof of the decision law](converse.md) · [What changes with delay](delay.md)

When both the phase steps and polarization vanish, see [the short-record result](cubic.md). The joint advantage persists there by a different argument.
