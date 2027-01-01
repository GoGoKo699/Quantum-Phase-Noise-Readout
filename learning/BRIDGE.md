# From state discrimination to a drifting source

[Project](../README.md) · [Milestones](MILESTONES.md) · [Experiment](../science/model.md)

The starting point is John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), 2018 author-hosted manuscript. Use the measurement and discrimination sections first. Add fidelity for the short record.

| Read | Take into the project |
| --- | --- |
| [Chapter 2, sections 2.3.1–2.3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | Associate each classical result with a positive effect. Effects sum to the identity. |
| [Chapter 3, section 3.1.1, Theorem 3.4](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) | Use the Holevo–Helstrom theorem to identify optimal success for a given pair of states. |

[Chapter 3, section 3.2, Theorem 3.33](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) relates fidelity to trace distance. For two equatorial states of the same visibility, use their angle difference to evaluate squared fidelity. Multiplying it along a trajectory gives the [common-phase bound](https://github.com/GoGoKo699/Quantum-Phase-Drift-Capacity/blob/main/science/weak-train.md).

## What the two states represent

In the book, Alice chooses one of two density operators with a specified prior. Here the prior is one half. Alice chooses a **law** for the entire phase path. Averaging over that path gives Bob one of the two operators $`\rho_{0,N},\rho_{1,N}`$. Averaging each site separately would instead produce a maximally mixed state under either law and erase the question.

For an arbitrary joint measurement the textbook optimum is

```math
P_{\mathrm{joint}}=
\tfrac12+\tfrac14\|\rho_{1,N}-\rho_{0,N}\|_1 .
```

For a specified classical record replace the trace norm by the sum of absolute probability differences. This yields half of one plus total variation. The hard part is evaluating those distances as the source gets weaker and the record gets longer.

## A four-qubit calculation to carry through the proof

For the drift and reset comparison at four consecutive sites, let $`a=0011`$, $`b=1100`$ and

```math
t=\frac{r^4}{16}q^2(q-q^4).
```

The only different entries are $`t`$ in positions $`(a,b)`$ and $`(b,a)`$ of the reset-minus-diffusion difference. On this two-dimensional subspace the eigenvectors are the symmetric and antisymmetric combinations. They have eigenvalues $`t`$ and $`-t`$. Hence the joint success is $`1/2+t/2`$.

What if all four qubits are read in the same equatorial basis? Each of the 16 sign strings has a probability difference of magnitude $`t/8`$, with sign given by its parity. Their absolute differences sum to $`2t`$ as well. **For this single quartet the simple sign test already attains the joint success.**

Why is there a factor of eight on a long stream? For many weak records the relevant quantity becomes the second moment of the relative probability difference. Under the identity reference each joint eigenvector has probability $`1/16`$. Only two contribute, each with absolute probability difference $`t`$. Thus the second moment is $`32t^2`$. For the common-axis test all 16 outcomes contribute and the second moment is $`4t^2`$. These two calculations use the same four-qubit difference, but the absolute sum and the weighted square sum answer different questions.

## Beyond the textbook calculation

* [Phase paths](../science/score.md) show which transitions survive averaging. A long record includes overlapping and widely separated tuples, so counting independent quartets alone gives the wrong constant.
* [Block readout](../science/blocks.md) turns the squared coefficient into the limiting decision probability. A common random rotation is forgotten in each block. This sacrifices a negligible fraction of the information as blocks grow.
* [Optimality](../science/converse.md) uses a classical experiment that can prepare either quantum state and a conditional bound on the effects of adaptive measurements. The [research references](../references/related-work.md) identify the reverse test and martingale theorem.
* [Delayed measurements](../science/delay.md) show precisely where the chronological proof needs its ordering assumption.

Return to the four-qubit calculation after reading the proof. The short test explains why recognizing a difference on the first informative set need not tell you how to exploit many weak differences.

## Why the distance matters again in a short window

At visibility $`\sqrt\kappa`$ the four-slot matrix entry is $`\kappa^2\Delta/16`$, where $`\Delta`$ is the difference of phase multipliers. Its sign measurement gains $`\kappa^2\Delta/32`$. For slots spread across a short window, $`\Delta`$ is approximately three halves times the middle gap in scaled time. A single quartet still loses its signal as $`\kappa`$ decreases.

Try summing the squared entries in normalized trace over all four-site supports. There are order $`N^4`$ of them. Orthogonality takes the square root of that count, giving order $`N^2\kappa^2 T`$, or $`T^3`$. This estimates a root mean square. To certify success we need an absolute first moment. The [double-phase decision](../science/cubic.md) supplies a signed test, and the [projection argument](../science/continuous.md) refines its bound. Neither calculation uses a sequence of independent short records.

## When the single-qubit state approaches vacuum

Apply Watrous §3.1.1, Theorem 3.4 to the [pure-input quartet](../science/quartets.md).
The two nonzero eigenvalues of the difference are ±3w/512, with w=μ²(1−μ)².
The best one-quartet success is 1/2+3w/1024. The parity measurement attains it.
Use §2.3.1 to group the joint measurement into two rank-one effects and their
complement. The latter has probability 1−2w. Why does keeping this third label
help when repeating the experiment?

## How much phase information remains when samples are missing?

Mark the retained slots on a time line before counting informative groups. Closing the gaps changes the underlying phase process. Use the physical distances in the contrast calculation.

[Follow the argument](../science/missing-sites.md) · [Check the example](../verification/check_missing_sites.py)
