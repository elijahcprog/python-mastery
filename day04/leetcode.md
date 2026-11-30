# Day 4 LeetCode: 26. Remove Duplicates from Sorted Array (Easy)

**Link:** https://leetcode.com/problems/remove-duplicates-from-sorted-array/

## The problem, in plain words

You're given a list of numbers, `nums`, that is **already sorted** (smallest to biggest), and it may contain repeats.

Rearrange it **in place** so that the first `k` positions hold each number **once**, in order. Return `k`, the number of unique values. Whatever is left after position `k` doesn't matter.

`[1, 1, 2]` → the list starts `[1, 2, ...]`, and you return `2`
`[0, 0, 1, 1, 1, 2, 2, 3, 3, 4]` → the list starts `[0, 1, 2, 3, 4, ...]`, and you return `5`

"In place" means you **must not** create a new list. Change `nums` itself.

**Where you'll see this in security:** de-duplicating a sorted list of IP addresses from a log without using extra memory.

## How to do it

1. Use the **read and write pointers** pattern from Part G.
2. The only question is your rule for "keep this one?" Because the list is **sorted**, all repeats of a number sit **next to each other**. What does that tell you about how to spot a new unique value?
3. Submit, copy your accepted solution into `day04/leetcode.py`, and fill in the notes.

## Stretch

Try **80. Remove Duplicates from Sorted Array II** (Medium), where each number may appear **up to twice**. It's the same pattern with a slightly different rule.

## My notes

- **My approach in one sentence:**
- **What tripped me up:**
- **Hints used (0–3):**
