"""Check the answer by walking every path from (0, 0) to (6, 6)."""
from itertools import combinations
from math import comb

SIZE = 6
BLOCKED = (3, 3)

total = 0
through_middle = 0
for right_steps in combinations(range(2 * SIZE), SIZE):
    total += 1
    x = y = 0
    for step in range(2 * SIZE):
        if step in right_steps:
            x += 1
        else:
            y += 1
        if (x, y) == BLOCKED:
            through_middle += 1
            break

print("All paths:", total)
print("Through (3, 3):", through_middle)
print("Avoiding (3, 3):", total - through_middle)
assert total == comb(12, 6) == 924
assert through_middle == comb(6, 3) ** 2 == 400
assert total - through_middle == 524
