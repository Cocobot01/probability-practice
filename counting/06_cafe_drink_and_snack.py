"""Check the answer by listing every drink-and-snack pair."""
from itertools import product

drinks = [f"drink {i}" for i in range(1, 5)]
snacks = [f"snack {i}" for i in range(1, 7)]

by_formula = len(drinks) * len(snacks)
by_listing = len(set(product(drinks, snacks)))

print("Multiplying:", by_formula)
print("Listing every pair:", by_listing)
assert by_formula == by_listing == 24
