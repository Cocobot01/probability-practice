"""Check the answer by listing every order of 6 people."""
from itertools import permutations
from math import factorial

by_formula = factorial(6)
by_listing = len(list(permutations("ABCDEF")))

print("6 factorial:", by_formula)
print("Listing every order:", by_listing)
assert by_formula == by_listing == 720
