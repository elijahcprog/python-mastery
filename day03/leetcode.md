# Day 3 LeetCode: 9. Palindrome Number (Easy)

**Link:** https://leetcode.com/problems/palindrome-number/

## The problem, in plain words

Given a whole number `x`, return `True` if it reads the same forwards and backwards, otherwise `False`.

- `121` → `True`
- `-121` → `False` (backwards it's `121-`)
- `10` → `False` (backwards it's `01`)

## How to do it

**Solve it with maths, not by turning it into a string.** You already have every tool you need from Days 1 and 2:
- `x % 10` gives the **last digit**: `121 % 10` → `1`
- `x // 10` **removes** the last digit: `121 // 10` → `12`
- a `while` loop keeps going until there are no digits left.

If you build a reversed copy of the number one digit at a time, you can compare it with the original.

Tip: write a helper function, `reverse_number(n)`, first (today's pattern!), then use it.

Submit, copy your accepted solution into `day03/leetcode.py`, and fill in the notes.

## Stretch

Solve it a second way using a string: `str(x)`. One short line can reverse a string (`[::-1]`), which you'll meet on Day 4. Which way do you think is faster?

## My notes

- **My approach in one sentence:**
- **What tripped me up:**
- **Hints used (0–3):**
