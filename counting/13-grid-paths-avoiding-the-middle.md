# 13. Grid paths that avoid the middle

**Topic:** Counting
**Level:** Interview
**Source:** My study plan, Counting, interview problem 1
**Solved:** 30 December 2026, with hints

## The problem

You walk on a grid from (0, 0) to (6, 6), moving only right or up one step at a time. How many paths avoid the point (3, 3)?

## My working

I used the combination formula, n! / ((n − r)! × r!).

**All paths:** 12 steps, and 6 of them go right. With n = 12 and r = 6, that's 924.

**Bad paths, through (3, 3):** with n = 6 and r = 3, there are 20 ways from (0, 0) to (3, 3), and 20 more from (3, 3) to (6, 6). 20 × 20 = 400.

**Paths that avoid the middle:** 924 − 400 = **524**

## What I got wrong first

I wanted to add the two halves, 20 + 20. Any first half can go with any second half, so it has to be 20 × 20.

## Tutor's note

A path is a list of 12 steps, such as R R U R U U and so on. Once you choose which 6 steps go right, the rest must go up, so counting paths is the same as choosing 6 things from 12.

The formula 12! / (6! × 6!) is the same as multiplying 12 × 11 × 10 × 9 × 8 × 7 and dividing by 6!. The other 6! cancels the part of 12! that isn't needed.

## Check

[13_grid_paths_avoiding_the_middle.py](13_grid_paths_avoiding_the_middle.py) walks every one of the 924 paths and checks whether it touches (3, 3).
