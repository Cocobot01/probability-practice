"""Check the answer by going through every sequence of flips."""
from itertools import product
from math import comb


def count_two_heads(flips):
    return sum(1 for seq in product("HT", repeat=flips) if seq.count("H") == 2)


for flips in range(2, 6):
    print(f"{flips} flips: {count_two_heads(flips)} sequences with exactly 2 heads")
    assert count_two_heads(flips) == comb(flips, 2) == flips * (flips - 1) // 2

assert count_two_heads(5) == 4 + 3 + 2 + 1 == 10
