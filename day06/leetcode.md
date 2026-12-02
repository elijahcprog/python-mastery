# Day 6 LeetCode: 242. Valid Anagram (Easy)

**Link:** https://leetcode.com/problems/valid-anagram/

## The problem, in plain words

You're given two strings, `s` and `t`. Return `True` if `t` is an **anagram** of `s`, otherwise `False`.

An **anagram** uses exactly the same letters, the same number of times, in any order.

- `s = "listen", t = "silent"` → `True`
- `s = "rat", t = "car"` → `False`
- `s = "aab", t = "abb"` → `False` (same letters, but different counts)

## How to do it

This is today's pattern from Part G: **counting how often things appear**, then comparing.

Try to solve it **two different ways**:
1. Count the letters in each string with a dict, then compare. (Two dicts can be compared with `==`. Think about what that checks.)
2. Something even shorter, using a built-in function you already know from Day 5. Think about what you'd get if you put both strings' letters in order.

Before you start counting, is there a quick check that can rule out some pairs instantly?

Submit both, copy your favourite into `day06/leetcode.py`, and fill in the notes.

## My notes

- **Approach 1 in one sentence:**
- **Approach 2 in one sentence:**
- **Quick early check:**
- **Hints used (0–3):**
