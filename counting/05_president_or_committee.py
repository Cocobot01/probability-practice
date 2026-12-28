"""Check both answers by listing the pairs from 8 people."""
from itertools import combinations, permutations

people = range(1, 9)

with_roles = len(list(permutations(people, 2)))
committees = len(list(combinations(people, 2)))
by_adding = sum(range(1, 8))  # 7 + 6 + ... + 1

print("President and vice president:", with_roles)
print("Committees of 2:", committees)
print("7 + 6 + ... + 1:", by_adding)
assert with_roles == 8 * 7 == 56
assert committees == by_adding == with_roles // 2 == 28
