# 7. Five flips, exactly two heads

**Topic:** Counting
**Source:** My study plan, Counting, easy problem 5
**Solved:** 28 December 2026, with hints on the reason

## The problem

You flip a coin 5 times. How many of the possible sequences have exactly 2 heads?

## My working

Number the flips 1 to 5 and pair up the two positions where the heads land.

- Position 1 can pair with 2, 3, 4 and 5, which is 4.
- Position 2 can pair with 3, 4 and 5, which is 3.
- Position 3 can pair with 4 and 5, which is 2.
- Position 4 can pair with 5, which is 1.

4 + 3 + 2 + 1 = **10 sequences**

## What I got wrong first

I said 5 × 2 = 10. The number was right but the reason wasn't. With 3 flips the same method gives 6, and the real answer is 3.

## Tutor's note

You're choosing 2 of the 5 positions to be heads, and the rest are tails. Order doesn't matter, because heads in positions 1 and 3 is the same sequence as heads in 3 and 1. So it's the same count as teams of 2 from 5 people: 5 × 4 ÷ 2 = 10, or "5 choose 2".

## Check

[07_five_flips_two_heads.py](07_five_flips_two_heads.py) goes through all 32 sequences and counts the ones with exactly 2 heads. It also shows the count for 2, 3 and 4 flips.
