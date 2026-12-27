"""Exact small-block and delayed-receiver checks. Run with Python 3.9+."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod


Q = F(1, 3)
COS = (1, 0, -1, 0)  # cosine in quarter turns


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def reset(j):
    return Q if j else F(1)


def diffusion(j):
    return Q ** (j * j)


def uniform(j):
    return F(j == 0)


def shifted_third(j):
    # Replace the Haar component of reset by a density proportional
    # to 1 - cos(3 phi)/4. Its contribution at j=3 changes by -1/12.
    return reset(j) - F(j == 3, 12)


def moment(row, col, harmonic):
    """Coefficient of r**Hamming(row,col) in the normalized density entry."""
    charge, value = 0, F(1)
    for x, y in zip(reversed(row), reversed(col)):
        value *= harmonic(abs(charge))
        charge += x - y
    return value if charge == 0 else F(0)


def weight(sites, k, law1, law0):
    """Predicted coefficient from the gaps, independent of the basis scan."""
    value = F(1)
    for rank, (left, right) in enumerate(zip(sites, sites[1:]), 1):
        gap = right - left
        if rank == k:
            value *= law1(k) ** gap - law0(k) ** gap
        else:
            value *= law1(min(rank, 2 * k - rank)) ** gap
    return value


def scan_basis(n, k, law1, law0, weights):
    """Return sparse ordered matrix entries, keeping both directions."""
    basis = list(product((0, 1), repeat=n))
    entries = []
    for row in basis:
        for col in basis:
            sites = tuple(i for i in range(n) if row[i] != col[i])
            delta = moment(row, col, law1) - moment(row, col, law0)
            if len(sites) < 2 * k:
                require(delta == 0, f"early difference at {row}, {col}")
            if len(sites) != 2 * k:
                continue
            charges = tuple(row[i] - col[i] for i in sites)
            monotone = charges == (charges[0],) * k + (-charges[0],) * k
            expected = weights[sites] if monotone else 0
            require(delta == expected, f"wrong coefficient at {row}, {col}")
            if delta:
                entries.append((sites, charges, delta))
    return entries


def readout(n, k, entries, weights, adaptive):
    """Trace every product effect against the scanned difference matrix."""
    total = mean = energy = F(0)
    for signs in product((-1, 1), repeat=n):
        # After + choose Y, otherwise X. In adaptive mode use effects
        # (I+P)/3 and (2I-P)/3, with P the selected Pauli observable.
        turns = [int(adaptive and i > 0 and signs[i - 1] > 0) for i in range(n)]
        if adaptive:
            prob = prod(F(1, 3) if s > 0 else F(2, 3) for s in signs)
            radii = [1 if s > 0 else F(-1, 2) for s in signs]
        else:
            prob, radii = F(1, 2**n), signs

        # A normalized product effect contributes one off-diagonal factor
        # at each differing bit. The adjoint entries cancel imaginary parts.
        trace = F(0)
        for sites, charges, delta in entries:
            angle = sum(turns[i] * c for i, c in zip(sites, charges))
            trace += delta * COS[angle % 4] * prod(radii[i] for i in sites)
        observed = trace / 2**n
        predicted = F(0)
        for sites, w in weights.items():
            phase = sum(turns[i] for i in sites[:k]) - sum(turns[i] for i in sites[k:])
            predicted += w * COS[phase % 4] * prod(radii[i] for i in sites)
        require(observed == predicted / 2 ** (2 * k - 1), f"score mismatch at {signs}")
        total += prob
        mean += prob * observed
        energy += prob * observed**2
    require(total == 1 and mean == 0, "invalid proxy probabilities or score mean")
    return energy


def check_block(n, k, law1, law0):
    weights = {s: weight(s, k, law1, law0) for s in combinations(range(n), 2 * k)}
    entries = scan_basis(n, k, law1, law0, weights)
    joint = sum(d**2 for _, _, d in entries) / 2**n
    axis = readout(n, k, entries, weights, adaptive=False)
    feedback = readout(n, k, entries, weights, adaptive=True)
    all_lags = sum(w**2 for w in weights.values())
    adjacent = sum(w**2 for s, w in weights.items() if s[-1] - s[0] == 2 * k - 1)
    one_way = sum(d**2 for _, c, d in entries if c[0] > 0) / 2**n
    require(joint == all_lags / 2 ** (2 * k - 1), "wrong joint trace")
    require(axis == all_lags / 2 ** (4 * k - 2), "wrong X variance")
    require(0 < feedback < axis, "feedback example outside predicted range")
    require(0 < adjacent < all_lags, "consecutive-only control failed")
    require(0 < one_way == joint / 2, "missing-adjoint control failed")
    print(f"n={n} k={k}  joint/X={joint / axis}  "
          f"feedback/X={float(feedback / axis):.6f}  "
          f"consecutive/all={float(adjacent / all_lags):.6f}")


def check_lags():
    """Compare both laws on arbitrary pairs and a nonconsecutive quartet."""
    for gap in range(1, 21):
        row, col = (1,) + (0,) * gap, (0,) * gap + (1,)
        for law in (diffusion, reset):
            require(moment(row, col, law) == Q**gap, f"pair mismatch at gap {gap}")
    a = Q**4
    row = tuple(int(i in (0, 2)) for i in range(14))
    col = tuple(int(i in (6, 13)) for i in range(14))
    quartet = moment(row, col, reset) - moment(row, col, diffusion)
    require(quartet == Q**9 * (Q**4 - a**4), "wrong quartet at gaps (2,4,7)")
    d = (Q**2 / (1 - Q**2))**2 * (
        Q**2 / (1 - Q**2) + a**2 / (1 - a**2) - 2 * a * Q / (1 - a * Q)
    )
    require(d == F(92781, 50800640), "wrong infinite gap sum")
    # Sum over the positive gap cube. A union bound on its complement
    # uses (Q**j - a**j)**2 <= Q**(2*j) for the middle gap.
    cutoff = 12
    partial = F(0)
    for i, j, ell in product(range(1, cutoff + 1), repeat=3):
        sites = (0, i, i + j, i + j + ell)
        partial += weight(sites, 2, reset, diffusion)**2
    tail = 3 * Q ** (2 * cutoff) * (Q**2 / (1 - Q**2))**3
    require(0 < d - partial <= tail, "gap sum outside tail bound")
    print(f"q=1/3  D={d}  joint={d / 8}  immediate={d / 64}")


def matvec(matrix, v):
    return [sum(x * y for x, y in zip(row, v)) for row in matrix]


def check_reverse():
    """Exact reverse test on noncommuting three-site train states."""
    # Step laws put mass 1/3 at 0 or pi and the rest on Haar.
    laws = (reset, lambda j: (-1)**j * reset(j))
    r = F(3, 7)
    basis = list(product((0, 1), repeat=3))

    def state(law):
        return [[moment(x, y, law) * r ** sum(a != b for a, b in zip(x, y)) / 8
                 for y in basis] for x in basis]

    rho0, rho1 = map(state, laws)
    require(matvec(rho0, rho1[1]) != matvec(rho1, rho0[1]), "states commute")
    # Generalized eigenvectors in the two three-dimensional sectors,
    # plus the scalar sectors. Checking the pencil avoids square roots.
    vectors = []
    for count in range(4):
        indices = [i for i, x in enumerate(basis) if sum(x) == count]
        local = [(1,)] if len(indices) == 1 else [(1, 0, -1), (7, 10, 7), (7, -10, 7)]
        for u in local:
            v = [0] * 8
            for i, x in zip(indices, u):
                v[i] = x
            vectors.append(v)
    recovered = [[[F(0)] * 8 for _ in basis] for _ in laws]
    for v in vectors:
        psi, other = matvec(rho0, v), matvec(rho1, v)
        norm = sum(x**2 for x in psi)
        overlap = sum(x * y for x, y in zip(v, psi))
        ratio = sum(x * y for x, y in zip(psi, other)) / norm
        require(ratio > 0 and other == [ratio * x for x in psi], "bad reverse ratio")
        p = norm / overlap
        require(p > 0, "nonpositive preparation weight")
        for output, probability in zip(recovered, (p, p * ratio)):
            for i, j in product(range(8), repeat=2):
                output[i][j] += probability * psi[i] * psi[j] / norm
    require(recovered == [rho0, rho1], "reverse preparation changed a state")
    print("Reverse preparation reconstructed both noncommuting states exactly")


def span_tail(x, start):
    """Sum binom(s-1,2) x**(s-3) over all s >= start."""
    return (1 - x)**-3 - sum(comb(s - 1, 2) * x ** (s - 3) for s in range(3, start))


def check_delay():
    a = Q**4
    z, f = 1 / (1 - Q), 1 / ((1 - Q) * (1 - a))
    single = z**2 * (2 * (1 - Q) * f - 1)
    same, opposite = 2 * f * z, -(z**2)
    ideal = [single, -single, same, opposite]
    require(ideal == [F(369, 160), F(-369, 160), F(729, 160), F(-9, 4)],
            "infinite sign pattern changed")

    # Enumerate a finite cylinder with eight ordinary sites on each side.
    # Use raw density entries here, without using the gap formula.
    sites = range(-8, 10)
    coeff = [F(0)] * 4
    scores = [[F(0)] * 4 for _ in range(2)]
    for quartet in combinations(sites, 4):
        delayed = [i for i, site in enumerate(quartet) if site in (0, 1)]
        if not delayed:
            continue
        row = tuple(int(i in quartet[:2]) for i in sites)
        col = tuple(int(i in quartet[2:]) for i in sites)
        delta = moment(row, col, reset) - moment(row, col, diffusion)
        term = delta * (-1)**sum(i > 1 for i in quartet) / (Q**2 * (Q - a))
        if len(delayed) == 1:
            group = quartet[delayed[0]]
        else:
            group = 3 if delayed == [1, 2] else 2
        coeff[group] += term
        for axis in (0, 1):
            phase = sum(axis if i < 2 else -axis for i in delayed)
            for j, signs in enumerate(product((-1, 1), repeat=2)):
                parity = prod(signs[quartet[i]] for i in delayed)
                scores[axis][j] += term * parity * COS[phase % 4]
    left, right, first_last, middle = coeff
    xx, yy = (sum(t**2 for t in row) / 4 for row in scores)
    require(xx == left**2 + right**2 + (first_last + middle)**2, "XX decomposition")
    require(yy == (middle - first_last)**2, "YY decomposition")

    # Bounds cover arbitrary exterior signs, deleted distant sites, and ends.
    envelope = 1 / (1 - a / Q)
    error = 8 * envelope * span_tail(Q, 9)
    geometric = 8 * envelope * 28 / (3**6 * (1 - F(3, 7)))
    loose = F(56, 100)
    require(error == F(43, 78) and error <= geometric < loose, "coefficient tail")
    require(all(abs(x - y) <= error for x, y in zip(coeff, ideal)), "cylinder discrepancy")
    require(min(same, -opposite) > error, "pair sign could flip")
    gain = 4 * (same - error) * (-opposite - error) - 2 * (single + error)**2
    loose_gain = 4 * (same - loose) * (-opposite - loose) - 2 * (single + loose)**2
    require(yy - xx >= gain >= loose_gain > 10, "delayed gain too small")
    cross = envelope**2 * span_tail(Q**2, 19)
    cross_bound = envelope**2 * comb(18, 2) / (9**16 * (1 - F(19, 17 * 9)))
    edge = 3 * envelope**2 / (1 - Q**2)**4
    require(cross <= cross_bound < F(2, 10**13) and edge < F(52, 10), "loss bound")
    length = 10**6
    block = (length // 20) * gain / 2**16 - edge - length * cross
    rounded = F(50000 * 10, 2**16) - F(52, 10) - F(2, 10**7)
    require(block > rounded > F(24, 10), "net block gain")
    print(f"Delay  tail={error}  trigger bound={float(gain):.6f}  "
          f"cross/site={float(cross):.6g}  edge={float(edge):.6f}")
    print(f"Normalized block gain bounds  exact inputs={float(block):.6f}  "
          f"conservative inputs={float(rounded):.6f}")


def main():
    check_block(5, 1, reset, uniform)
    check_block(6, 2, reset, diffusion)
    check_block(7, 3, reset, shifted_third)
    check_lags()
    check_reverse()
    check_delay()
    print("All checks passed")


if __name__ == "__main__":
    main()
