# 8. Arrangements of LEVEL

**Topic:** Counting
**Source:** My study plan, Counting, medium problem 1
**Solved:** 28 December 2026

## The problem

How many different arrangements are there of the letters in LEVEL?

## My working

Five letters have 120 possibilities. L and E each repeat two times, so I divide by 2 two times.

120 ÷ 2 ÷ 2 = **30 arrangements**

## Tutor's note

The 120 is 5!, which treats all five letters as different. Swapping the two Ls gives the same word, so every arrangement has been counted twice. Swapping the two Es doubles it again. That makes 4 times in total, so 5! ÷ (2! × 2!) = 30.

If a letter appeared 3 times, you would divide by 3! = 6 for it, not by 3.

## Check

[08_arrangements_of_level.py](08_arrangements_of_level.py) lists all 120 orders and counts the different ones.
