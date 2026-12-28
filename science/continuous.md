# The full score in the limit

[Short-record theorem](cubic.md) · [Ladder words](score.md) · [Experiment](model.md)

The half-train test proves a separation. We now keep every quartet to characterize the leading coefficients and strengthen the bound. We first state the formulas, then justify the passage from finite measurements to the limit.

## A fourth-order functional

Write $`Z=X+\mathrm iY`$ for two independent standard real Brownian motions combined into one complex process on the unit interval. These variables describe the tracial measurement calculation. They are unrelated to the source's hidden Brownian phase. For a continuous square-integrable planar martingale $`M`$ starting at zero, in complex notation define

```math
K(M)=\frac18\,\mathrm{Re}
\int_{a\lt b\lt c\lt d}(c-b)\,
dM_a\,dM_b\,d\overline M_c\,d\overline M_d .
```

The integral is ordered on $`[0,1]`$, with earlier variables integrated first in the Itô sense. The formulas for the [two coefficients](cubic.md) are

```math
\begin{aligned}
c_{\mathrm{joint}}&=\tfrac38\,\mathbb E|K(Z)|,\\
c_{\mathrm{imm}}&=\tfrac38\sup_M\mathbb E|K(M)|.
\end{aligned}
```

The supremum allows arbitrary filtered probability spaces and continuous planar martingales with matrix bracket density positive semidefinite and of trace at most one almost everywhere. The bracket of the two real coordinates of $`Z`$ has density $`I_2`$, of trace two. Measuring independently in either $`X`$ or $`Y`$ Pauli bases with fair classical coins realizes the limit $`Z/\sqrt2`$ for the immediate score. Using the sign of that score for the decision gives $`c_{\mathrm{joint}}/4`$ by homogeneity. An optimum over all adapted controls is unnecessary for the strict comparison.

## Two linear functions of time

The complex quadratic variation $`[Z,Z]`$ vanishes. Writing the middle gap as the length of the interval between the second and third times factors the ordered integral at a cut. The ordered pair before the cut integrates to $`Z_t^2/2`$ and the conjugate pair after it to $`\overline{(Z_1-Z_t)}^2/2`$. Equivalently apply this identity to step sums and take mean-square limits. Thus

```math
K(Z)=\frac1{32}\mathrm{Re}\int_0^1
Z_t^2\,\overline{(Z_1-Z_t)}^2\,dt.
```

Project onto the two real functions $`h_\pm(t)=(1\pm\sqrt3(1-2t))/2`$. They are orthogonal, each of squared norm one half. Consequently $`z=\int h_+\,dZ`$ and $`w=\int h_-\,dZ`$ are independent circular Gaussians of mean squared magnitude one, and $`Z_1=z+w`$. With $`u=\sqrt3\,t(1-t)`$, regression gives

```math
\begin{aligned}
\mathbb E[Z_t\mid z,w]&=(t+u)z+(t-u)w,\\
\mathbb E[Z_1-Z_t\mid z,w]&=(1-t-u)z+(1-t+u)w.
\end{aligned}
```

Multiply by the bounded sign of $`\cos(2(\arg z-\arg w))`$ before averaging. The residual Gaussian is independent of the two projected coordinates. Every term containing it has degree below four in those coordinates. Integrating the angles removes all such terms, and all degree-four terms except $`z^2\overline w^2`$ and $`w^2\overline z^2`$. For each retained real part the signed mean is $`2/\pi`$ by the radial normalization. Their total coefficient under the time integral is

```math
\begin{aligned}
&\int_0^1 [(t+u)^2(1-t+u)^2+(t-u)^2(1-t-u)^2]\,dt\\
&\quad=\int_0^1 (8q^2+12q^3+18q^4)\,dt
=\frac8{21},\qquad q=t(1-t).
\end{aligned}
```

Since the absolute moment dominates the signed expectation,

```math
c_{\mathrm{joint}}\ge
\frac3{256}\frac2\pi\frac8{21}
=\frac1{112\pi}.
```

The projection is an inequality for the limiting trace norm. At finite size the sign measurement of $`J_N`$ realizes the leading joint objective. No classical observer sees both Pauli coordinates on a single site.

## Why the limits exist at fixed time

Here are the approximation details for the optimal success at each fixed $`T\gt0`$ and for the leading coefficient. They avoid inferring an absolute moment from unbounded polynomial moments alone.

### Reduce to finitely many time bins

Use the normalized density difference from [the expansion](cubic.md). The contribution of degrees above $`D`$ has squared tracial norm at most $`\sum_{m\gt D}T^m/m!`$, since both phase multipliers lie in the unit interval. For any measurement the map sending a Hermitian input $`A`$ to the relative coefficient $`\mathrm{Tr}(E_y A)/\mathrm{Tr}(E_y)`$ contracts tracial mean square into mean square under the tracial outcome law. Apply Cauchy–Schwarz in each normalized effect and sum using completeness. This also bounds the change of the expected absolute score for every adaptive policy. Taking the supremum preserves the error bound.

At fixed degree $`m`$, factor $`N^{-m/2}`$ out of each word's coefficient. The remaining factors are $`(N\kappa)^{m/2}`$ times differences of exponentials of linear combinations of normalized gaps, with $`N\kappa\to T`$. They converge uniformly to continuous kernels on the ordered simplex. Divide time into $`b`$ equal bins. Delete words with repeated bins and replace the remaining time arguments by the left endpoints. At most $`O_m(N^m/b+N^{m-1})`$ supports are deleted. Orthogonality makes the squared error from deletion $`O_{m,T}(1/b+1/N)`$. Uniform continuity handles the replacement. The same argument applies to $`J_N`$ alone.

We are left with fixed Hermitian polynomials, each monomial using at most one variable in each bin. The variables are the bin sums of Pauli $`X,Y`$ divided by $`\sqrt N`$ for joint measurement, or the real and imaginary parts of the corresponding sums of the observed $`z_i`$ for immediate measurement. Each ladder carries a factor one half. The two conjugate orientations therefore give $`2/2^4=1/8`$ in $`K`$. For either class the optimal final sign gives the absolute first moment. The same bin approximations converge to the ordered stochastic integral for the quartic kernel, uniformly over the allowed bracket densities by iterating the Itô isometry.

### Joint readout

For each fixed bin replace either normalized Pauli sum $`S`$ by $`\sin(\eta S)/\eta`$. The tracial root mean square cost is $`O(\eta^2)`$ by the bounded sixth moments of normalized sums of fair signs. Different bins are tensor factors, so telescoping each monomial keeps this bound for the fixed polynomial. The same estimate holds for Gaussian increments.

At fixed $`\eta`$ all replaced variables have bounded operator norm. For any fixed product of exponentials of the original sums, factor the trace over sites. In one bin, let $`a,b'`$ be the total frequencies multiplying the two coordinates across the product. The one-site factor is

```math
1-\frac{a^2+(b')^2}{2N}+O(N^{-3/2})
```

because both single Pauli traces and the mixed trace vanish. Raising to the bin size gives the characteristic function of two independent real Gaussian increments, each of variance the bin length. Expanding the sines in exponentials gives convergence of all polynomial moments of the bounded replacements. Approximate absolute value uniformly by polynomials on their bounded spectral interval. Now remove the replacements. This proves convergence of the normalized trace norm to the Gaussian absolute moment.

### Immediate readout

Under the tracial law identify $`z_i`$ with a real two-vector. Define the interpolated partial sum $`M_N`$ and predictable covariance sum $`A_N`$ by their grid values

```math
M_N(j/N)=N^{-1/2}\sum_{i\le j}z_i,\qquad
A_N(j/N)=N^{-1}\sum_{i\le j}\mathbb E_*[z_i z_i^{\mathsf T}\mid\mathcal F_{i-1}].
```

The vectors are bounded martingale differences. The covariance paths have positive semidefinite slopes with trace at most one. Conditional exponential bounds for bounded differences give uniformly bounded moments of every fixed order for the sums, and fourth moments of increments bounded by a constant times squared time length (use linear interpolation inside a mesh step). Thus the paths are jointly tight.

Along any convergent subsequence, $`M`$ and $`MM^{\mathsf T}-A`$ are martingales. Indeed test the grid identities against bounded continuous functions of finitely many earlier values, round down to grid times and pass to the limit by uniform integrability. The slope constraint passes to increments of $`A`$, hence to its almost-everywhere derivative. This gives the upper bound for any sequence of nearly optimal policies, since the absolute bin polynomial also has uniformly bounded higher moments.

Conversely, let $`H`$ be the predictable positive square root of the bracket density of an admissible $`M`$ (use backward differences for a predictable version). Represent $`M=\int H\,dW`$ with planar Brownian motion $`W`$. For singular $`H`$, integrate its pseudoinverse against $`M`$ and add independent Brownian noise projected on the kernel. The result has identity bracket and is Brownian by the continuous martingale characterization. Multiplying back by $`H`$ recovers $`M`$, since the omitted component has zero bracket.

Approximate $`H`$ in mean square by finite-valued predictable steps on deterministic subdivisions refining the bins. Simple predictable processes are dense, and projection onto the Frobenius unit ball preserves the constraint. Itô isometry and uniform higher moments imply convergence of the bin payoff. For a fixed such step process the following simulation realizes its limiting law.

1. At each subdivision start, sample the next matrix from its conditional distribution given earlier matrices and Brownian increments. These kernels exist on finite-dimensional spaces. Fresh coins suffice. The next Brownian increment is independent of this past and of the matrix.
2. For matrix columns $`h_1,h_2`$ and $`n`$ sites in the subdivision, devote $`\lfloor n|h_r|^2\rfloor`$ sites to each nonzero column direction. Use the projective equatorial measurement along that direction. It gives a fair signed unit vector at normalized trace. Ignore remaining sites. The squared lengths sum to at most one.
3. Convert each standardized sign sum into a standard Gaussian for conditioning the next matrix. Randomize uniformly across its cumulative distribution jump and apply the inverse standard normal cumulative distribution function. Use an independent Gaussian if the count is zero. Scale by the square root of the subdivision length. These simulated increments have exactly the required conditional law. By the central limit theorem and quantile convergence, the standardized sign sum differs from its coupled Gaussian by a quantity tending to zero in probability whenever the column is nonzero.

There are finitely many matrix values and subdivisions. Thus the actual normalized sums converge to the simulated stochastic integral at bin boundaries, with uniform integrability for the payoff. The simulation is designed under the tracial law, which suffices because the score already includes the physical density difference. It is a valid sequence of classical feedback policies and never uses a phase record. This proves the reverse bound for the supremum.

Finally remove the bins and degree cutoff using the uniform errors. The fixed-$`T`$ limits exist. Applying the same proof to $`J_N`$ and the uniform $`O(T^4)`$ remainder gives the claimed small-time expansions in the stated order.

[Back to the finite separation](cubic.md)
