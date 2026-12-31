# Equal quartet success, different sample costs

Suppose the qubits become weak because their excited population μ tends to zero.
Each conditional qubit is pure. A joint measurement and an immediate one can now
tie on a single quartet yet differ by an unbounded factor in sample count.

## What changes in the source?

The conditional vector is √(1−μ)|0⟩ + √μ exp(iφ)|1⟩. Given the phase path the train
is a product. The first angle is uniform. An equal-prior bit selects a fixed law.
At each independent step reset uniformly with probability 3/4. On the remaining
steps A adds ±π/3 with equal probabilities, while B adds zero or π with respective
probabilities 3/4 and 1/4. Neither the phases nor the reset times are supplied.

Count all arrivals for a binary guess at fixed positive error below one half. A joint
receiver may measure the whole train. An immediate receiver measures each qubit on
arrival and retains only classical information, with arbitrary feedback. The optimal
sample orders as μ tends to zero are

```math
N_{\mathrm{joint}}=\Theta(\mu^{-2}),\qquad
N_{\mathrm{immediate}}=\Theta(\mu^{-4}).
```

These are different from the [mixed equatorial source](model.md). Its one-qubit
marginal is maximally mixed. Here the marginal has populations 1−μ and μ.
Matching transverse amplitudes alone would give the wrong joint sample order.

## A four-site calculation

A uniform increment realizes a fresh uniform phase, so one can work with independent
increments. At positive frequency j the two Fourier coefficients are

```math
c_{A,j}=\tfrac14\cos(j\pi/3),\qquad
c_{B,j}=\tfrac{3+(-1)^j}{16}.
```

Both first coefficients are 1/8. The second coefficients are −1/8 and 1/4. As in the
[charge calculation](score.md), averaging the initial angle forces equal excitation
counts in row and column. Each mismatch contributes one unit of charge and a factor
√(μ(1−μ)). A balanced path needs at least four mismatches to reach charge two.
Thus even nonconsecutive triples agree. For four consecutive sites the only differing
entries connect 0011 with 1100, since the four mismatches must accumulate twice and
then cancel twice. Write w=μ²(1−μ)². Both diagonals are w and under law H the
off-diagonal entry is w C_H, where

```math
C_H=c_{H,1}^2 c_{H,2},\qquad C_B-C_A=3/512.
```

The initial and final gaps each contribute the first harmonic. Omitting either gap
would overestimate the signal eightfold.

## Which measurement gains from repetition?

Use disjoint quartets. Project each onto the symmetric and antisymmetric combinations
of those two strings. Assign scores +1 and −1 respectively and zero on the orthogonal
complement. The two outcome probabilities are w(1+C_H) and w(1−C_H). The score has
mean 2w C_H and second moment 2w. The measurement commutes with a common phase shift,
so its law depends only on increments within the quartet. Scores are independent.
Thresholding their average halfway between the two means gives fixed error with
O(1/w) quartets by Chebyshev's inequality.

For immediate measurement choose a fresh uniform equatorial axis for each quartet.
Measure all four separately along that axis and keep the product of their ±1 signs.
Averaging the axis removes dependence on the starting phase and again makes scores
independent. The mean is

```math
2w(C_H+2c_{H,1}^2).
```

Indeed the equatorial product flips all bits. Of the six balanced strings, the four
alternating or returning through zero contribute the common term and the remaining
two reach charge two. The means still differ by 2w times 3/512, but the second
moment is one. The same threshold rule now takes O(1/w²) quartets.

The two quartet states have trace distance 3w/512, exactly the total variation of
the two parity laws. The single-quartet decision therefore conceals the benefit
of retaining the zero score on most joint trials.

## Why feedback cannot close the gap

[Quantum-Drift-Readout](https://github.com/GoGoKo699/Quantum-Drift-Readout/blob/main/science/quartets.md)
proves the matching converses. Giving away reset times produces independent runs.
Vacuum and one-excitation sectors agree, so only runs with two or more excitations
can contribute to joint trace distance. For an immediate policy the first differing
likelihood terms require four measured sites. Comparing each outcome with its
probability on a diagonal input bounds each modulation in mean square by order μ.
A polynomial in the uniform initial phase controls the denominator even on rare
transcripts. After summing run lengths, n slots carry relative entropy at most
order nμ⁴ for every immediate policy. The proof does not determine the optimal
constants or the cost with a persistent quantum register.

[Checks](../verification/README.md) · [Textbook bridge](../learning/BRIDGE.md)
