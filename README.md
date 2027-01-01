# Reading phase noise from weak qubits

A source might drift a little at every step, or it might hold still until a sudden reset. The two mechanisms can give **exactly the same state on any three qubits**, however far apart they arrive. How many weakly polarized qubits does a receiver need to tell them apart?

**Joint readout needs one eighth as many samples as the best receiver that measures each qubit on arrival.** This is the leading sample cost at fixed noise laws and fixed target accuracy as polarization vanishes. The source emits a separable state. The receiver gains by measuring coherences across different times.

## What if phase drift slows as the qubits get weaker?

For Brownian variance $`\kappa`$, reset probability $`1-e^{-\kappa/2}`$ and visibility $`\sqrt\kappa`$, consider $`\lfloor T/\kappa\rfloor`$ supplied qubits. First send $`\kappa`$ to zero, then $`T`$ to zero. **Both receivers gain at order $`T^3`$ over guessing.** The [joint coefficient](science/cubic.md) is at least $`1/(112\pi)`$. Every immediate adaptive receiver has coefficient at most $`1/(128\sqrt{10})`$.

[Quantum Phase Drift Capacity](https://github.com/GoGoKo699/Quantum-Phase-Drift-Capacity/blob/main/science/weak-train.md) derives the expansion for the prescribed states and the order of the fixed-error cost. Here the [comparison of measurements](science/continuous.md) keeps overlapping quartets throughout the train. The shorter [two-half test](science/cubic.md#an-explicit-joint-measurement) already proves a strict gap.

## What the receiver can do

* A joint receiver measures a weighted sum of transitions on consecutive blocks. It combines the block outcomes with an ordinary likelihood test. Blocks can grow arbitrarily slowly with the length of the stream.
* An immediate receiver can choose each one-qubit measurement using the entire classical record. A common equatorial axis within each independently rotated block already attains its optimum.
* A receiver that can **hold two qubits** and measure them separately after seeing their neighbors can strictly improve on immediate readout in a [worked example](science/delay.md). The best buffered strategy is open.

## How the gap grows

Compare two known symmetric phase-step laws, with a uniform starting phase, independent steps and a positive uniform component in each law. Let $`k`$ be the first harmonic at which the laws differ. All earlier positive-frequency coefficients must be nonzero. Let $`r`$ be the supplied Bloch-vector length.

| First differing harmonic | First informative set | Sample cost at fixed accuracy | Immediate cost / joint cost |
| --- | --- | --- | --- |
| 1 | 2 qubits | proportional to $`r^{-4}`$ | 2 |
| 2, including drift versus resets | 4 qubits | proportional to $`r^{-8}`$ | 8 |
| 3 | 6 qubits | proportional to $`r^{-12}`$ | 32 |

In general, the limiting ratio is $`2^{2k-1}`$. Each row holds at fixed noise laws and harmonic order. The [full theorem](science/model.md) gives both optimal success curves and the absolute sample constants. The comparison charges all received qubits and assumes ideal measurements. It does not bound hardware cost or assert an advantage over every receiver that measures qubits separately.

## Read the science

[Start with the explanation](science/README.md) or go directly to the [phase expansion](science/score.md), [two receivers](science/blocks.md), [optimality proof](science/converse.md) and [delay counterexample](science/delay.md).

The [related work](references/related-work.md) separates the earlier identification of the four-qubit coherence from the cost of reading a long weak stream. In particular, [Quantum Phase Drift Capacity](https://github.com/GoGoKo699/Quantum-Phase-Drift-Capacity/blob/3860b81d41bcd3fba95311e9a54c26d10156a725/science/discrimination-and-depth.md) optimizes the input to a channel. Here both receivers get the same prescribed states.

## Learn and reproduce

Use the [textbook bridge](learning/BRIDGE.md) and [30 milestones](learning/MILESTONES.md) to go from binary state discrimination to the receiver comparison. The [verification guide](verification/README.md) explains the finite checks and their limits. From this directory, with Python 3.9 or later, run

```sh
python3 verification/check.py
python3 verification/check_quartets.py
python3 verification/check_cubic.py
```

## When the single-qubit state approaches vacuum

For pure conditional qubits with small excitation probability μ and matched first
harmonics, the best joint and immediate tests tie on four sites. Yet fixed error
requires order μ⁻² slots jointly and μ⁻⁴ with immediate adaptive measurements.
The [quartet tests](science/quartets.md) explain how the two score variances differ.
[Quantum-Drift-Readout](https://github.com/GoGoKo699/Quantum-Drift-Readout)
proves the matching bounds for arbitrary receivers in each class.

## How much phase information remains when samples are missing?

With independent known erasures and retention p, distinguishing weak mixed phase streams at first differing harmonic k costs order (p r²)^(−2k) emitted slots, even as p vanishes.

[Derivation](science/missing-sites.md) · [Worked connection](learning/BRIDGE.md) · [Finite check](verification/check_missing_sites.py)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
