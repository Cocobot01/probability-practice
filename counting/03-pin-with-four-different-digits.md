# 3. PINs with four different digits

**Topic:** Counting
**Source:** My study plan, Counting, easy problem 2
**Solved:** 28 December 2026, on the second try with one hint

## The problem

How many 4-digit PINs have four different digits? A PIN can start with 0.

## My working

There are 10 possibilities for the first digit. The second has 9, because we aren't using repetitions. The third has 8 and the fourth has 7.

10 × 9 × 8 × 7 = **5,040 PINs**

## What I got wrong first

I fixed the first digit as 0 and gave the other three digits 10 choices each, which gave 10³. That counts PINs that start with 0 and can repeat digits, which is a different question.

## Tutor's note

The multiplication rule still works when earlier choices use up options. Which digits are left depends on what you picked, but how many are left is always the same: 10, then 9, then 8, then 7.

## Check

[03_pin_with_four_different_digits.py](03_pin_with_four_different_digits.py) goes through all 10,000 PINs and counts the ones with no repeated digit.
