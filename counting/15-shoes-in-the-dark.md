# 15. Shoes in the dark

**Topic:** Counting
**Level:** Interview
**Source:** My study plan, Counting, interview problem 3
**Solved:** 30 December 2026, with hints

## The problem

A dark cupboard holds 10 different pairs of shoes. You grab 4 shoes at random. What is the probability that you have at least one matching pair?

## My working

**All ways:** choose 4 shoes from 20. 20C4 = (20 × 19 × 18 × 17) / 4! = 4,845.

**Bad ways, with no matching pair:** the 4 shoes come from 4 different pairs. Choosing 4 pairs from 10 gives (10 × 9 × 8 × 7) / 4! = 210. From each pair I take one of 2 shoes, so 2 × 2 × 2 × 2 = 16. That makes 210 × 16 = 3,360.

**At least one pair:** 4,845 − 3,360 = 1,485.

**Probability:** 1,485 / 4,845 = **99/323**, about 31%

## What I got wrong first

I explained the 16 as "4 fours", which only gives the right number by luck. With 3 shoes it would be 2 × 2 × 2 = 8, not 9. I also simplified the fraction wrongly, first to 33/107 and then to 33/323.

## Tutor's note

"At least one" usually means count the opposite and take it away. Here that saves you from counting hands with one pair and hands with two pairs separately.

A quick check on the size of the answer catches mistakes. The chance of no pair is 3,360 / 4,845, about 69%, so the answer has to be about 31%. 33/323 is only about 10%.

## Check

[15_shoes_in_the_dark.py](15_shoes_in_the_dark.py) goes through every way to grab 4 shoes and looks for a matching pair.
