# Reproducing the finite checks

[Model and result](../science/model.md) · [Block tests](../science/blocks.md) · [Two delayed qubits](../science/delay.md)

From the repository root, run [check.py](check.py) with Python 3.9 or newer.

```sh
python3 verification/check.py
```

The script uses only the standard library. It reads no data files and draws no random samples. Every comparison uses integers or exact fractions. Only the printed summaries round values. A failed comparison raises an error even under `python3 -O`. A successful run ends with `All checks passed`.

## What the small blocks test

For every pair of computational basis strings the script scans the bits from right to left. A running charge determines the Fourier factor for each phase step. The initial phase kills entries with nonzero total charge. This gives each matrix coefficient directly from the [phase laws](../science/model.md). A second calculation predicts the coefficient from the gaps between differing sites.

The two calculations must agree entry by entry at degree $`2k`$. Every lower degree must cancel. The script compares the normalized trace of the squared coefficient matrix with the mean squared score obtained by reading every qubit in $`X`$. It also calculates how much energy would survive if only consecutive tuples were kept.

| Sites | First differing harmonic | Laws compared | Joint divided by fixed-axis variance | Consecutive fraction |
| --- | --- | --- | --- | --- |
| 5 | 1 | Reset and uniform steps | 2 | 0.917558 |
| 6 | 2 | Reset and wrapped Gaussian steps | 8 | 0.797801 |
| 7 | 3 | Reset and modified reset steps | 32 | 0.718204 |

Here the reset law has mass $`1/3`$ at zero and otherwise uses Haar measure. For the third row, the modified law keeps the atom and replaces the Haar component by a density $`1-\cos(3\phi)/4`$ relative to Haar. This lowers the third harmonic by $`1/12`$. In all three cases the script also verifies that omitting the adjoint direction would halve the sum of squared entries.

**Feedback.** The program traces the matrix against every outcome path for two measurements. The first uses projective $`X`$ measurements. The second starts on $`X`$, chooses $`Y`$ after a positive outcome and $`X`$ after a negative one. For the selected Pauli observable $`P`$ its two effects are $`(I+P)/3`$ and $`(2I-P)/3`$. The reference outcome probabilities are therefore unequal. Each path must agree with the formula in the [block analysis](../science/blocks.md). The program checks that both scores have zero reference mean and that this particular feedback rule has smaller variance than fixed $`X`$.

**Lags.** For the matched first harmonic the script checks pair entries at gaps 1 through 20 and a distinguishing quartet with gaps 2, 4 and 7. It sums squared quartet weights over the positive gap cube through 12 on each axis and bounds the omitted tail by a geometric series. The infinite sum must equal $`D=92781/50800640`$.

## Two checks beyond the variance ratio

**Reverse preparation.** The script constructs two noncommuting three-qubit density matrices at $`r=3/7`$. Their step laws put mass $`1/3`$ at zero or at $`\pi`$, respectively, with the remaining mass uniform. For eight given vectors it verifies $`\rho_1 v=\lambda\rho_0 v`$. It prepares the pure state along $`\rho_0 v`$ with weights $`p`$ or $`\lambda p`$, where $`p=\|\rho_0v\|^2/(v^\ast\rho_0v)`$. Both mixtures must reconstruct the original matrices exactly.

**Delayed pair.** For the [trigger with eight signs on each side](../science/delay.md), the script enumerates every quartet touching the held pair in the 18-site window. It averages over all four held-sign outcomes in each axis choice and compares with the four coefficients $`A,B,S,T`$. It then checks the bounds for arbitrary exterior signs, interactions between cells and missing quartets at block ends. The infinite tails are evaluated by subtracting a finite prefix from

```math
\sum_{s\ge3}\binom{s-1}{2}x^{s-3}=(1-x)^{-3}.
```

The unrounded bounds give a normalized gain above 3.12 per million-site block. The more conservative bounds used in the proof still give a gain above 2.4. To convert these numbers to a gain in variance per site, multiply by $`\gamma^2/10^6`$ with $`\gamma=q^2(q-q^4)/8`$.

These finite identities and tail bounds check the constants. The asymptotic risk and the upper bound for **all** chronological strategies rely on the [proof](../science/blocks.md).

## Short-record checks

Run `python3 verification/check_cubic.py` without optimization. This [standard-library check](check_cubic.py) builds every charged transition through eight sites, checks its coefficient, counts overlaps, and compares all branches of one adaptive X/Y tree with direct product-vector expectations. It sums spin ladder moments through half-size 2048. At 4096 sites the leading phase coefficient is about 0.00247873 and the finite adaptive ceiling is about 0.00246872. These numbers concern the leading observable alone. The script also checks the polynomial integral for the two linear filters with exact fractions. The [uniform comparison](../science/cubic.md) and [limit](../science/continuous.md) require the analytic arguments.

## Two hidden phase laws near vacuum

Run the [quartet checks](check_quartets.py) with `python3 verification/check_quartets.py`.
The code traces all sixteen computational strings against each other and every product
of X outcomes at excitation probabilities 1/10 and 1/100. The exact probability gap
in total variation is 3w/512 and the joint second moment is 2w, with w=μ²(1−μ)².
Using the mixed equatorial diagonal would give 1/8 for that second moment and fails
both checks. The [sample orders](../science/quartets.md) require a separate proof.

## How much phase information remains when samples are missing?

From the project root run `python3 verification/check_missing_sites.py` with assertions enabled. Expect `OK` on the final line. The [derivation](../science/missing-sites.md) explains the finite example and its limits.
