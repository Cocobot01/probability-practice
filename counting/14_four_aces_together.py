"""Check the answer by going through every set of positions for the 4 aces."""
from fractions import Fraction
from itertools import combinations
from math import factorial

total = 0
together = 0
for spots in combinations(range(52), 4):
    total += 1
    if spots[3] - spots[0] == 3:  # four positions in a row
        together += 1

by_listing = Fraction(together, total)
by_formula = Fraction(factorial(49) * factorial(4), factorial(52))

print("Sets of positions:", total)
print("Side by side:", together)
print("Probability:", by_listing)
assert by_listing == by_formula == Fraction(1, 5525)
