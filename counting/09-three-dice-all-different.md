# 9. Three dice, all different

**Topic:** Counting
**Source:** My study plan, Counting, medium problem 3
**Solved:** 29 December 2026, with one hint on the total

## The problem

You roll three dice. What is the probability that all three numbers are different?

## My working

**All results:** 6 × 6 × 6 = 216. Numbers can repeat, so each die has 6 possibilities.

**All three different:** 6 × 5 × 4 = 120. I can't repeat a number, so the choices go down by one each time: 6 for the first die, 5 for the second and 4 for the third.

**Probability:** 120 / 216 = **5/9**

## What I got wrong first

I guessed 720 for the total, which is 6 factorial. That only works when each number can be used once, and dice can repeat.

## Tutor's note

When every result is equally likely, the probability is the number of good results divided by the number of all results. 5/9 is about 0.56, so three dice are all different a little more than half the time.

## Check

[09_three_dice_all_different.py](09_three_dice_all_different.py) goes through all 216 results and counts the ones with three different numbers.
