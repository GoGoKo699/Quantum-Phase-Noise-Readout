# Related work

[Main result](../README.md) · [Model and assumptions](../science/model.md)

When the first differing harmonic is $`k\ge 2`$, every measurement on fewer than $`2k`$ qubits has the same outcome law under both hypotheses. How much evidence can a receiver extract from all the overlapping sets of $`2k`$ qubits in one long record?

## What the phase model already gives

[Quantum Phase Drift Capacity, §§3–5](https://github.com/GoGoKo699/Quantum-Phase-Drift-Capacity/blob/3860b81d41bcd3fba95311e9a54c26d10156a725/science/model-and-blocking.md) gives the Fourier expansion in suffix charges and the exact factorization obtained by averaging over an independent phase in each block. Its [Theorem G1 and proof](https://github.com/GoGoKo699/Quantum-Phase-Drift-Capacity/blob/3860b81d41bcd3fba95311e9a54c26d10156a725/science/growing-diagnostics.md) construct laws matching through harmonic $`k-1`$ and identify the first distinguishing coherence on $`2k`$ carriers. The [drift versus reset calculation](https://github.com/GoGoKo699/Quantum-Phase-Drift-Capacity/blob/3860b81d41bcd3fba95311e9a54c26d10156a725/science/discrimination-and-depth.md) solves the four-carrier channel test and bounds the number of uses as the Brownian variance vanishes. The constraint is the entanglement depth of a chosen input. Even product inputs allow joint reception.

[Quantum Timestamped Entanglement](https://github.com/GoGoKo699/Quantum-Timestamped-Entanglement/blob/d5f33cc20b9e74f85641489830b40c5d382d5170/science/matched-phase-diagnostics.md) compares diffusion with a second process combining weaker diffusion and random $`\pi`$ jumps. It gives a four-herald test attaining the global optimum by local operations and classical communication between the two endpoints, and derives entanglement rates on a Poisson clock. Each endpoint can process several timestamps coherently.

Here the source supplies the mixed qubits. In the fixed-law result we hold the two step laws fixed and let the polarization $`r`$ vanish. The limiting equal-prior errors determine the leading constants in the $`r^{-4k}`$ sample counts. At the same target error, measuring each qubit on arrival takes asymptotically $`2^{2k-1}`$ times as many samples as joint reception, even with adaptive choice of measurements. The factor is eight for drift versus resets. At common first harmonic $`1/3`$, delaying two qubits strictly improves on immediate readout. The optimal buffered receiver remains open.

## Statistical and physical precedents

[Schwarz and van Enk](https://arxiv.org/abs/1102.4560) use pairwise swaps to detect source drift. For matched first harmonics even the complete pair state agrees at every lag. [Norris, Paz-Silva and Viola](https://arxiv.org/abs/1512.01575) use controlled qubit evolution to recover higher-order noise spectra. Here the receiver has access only to the emitted states.

[Liu et al., Theorem 2](https://arxiv.org/abs/2610.06786) obtain a limiting Fisher information ratio of $`9/2`$ for joint versus adaptive individual measurements of three photons at low visibility. They estimate closure phase for three telescopes within a common atmospheric stability window. The present test compares two stochastic laws across one dependent record.

[Carrasco, Hu and Ploberger](https://doi.org/10.3982/ECTA8609) study weak random variation of classical parameters. Their [working paper, Eqs. (2.7) and (3.2)–(3.3)](https://swh.princeton.edu/~erp/Econometrics/Old%20Pdfs/Carrasco.pdf) anticipates the weighted pair statistic and fourth-root scale of the fixed-axis $`k=1`$ case. For Boolean multireference alignment, [Abbe, Pereira and Singer, Eq. (11)](https://arxiv.org/abs/1701.07540) relate the high-noise error exponent to the first differing autocorrelation and its squared norm. These classical results motivate the dependence on correlation order. The comparison of receivers also requires a bound valid for every chronological measurement policy.

## Tools for the error bounds

[Hiai, Mosonyi and Ogawa](https://arxiv.org/abs/0707.2020) derive error exponents for fixed pairs of correlated spin chains. [Guţă and Kiukas](https://arxiv.org/abs/1402.3535) prove local asymptotic normality for a finite-dimensional isometric Markov model whose output rank stays bounded. The weak-polarization limit here involves two sequences of full-rank states with a common background of lower-order correlations.

[Matsumoto, Proposition 4.1 and §4.2](https://arxiv.org/abs/1010.1030) gives the reverse test. Two classical laws followed by the same state preparation reproduce the two segment states. Observing the classical label therefore bounds what any joint measurement can achieve.

[McLeish, Theorem 2.3, p. 621](https://doi.org/10.1214/aop/1176996608) gives the martingale central limit theorem for the normalized likelihood increments. After completing any shortfall in predictable variance in the upper bound, the largest absolute increment vanishes under a deterministic bound and the sum of squared increments converges in probability to one. This step converts the variance comparison into a testing risk.

[Structured bibliography](references.bib) · [Textbook bridge](../learning/BRIDGE.md)

## Vanishing step size

The [prescribed train expansion](https://github.com/GoGoKo699/Quantum-Phase-Drift-Capacity/blob/49fb5faf29e0f3b88df2e7e1e4dd5bddaaff2720/science/weak-train.md) transfers the phase-channel comparison to weak carriers. It controls the entire remainder in normalized trace. This account derives the chronological bound, a collective phase measurement and the limiting absolute scores. The fixed-law theorem does not cover the diverging correlation time.

[Guţă and Kahn](https://arxiv.org/abs/quant-ph/0512075) study local asymptotic normality of independent identical qubits. Here the phase law couples the sites after averaging. The [bin argument](../science/continuous.md) takes the tracial limit directly for the measurement objective. It needs no equivalence of the full quantum and classical experiments.

## Distinguishing matched spectra near vacuum

The [single-emission analysis](https://github.com/GoGoKo699/Quantum-Drift-Readout/blob/2d0056747324cfbbcf2f173f304373069bf70e21/science/immediate.md)
controls a POVM by comparison with the diagonal input. That experiment has
different first harmonics. The [new quartet calculation](../science/quartets.md)
combines the pure conditional input with matched first harmonics and fixed
reset probability. [Tsang](https://arxiv.org/abs/1108.1829) compares measurements
of spatial mutual coherence for two thermal modes.
