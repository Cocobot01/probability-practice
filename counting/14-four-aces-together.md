# 14. Four aces next to each other

**Topic:** Counting
**Level:** Interview
**Source:** My study plan, Counting, interview problem 2
**Solved:** 30 December 2026, with one hint on the total

## The problem

You shuffle a deck and lay the cards in a row. What is the probability that the four aces are all next to each other?

## My working

**All rows:** there are 52 cards, so the sample space is 52!.

**Good rows:** put the four aces into one block. With the other 48 cards, that makes 49 things to line up, so 49!. The aces can be arranged inside the block in 4! ways, so there are 49! × 4! good rows.

**Probability:** (49! × 4!) / 52! = **1 in 5,525**

## What I got wrong first

For the total, I divided 52! by 13! for each suit. That would only be right if all the cards in a suit looked the same, but every card is different.

## Tutor's note

You don't need the huge factorials. 52! / 49! leaves 52 × 51 × 50 = 132,600, and 4! is 24, so the probability is 24 / 132,600 = 1 / 5,525.

This is the same block idea as Ana and Ben in problem 11. There the block could be arranged in 2! ways, and here it's 4!.

## Check

[14_four_aces_together.py](14_four_aces_together.py) goes through every set of 4 positions the aces could take in the row and counts the ones that are side by side.
