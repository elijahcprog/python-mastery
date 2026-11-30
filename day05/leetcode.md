# Day 5 LeetCode: 1. Two Sum (Easy)

**Link:** https://leetcode.com/problems/two-sum/

## The problem, in plain words

You're given a list of numbers, `nums`, and a number, `target`. Exactly **two** different positions in the list hold numbers that add up to `target`. Return those two **positions** (indexes) as a list.

`nums = [2, 7, 11, 15], target = 9` → `[0, 1]`   (because 2 + 7 = 9)
`nums = [3, 2, 4], target = 6` → `[1, 2]`   (2 + 4. You can't use the 3 twice)

This is the most famous LeetCode problem, and a classic interview warm-up.

## How to do it

**Step 1: solve it the simple way first.** Check every pair with two loops, one inside the other. It works, but for a list of 10,000 numbers that's about 50 million pairs.

**Step 2: solve it the fast way, with one loop.** Use today's pattern from Part E, *remember what you've seen*. For each number, ask yourself: **"what number would I need to have seen already for this to work?"** Then think about how to check that instantly, and what you'd need to remember about each number you've seen so you can return its **position**.

Submit **both** versions on LeetCode and compare their runtimes. Copy the fast one into `day05/leetcode.py` and fill in the notes.

## My notes

- **Slow approach in one sentence:**
- **Fast approach in one sentence:**
- **Why the fast one is faster:**
- **Hints used (0–3):**
