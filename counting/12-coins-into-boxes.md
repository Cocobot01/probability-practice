# 12. Identical coins into boxes

**Topic:** Counting
**Source:** My study plan, Counting, medium problem 5
**Solved:** 30 December 2026, with several hints. The idea of using walls came from my tutor.

## The problem

How many ways can you put 10 identical coins into 4 different boxes? Boxes may be empty.

## My working

Put the coins in a row and split them into 4 boxes with 3 walls. So the row has 13 spots.

Choose the 3 spots for the walls: 13 × 12 × 11, divided by 3 factorial because the walls are all the same.

1,716 ÷ 6 = **286 ways**

## The same idea with new numbers

To check I could use the method, I tried 6 identical coins and 3 boxes.

- 2 walls for 3 boxes
- 8 spots in the row
- 8 × 7 = 56, divided by 2 factorial because there are two walls

56 ÷ 2 = **28 ways**

## What I got wrong first

I divided by the wrong factorial both times: 5! in the first one and 3! in the second. The rule is the factorial of how many you picked. I also wrote 8 × 7 × 6 when there were only 2 walls to place.

## Tutor's note

With 3 coins and 2 boxes you can list everything: 0 and 3, 1 and 2, 2 and 1, 3 and 0. That's 4 ways. The method gives the same: 4 spots, choose 1 for the wall.

In general, n identical coins into k boxes gives (n + k − 1) choose (k − 1). Many books call this "stars and bars".

## Check

[12_coins_into_boxes.py](12_coins_into_boxes.py) lists every way to share the coins and counts them.
