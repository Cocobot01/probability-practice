"""Check the answer by building every possible pizza and counting them."""
from itertools import product
from math import prod

menu = {
    "crust": ["thin", "traditional", "deep dish", "stuffed"],
    "sauce": ["tomato", "pesto", "alfredo", "ranch"],
    "cheese": ["mozzarella", "cheddar", "italian blend"],
    "meat": ["pepperoni", "sausage", "chicken", "bacon"],
}

by_formula = prod(len(options) for options in menu.values())
pizzas = set(product(*menu.values()))

print("Multiplying:", by_formula)
print("Listing every pizza:", len(pizzas))
assert by_formula == len(pizzas) == 192
