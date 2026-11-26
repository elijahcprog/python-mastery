# Day 2 LeetCode: 1480. Running Sum of 1d Array (Easy)

**Link:** https://leetcode.com/problems/running-sum-of-1d-array/

## The problem, in plain words

You're given a list of numbers, `nums`. Return a new list where each position holds the **total of everything up to and including that position**.

`[1, 2, 3, 4]` → `[1, 3, 6, 10]`
(1, then 1+2, then 1+2+3, then 1+2+3+4)

**Where you'll see this in security:** a dashboard showing the total number of alerts so far today, updated hour by hour.

## How to do it

1. Read the full problem on LeetCode.
2. This is exactly the **running total** pattern from Part G, plus `.append()` from Part D.
3. Submit, copy your accepted solution into `day02/leetcode.py`, and fill in the notes.

## Stretch

Can you solve it **without making a new list**, by updating `nums` in place? You'll need `range(1, len(nums))` and `nums[i]`, where `len()` gives a list's length and `nums[i]` gets the item at position `i`. Indexing is covered properly on Day 4.

## My notes

- **My approach in one sentence:**
- **What tripped me up:**
- **Hints used (0–3):**
