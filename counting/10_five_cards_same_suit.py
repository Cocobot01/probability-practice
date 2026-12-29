"""Check the answer by going through every 5-card hand. Takes a second or two."""
from itertools import combinations
from math import factorial

# Only the suits matter here, so the deck is 13 cards of each suit.
deck = [suit for suit in "HDCS" for _ in range(13)]

all_hands = 0
same_suit = 0
for a, b, c, d, e in combinations(deck, 5):
    all_hands += 1
    if a == b == c == d == e:
        same_suit += 1

print("All hands:", all_hands)
print("All one suit:", same_suit)
print("Probability:", round(same_suit / all_hands, 5))
print("About 1 in", round(all_hands / same_suit))

assert all_hands == 52 * 51 * 50 * 49 * 48 // factorial(5) == 2_598_960
assert same_suit == 4 * (13 * 12 * 11 * 10 * 9 // factorial(5)) == 5_148
