"""Check the answer by building every possible team and counting them."""
from itertools import product
from math import prod

players = {
    "point guard": 10,
    "shooting guard": 12,
    "small forward": 7,
    "power forward": 2,
    "center": 9,
}

by_formula = prod(players.values())
by_listing = sum(1 for _ in product(*(range(n) for n in players.values())))

print("Multiplying:", by_formula)
print("Listing every team:", by_listing)
assert by_formula == by_listing == 15120
