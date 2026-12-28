# 1. Fantasy basketball team

**Topic:** Counting
**Source:** [Khan Academy, The counting principle](https://www.khanacademy.org/math/statistics-probability/counting-permutations-and-combinations/counting-principle-factorial/e/fundamental-counting-principle)
**Solved:** 28 December 2026

## The problem in short

Pick one player for each of five positions. The number of players available is 10, 12, 7, 2 and 9. How many different teams are possible?

## My working

Multiply everything together. You can see why with a tree diagram.

10 × 12 × 7 × 2 × 9 = **15,120 teams**

## Tutor's note

In the tree, each of the 10 point guards has 12 branches, one for each shooting guard. That already makes 120 pairs, and every new position multiplies the branches again. Adding the numbers gives 40, which only counts the players, not the teams.

## Check

[01_fantasy_basketball_team.py](01_fantasy_basketball_team.py) builds every possible team and counts them.
