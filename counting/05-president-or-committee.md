# 5. President and vice president, or a committee?

**Topic:** Counting
**Source:** My study plan, Counting, easy problem 4
**Solved:** 28 December 2026, with three hints on the committee part

## The problem

From 8 people, how many ways can you pick a president and a vice president? How many ways can you pick a committee of 2? Why do the answers differ?

## My working

**President and vice president:** 8 × 7 = **56**

**Committee of 2, by listing the pairs:** number the people 1 to 8.

- Person 1 pairs with 2, 3, 4, 5, 6, 7 and 8, which is 7 pairs.
- Person 2 pairs with 3, 4, 5, 6, 7 and 8, which is 6 new pairs.
- It keeps going down like this until 7 and 8, which is 1 pair.

7 + 6 + 5 + 4 + 3 + 2 + 1 = **28**

**Committee of 2, the other way:** 56 ÷ 2 = **28**

**Why they differ:** order doesn't matter for a committee.

## What I got wrong first

I tried 8 × 8 = 64, then guessed 16. What helped was seeing that the 56 counts each committee twice.

## Tutor's note

With roles, "Ana president, Ben vice president" and "Ben president, Ana vice president" are two results. A committee of Ana and Ben is only one. Every committee appears twice in the 56, so divide by 2. This is a combination, written 8C2 and said "8 choose 2".

## Check

[05_president_or_committee.py](05_president_or_committee.py) lists both kinds of pair and counts them.
