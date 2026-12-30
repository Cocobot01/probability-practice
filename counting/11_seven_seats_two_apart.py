"""Check the answer by going through every seating of 7 people."""
from itertools import permutations
from math import factorial


def count_seatings(people):
    """Return (all seatings, seatings with A and B next to each other)."""
    seatings = list(permutations(people))
    together = sum(1 for s in seatings if abs(s.index("A") - s.index("B")) == 1)
    return len(seatings), together


total, bad = count_seatings("ABCDEFG")
allowed = total - bad

print("All seatings:", total)
print("Ana and Ben together:", bad)
print("Allowed:", allowed)
assert total == factorial(7) == 5040
assert bad == factorial(6) * 2 == 1440
assert allowed == 3600

# The small case that showed my first method was wrong.
assert count_seatings("ABC") == (6, 4)
