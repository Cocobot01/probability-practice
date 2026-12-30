# 11. Seven seats, two people apart

**Topic:** Counting
**Source:** My study plan, Counting, medium problem 4
**Solved:** 30 December 2026, with hints on the bad seatings

## The problem

Seven people sit in a row. Two of them, Ana and Ben, refuse to sit next to each other. How many seatings are allowed?

## My working

**All seatings:** there are 7 seats and 7 people, so 7! = 5,040.

**Bad seatings:** put Ana and Ben in one block. That leaves 6 things to line up, so 6! = 720. There are two ways they can sit inside the block, so multiply by 2: 720 × 2 = 1,440.

**Allowed seatings:** 5,040 − 1,440 = **3,600**

## What I got wrong first

I used 7! ÷ 2! for the bad seatings. With 3 people that gives 3, but there are really 4. Then I wanted to divide 720 by 2 instead of multiplying.

## Tutor's note

Two ideas do the work here. Count what you don't want and take it away from the total, and glue together people who must sit side by side.

Multiply by 2 because Ana and Ben are different people, so swapping them makes a new seating. You divide only when a swap changes nothing, like the two Ls in LEVEL.

## Check

[11_seven_seats_two_apart.py](11_seven_seats_two_apart.py) goes through all 5,040 seatings and checks who sits next to whom.
