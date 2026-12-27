# Reading phase noise from weak qubits

A source might drift a little at every step, or it might hold still until a sudden reset. The two mechanisms can give **exactly the same state on any three qubits**, however far apart they arrive. How many weakly polarized qubits does a receiver need to tell them apart?

**Joint readout needs one eighth as many samples as the best receiver that measures each qubit on arrival.** This is the leading sample cost at a fixed target accuracy as polarization vanishes. The source emits a separable state. The receiver gains by measuring coherences across different times.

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
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
