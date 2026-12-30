"""Check the answer by going through every way to grab 4 shoes from 10 pairs."""
from fractions import Fraction
from itertools import combinations
from math import comb

shoes = [(pair, side) for pair in range(10) for side in ("left", "right")]


def count_no_match(grabbed):
    """Count the grabs where every shoe comes from a different pair."""
    return sum(1 for grab in combinations(shoes, grabbed)
               if len({pair for pair, _ in grab}) == grabbed)


total = comb(len(shoes), 4)
no_match = count_no_match(4)
probability = Fraction(total - no_match, total)

print("All grabs:", total)
print("No matching pair:", no_match)
print("At least one pair:", total - no_match)
print("Probability:", probability, "=", round(float(probability), 3))
assert total == 4845
assert no_match == comb(10, 4) * 2 ** 4 == 3360
assert probability == Fraction(99, 323)

# With 3 shoes the last factor is 2 x 2 x 2 = 8.
assert count_no_match(3) == comb(10, 3) * 8
