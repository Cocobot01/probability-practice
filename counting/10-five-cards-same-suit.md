# 10. Five cards, all the same suit

**Topic:** Counting
**Source:** My study plan, Counting, medium problem 2
**Solved:** 29 December 2026, on the second try and with several hints

## The problem

You are dealt 5 cards from a normal deck of 52. What is the probability that all five are the same suit?

## My working

**All hands:** 52 × 51 × 50 × 49 × 48, divided by 5 factorial, is 2,598,960.

**One suit:** 13 × 12 × 11 × 10 × 9, divided by 5 factorial, is 1,287.

**All four suits:** we have 4 suits, so 1,287 × 4 = 5,148.

**Probability:** 5,148 / 2,598,960 is about 0.002, or roughly **1 in 500**.

## What I got wrong first

I divided by 5 instead of 5 factorial, and at one point I forgot to divide at all. 13 × 12 × 11 × 10 × 9 is 154,440, not 1,287.

## Tutor's note

Multiplying down from 52 counts the same hand once for every order the cards could arrive in. Five cards can be lined up in 5! = 120 ways, so each hand is counted 120 times and you divide by 120. Dividing by 5 would only be right if there were 5 orders.

In short form: 4 × (13 choose 5) / (52 choose 5). This count includes straight flushes, which poker ranks separately.

## Check

[10_five_cards_same_suit.py](10_five_cards_same_suit.py) goes through every 5-card hand and counts the ones with a single suit.
