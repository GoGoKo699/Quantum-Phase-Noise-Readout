# How much phase information remains when samples are missing?

**With independent known erasures and retention p, distinguishing weak mixed phase streams at first differing harmonic k costs order (p r²)^(−2k) emitted slots, even as p vanishes.**

Use the [weak mixed-qubit model](model.md). Fix two symmetric step laws dominating a common positive uniform component. Let k be their first differing positive harmonic and require all lower positive harmonics to be nonzero. Visibility r tends to zero. Keep each slot independently with known probability p in (0,1], possibly tending to zero, and give the receiver the surviving qubits with their original positions. The source continues evolving across lost slots. Count all emitted slots and target any fixed success between one half and one. The same order holds for immediate individual readout and for arbitrary joint readout. No equality of their leading constants is asserted.

## A test on intact windows

Use disjoint windows of 2k consecutive slots. Independently for each window choose a uniform equatorial axis and measure every available qubit along it on arrival. For a complete window keep the product of the ±1 outputs. For an incomplete window ignore the product.

Given the phases, the product mean on an intact window is r^(2k) times the product of the cosines relative to the chosen axis. Averaging that axis retains only balanced sign words. By the [charge expansion](score.md) the only differing terms have k identical signs followed by their opposites, or the reverse. The difference of means is therefore

> 2^(1−2k) r^(2k) (u−v) ∏ⱼ cⱼ²,

with u,v the two k-th harmonics and the product over 1 ≤ j < k. This is a fixed nonzero multiple of r^(2k). The randomized common axis makes the distribution of the binary statistic independent of the starting phase, so different windows use independent internal increments and independent randomness. Completion has probability p^(2k). A constant times p^(−2k) r^(−4k) windows therefore supplies enough intact products with high probability by binomial concentration, and thresholding their mean reaches the desired accuracy by Hoeffding.

## Why long gaps cannot improve the order

For the lower bound give the receiver extra information. Split each transition into a uniform reset with a fixed probability δ in (0,1), common to both laws, and a residual step otherwise. Reveal all reset locations and survival masks. The residual law has nonzero-frequency coefficients divided by 1−δ, so agreement through harmonic k−1 remains true. Conditional on the records the output is a product over independent reset segments starting at uniform angles.

Consider a segment of length l with m retained slots. Let ρ₀ and ρ₁ be its two conditional states and let τ denote normalized trace on those m qubits. Their normalized densities Bᵢ = 2^m ρᵢ have eigenvalues at least (1−r)^m by the single-site bound. The degree below 2k in B₀−B₁ vanishes even for nonconsecutive survivors. At degree j each of the binomial(m,j) supports contributes squared normalized trace norm of order at most 4r^(2j) in the Hilbert–Schmidt inner product. Indeed the 2^j ladder words are orthogonal, each with squared normalized norm 2^(−j), and each coefficient difference is bounded by 2r^j. Different supports are also orthogonal. Thus

> τ((B₀−B₁)²) ≤ 4 binomial(m,2k) r^(4k) (1+r²)^m.

To pass to square roots write B₀−B₁ = √B₀ Δ + Δ √B₁ with Δ = √B₀−√B₁. In the two eigenbases each entry is multiplied by at least 2(1−r)^(m/2). Hence the squared Hilbert–Schmidt distance between √ρ₀ and √ρ₁ is at most

> binomial(m,2k) r^(4k) [(1+r²)/(1−r)]^m.

Average over erasures using E binomial(m,2k) = binomial(l,2k) p^(2k) and bound the exponential by its value at l. A segment starting at any fixed slot has a geometric tail, truncated at the end of the stream. For all sufficiently small r the displayed exponential base times 1−δ is bounded away from one. The geometric average therefore costs only a fixed constant times p^(2k) r^(4k) per possible starting slot.

The square-root overlap Tr(√ρ₀ √ρ₁) multiplies over segments and lies in [0,1]. Its deficit is half the squared distance just bounded. The product deficit is at most the sum of the deficits. Trace distance is at most the Hilbert–Schmidt distance of the square roots by factoring the difference into two products and applying Cauchy–Schwarz. After averaging the revealed records, Jensen bounds the full trace distance by O(√(N p^(2k) r^(4k))). This proves the necessary order even with reset locations supplied. The assumption of a fixed uniform component controls very long segments. The sparse pure near-vacuum experiment has a different single-site spectrum.

## A reproducible check

Enumerate all survival masks on four sites. Only the two oriented balanced walks on the full mask can reach height two. Run `python3 verification/check_missing_sites.py` from the repository root with Python 3.10 or later. The last line should be `OK`. The finite calculation illustrates the mechanism. The proof above supplies the general guarantee.

[Project overview](../README.md) · [Check the computation](../verification/check_missing_sites.py)
