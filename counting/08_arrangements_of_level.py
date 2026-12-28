"""Check the answer by listing every order of LEVEL and removing repeats."""
from itertools import permutations
from math import factorial

all_orders = list(permutations("LEVEL"))
different = set(all_orders)

by_formula = factorial(5) // (factorial(2) * factorial(2))

print("Orders if all letters were different:", len(all_orders))
print("Different arrangements:", len(different))
print("5! / (2! x 2!):", by_formula)
assert len(all_orders) == 120
assert len(different) == by_formula == 30
