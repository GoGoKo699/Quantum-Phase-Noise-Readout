"""Compare joint and immediate quartet statistics with rational arithmetic."""
from fractions import Fraction as F
from itertools import product


def expect(got, wanted):
    if got != wanted:
        raise ArithmeticError((got, wanted))


def entry(row, col, law, mu):
    if sum(row) != sum(col):
        return F(0)
    # cos(k pi/3), k mod 6. A reset kills every nonzero frequency.
    cosines = (1, F(1, 2), -F(1, 2), -1, -F(1, 2), F(1, 2))
    value = mu ** sum(row) * (1 - mu) ** (4 - sum(row))
    for start in (1, 2, 3):
        charge = abs(sum(row[start:]) - sum(col[start:]))
        if charge:
            residual = cosines[charge] if law == 0 else F(3 + (-1)**charge, 4)
            value *= residual * F(1, 4)
    return value


def check(mu):
    words = list(product((0, 1), repeat=4))
    w = mu**2 * (1 - mu)**2
    matrices = [[[entry(x, y, law, mu) for y in words] for x in words]
                for law in (0, 1)]
    delta = 3 * w / 512
    a, b = matrices
    for i, j in product(range(16), repeat=2):
        expect(b[i][j] - a[i][j], delta if {i, j} == {3, 12} else 0)
    # All X-axis outcomes agree with their angle-averaged versions here.
    probabilities = []
    for matrix in matrices:
        signs = []
        for basis in words:
            v = [(-1)**sum(x*y for x, y in zip(basis, word)) for word in words]
            signs.append(sum(v[i]*v[j]*matrix[i][j] for i, j in
                             product(range(16), repeat=2)) / 16)
        probabilities.append(signs)
        expect(sum(signs), 1)
        parity = sum((-1)**sum(s) * p for s, p in zip(words, signs))
        expect(parity, 2*matrix[3][12] + w/16)
        expect(matrix[3][3] + matrix[12][12], 2*w)
    tv = sum(abs(p-q) for p, q in zip(*probabilities)) / 2
    expect(tv, delta)
    # A maximally mixed diagonal would give a constant nonzero-score rate.
    if 2*w == F(1, 8):
        raise ArithmeticError("mixed-diagonal control was not rejected")
    print(f"mu={mu}  quartet TV={tv}  joint second moment={2*w}")


if __name__ == "__main__":
    check(F(1, 10))
    check(F(1, 100))
    print("Quartet checks passed. Mixed diagonal rejected.")
