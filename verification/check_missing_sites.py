"""How much phase information remains when samples are missing?"""
from itertools import product
from fractions import Fraction as F

for p in (F(1, 2), F(1, 3), F(3, 5)):
    mass = F(0)
    words = set()
    for mask in product((0, 1), repeat=4):
        for word in product((-1, 1), repeat=sum(mask)):
            if sum(word) or max(abs(sum(word[:j])) for j in range(len(word)+1)) < 2:
                continue
            words.add(word)
            mass += p**sum(mask)*(1-p)**(4-sum(mask))
    assert len(words) == 2 and mass == 2*p**4
    print("Retention", p, "two-word mask mass", mass)
print("OK")
