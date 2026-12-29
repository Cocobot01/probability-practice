"""Check the answer by going through every result of three dice."""
from fractions import Fraction
from itertools import product

rolls = list(product(range(1, 7), repeat=3))
different = [roll for roll in rolls if len(set(roll)) == 3]
probability = Fraction(len(different), len(rolls))

print("All results:", len(rolls))
print("All three different:", len(different))
print("Probability:", probability, "=", round(float(probability), 3))
assert len(rolls) == 6 * 6 * 6 == 216
assert len(different) == 6 * 5 * 4 == 120
assert probability == Fraction(5, 9)
