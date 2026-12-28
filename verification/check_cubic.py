#!/usr/bin/env python3
"""Deterministic checks of cubic coefficients. Run with Python 3.9+.

R = |0><1|. Write J = N^(-3) sum_{i<j<k<l} (k-j)
(R_i R_j R_k^* R_l^* + adjoint). The reset-minus-Brownian density
relative to normalized trace starts with (3/2) T^3 J in the cutoff limit.
Equal priors give another factor 1/4. These checks do not prove the limits.
"""

from fractions import Fraction
from itertools import combinations, product
from math import comb, cos, fsum, isclose, pi, sqrt


def gap_squares(n):
    return comb(n + 2, 6) + comb(n + 1, 6)


def check_small(n):
    quads = list(combinations(range(n), 4))
    assert len(quads) == comb(n, 4)
    cuts = sum(comb(r, 2) * comb(n - r, 2) for r in range(n + 1))
    assert sum(k - j for i, j, k, l in quads) == cuts == comb(n + 1, 5)
    assert sum((k - j)**2 for i, j, k, l in quads) == gap_squares(n)
    m = n // 2
    assert sum(j < m <= k for i, j, k, l in quads) == comb(m, 2) * comb(n - m, 2)
    cross = sum(k - j for i, j, k, l in quads if j < m <= k)
    assert 3 * cross == comb(m, 2) * comb(n - m, 2) * (n - 1)

    # Enumerate all six charge paths. Only the middle interval can differ.
    # Twice the reset-minus-Brownian slope equals q^2 - 1_{q != 0}.
    entries = {}  # sparse computational-basis matrix N^3 J
    for sites in quads:
        for positive in combinations(sites, 2):
            q = slope2 = 0
            for a, b in zip(sites, sites[1:]):
                q += 1 if a in positive else -1
                slope2 += (b - a) * (q*q - int(q != 0))
            if not slope2:
                continue
            assert positive in (sites[:2], sites[2:])
            assert slope2 == 3 * (sites[2] - sites[1])
            mask = sum(1 << a for a in sites)
            ones = sum(1 << a for a in positive)
            for col in range(1 << n):
                if col & mask == ones:
                    key = (col ^ mask, col)
                    assert key not in entries
                    entries[key] = slope2 // 3
    assert len(entries) == 2 * comb(n, 4) * (1 << (n - 4))
    assert 8 * sum(v*v for v in entries.values()) == (1 << n) * gap_squares(n)

    # Measure X after a positive sign and Y after a negative one.
    # Under the tracial law every branch has probability 2^(-n).
    second = 0
    for signs in product((1, -1), repeat=n):
        amplitudes = [1]  # unnormalized product eigenvector
        first = pair = gap = triple = score = 0
        axis = 1
        for sign in signs:
            z = axis * sign
            axis = 1 if sign > 0 else 1j
            amplitudes += [x * z for x in amplitudes]
            score += triple * z.conjugate()
            triple += gap * z.conjugate()
            pair += first * z
            first += z
            gap += pair
        direct = sum(v * amplitudes[a].conjugate() * amplitudes[b]
                     for (a, b), v in entries.items()) / (1 << n)
        assert direct == score.real / 8
        second += score.real**2 + score.imag**2
    assert second == (1 << n) * gap_squares(n)


def ladder_moment(n):
    """Normalized trace of |S_+^2|, S_+ = sum R. Here d = 2j, r = j + m."""
    dim = 1 << n
    count = first = second = 0
    pieces = []
    for k in range(n // 2 + 1):
        d = n - 2*k
        mult = comb(n, k) - (comb(n, k - 1) if k else 0)
        a2 = [(d - r) * (r + 1) for r in range(d + 1)]
        products = [x*y for x, y in zip(a2, a2[1:])]
        count += mult * (d + 1)
        first += mult * sum(a2)
        second += mult * sum(products)
        pieces.append((mult / dim) * fsum(map(sqrt, products)))
    assert count == dim and 2 * first == n * dim
    assert 2 * second == n * (n - 1) * dim
    return fsum(pieces)


def main():
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    # Integrate both filter terms in Q(sqrt(3)) by exact conjugation.
    # (t +/- u)(1-t +/- u) = q + 3q^2 +/- u, u^2 = 3q^2.
    def moment(k):
        return Fraction(1, (2*k+1)*comb(2*k, k))
    coefficient = 2 * (4*moment(2) + 6*moment(3) + 9*moment(4))
    assert coefficient == Fraction(8, 21)
    assert Fraction(3, 128) * coefficient == Fraction(1, 112)
    for n in range(4, 9):
        check_small(n)
    print("N=4..8 passed charge, overlap, variance and adaptive branch checks.")
    assert ladder_moment(2) == 0.5
    # The ladder phase POVM has pair amplitude tau|S_+^2|/[m(m-1)].
    # Testing sign cos(2 delta) keeps its second harmonic with mean 2/pi.
    grid = 16384
    angular = fsum(abs(cos(4*pi*i/grid)) for i in range(grid)) / grid
    assert isclose(angular, 2/pi, rel_tol=1e-7)
    print("      N   2 tau|S_+^2|/m    phase witness    adaptive bound")
    for m in (2, 8, 32, 128, 512, 1024, 2048):
        n = 2*m
        moment = ladder_moment(m)
        pair = moment / (m * (m - 1))
        cross = comb(m, 2)**2 * (n - 1) // 3
        phase = (3/8) * 2 * pair**2 * (2/pi) * cross / n**3
        bound = (3/8) * sqrt(gap_squares(n)) / (8 * n**3)
        print(f"{n:7d}   {2*moment/m:14.10f}   {phase:14.10f}    {bound:14.10f}")
    lower, upper = 1/(128*pi), 3/(64*sqrt(360))
    assert 0.998 < 2*moment/m <= 1 and bound < phase < lower
    assert upper < lower and isclose(lower/upper, sqrt(10)/pi)
    print(f"  limit     1.0000000000   {lower:14.10f}    {upper:14.10f}")


if __name__ == "__main__":
    main()
