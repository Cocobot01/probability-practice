# 4. Six people in a line

**Topic:** Counting
**Source:** My study plan, Counting, easy problem 3
**Solved:** 28 December 2026

## The problem

In how many orders can 6 people stand in a line?

## My working

It's 6 into 5 into 4 into 3 into 2 into 1, which is 6 factorial.

6! = 6 × 5 × 4 × 3 × 2 × 1 = **720 orders**

## Tutor's note

Any of the 6 people can go first. That leaves 5 for second place, 4 for third, and so on until 1 person is left. It's the same idea as the PIN problem, except that here everyone gets used, so the count runs all the way down to 1.

## Check

[04_six_people_in_a_line.py](04_six_people_in_a_line.py) lists every order and counts them.
