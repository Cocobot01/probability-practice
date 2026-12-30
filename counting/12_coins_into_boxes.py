"""Check the answers by listing every way to share identical coins."""
from itertools import product
from math import comb


def count_ways(coins, boxes):
    """Count the ways by trying every number of coins in each box."""
    return sum(1 for split in product(range(coins + 1), repeat=boxes)
               if sum(split) == coins)


for coins, boxes, answer in [(3, 2, 4), (6, 3, 28), (10, 4, 286)]:
    walls = boxes - 1
    by_formula = comb(coins + walls, walls)
    by_listing = count_ways(coins, boxes)
    print(f"{coins} coins, {boxes} boxes: listing {by_listing}, formula {by_formula}")
    assert by_listing == by_formula == answer
