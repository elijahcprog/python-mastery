# Day 2: Decisions, loops, and keeping your PC and GitHub in sync

**Today's goal:** make your code choose between options (`if`), repeat things (`for`, `while`), and keep a running total as it goes.

**Warm-up (5 min):** before reading anything, rewrite `session_duration` from Day 1 **from memory** in today's `exercises.py`. No peeking. If you get stuck, write down which part you forgot. That's the part to remember.

---

## Part A: Git refresher 2: `pull`

### Two copies of your project

You now have **two copies** of `python-mastery`:

```
 Your PC (local)                        GitHub (remote, called "origin")
 ───────────────                        ────────────────────────────────
 git commit  → saves a snapshot here
 git push    → sends your snapshots  ─────────────►
 git pull    ◄───────────── brings GitHub's snapshots down to your PC
```

- **Local** means the copy on your PC. **Remote** means the copy on GitHub.
- **origin** is just Git's nickname for "the GitHub copy I was cloned from".
- `push` sends your changes up. `pull` brings changes down.

Why would GitHub have changes you don't? Because you, a teammate or an automated tool changed something on the website. In real jobs this happens all day.

### Try it

1. On **github.com/elijahcprog/python-mastery**, click `README.md`, then the **pencil icon** (Edit).
2. In the Progress table, change Day 1's `☐` to `✅`, and add a new row:
   ```
   | 2 | Decisions, loops, running totals | ☐ |
   ```
3. Click **Commit changes**. You've just made a commit on GitHub, **not** on your PC.
4. In the VS Code terminal, ask Git what GitHub has:
   ```
   git fetch
   git status
   ```
   - `fetch` = "check GitHub for new commits, but don't change my files yet".
   - `status` now says: *"Your branch is behind 'origin/main' by 1 commit"*.
5. Bring it down:
   ```
   git pull
   ```
   Open `README.md` in VS Code. Your tick is there.

**Habit from today:** start each session with `git pull`, and end it with `add` → `commit` → `push`. Pulling first stops your PC copy falling behind, which avoids *merge conflicts* (Day 17).

### Add today's files

Copy the `day02` folder into `python-mastery`, then:
```
git add .
git commit -m "Day 2: add course files"
git push
```

---

## Part B: Booleans and comparisons

A **comparison** asks a yes/no question and gives back a `bool`: `True` or `False`.

```python
port = 22
port == 22      # True   (== asks "equal?". One = assigns, two == compares)
port != 80      # True   ("not equal")
port < 1024     # True
port >= 1024    # False
```

Combine questions with `and`, `or` and `not`:

| Operator | True when... | Example |
|---|---|---|
| `and` | **both** sides are True | `port >= 0 and port <= 1023` |
| `or` | **at least one** side is True | `port == 22 or port == 3389` |
| `not` | flips True ↔ False | `not is_admin` |

Python also lets you chain comparisons, which reads like maths:
```python
0 <= port <= 1023   # same as: port >= 0 and port <= 1023
```

---

## Part C: `if`, `elif`, `else`

`if` runs a block of code **only when** a condition is True.

```python
failed = 6

if failed >= 5:
    print("Lock the account")
elif failed >= 3:
    print("Warn the user")
else:
    print("All fine")
```

How Python reads this:
1. Check the `if`. If it's True, run its block and **skip all the rest**.
2. Otherwise, check each `elif` ("else if") **in order**. The first True one runs.
3. If none were True, run the `else`.

**Indentation matters.** The 4 spaces before `print` are how Python knows that line belongs to the `if`. VS Code adds them for you when you press Enter after a colon.

**Order matters too.** If you checked `failed >= 3` first, 6 failures would only get a warning, because Python stops at the first match. Always put the strictest condition first.

---

## Part D: `for` loops: do something for each item

A `for` loop goes through a sequence **one item at a time**.

```python
for letter in "FSF":
    print(letter)
# F
# S
# F
```

Each time round the loop, `letter` is stuck on (assigned to) the next item. One trip round the loop is called an **iteration**.

### `range`: counting

`range` produces a sequence of numbers:
```python
range(5)         # 0, 1, 2, 3, 4      ← starts at 0 and STOPS BEFORE 5
range(1, 6)      # 1, 2, 3, 4, 5
range(0, 10, 2)  # 0, 2, 4, 6, 8      ← the third number is the step size

for attempt in range(1, 4):
    print(f"Attempt {attempt}")
```

"Stops before the end" feels odd at first, but it means `range(5)` gives exactly 5 numbers.

### Looping over a list (preview of Day 4)

A **list** is a sequence of values in square brackets. You can loop over it the same way:
```python
sizes = [200, 350, 120]
for size in sizes:
    print(size)
```

And `.append()` adds an item to the end of a list:
```python
results = []           # an empty list
results.append(5)      # [5]
results.append(9)      # [5, 9]
```

---

## Part E: `while` loops: repeat until something changes

A `while` loop repeats **as long as** its condition stays True.

```python
infected = 1
hours = 0
while infected < 100:
    infected = infected * 2
    hours = hours + 1
print(hours)   # 7  (1 → 2 → 4 → 8 → 16 → 32 → 64 → 128)
```

**Which loop should you use?**
- `for` when you know what you're going through: each character, each item, or 10 times.
- `while` when you're waiting for something to happen and don't know how many steps it will take.

**Danger:** if the condition never becomes False, the loop runs forever (an *infinite loop*). Make sure something inside the loop moves it towards stopping. If you get stuck in one, press **Ctrl + C** in the terminal to stop it.

### `break` and `continue`

```python
for letter in "SSFSF":
    if letter == "S":
        continue      # skip the rest of this iteration and go to the next letter
    print("Found a failure")
    break             # leave the loop completely
```

---

## Part F: Shorthand you'll see everywhere

```python
count = count + 1    # long form
count += 1           # same thing, shorter
total -= 5           # total = total - 5
size *= 2            # size = size * 2
```

---

## Part G: Today's pattern: the running total

This is one of the most useful ideas in programming: **keep a variable that you update every time round the loop.**

```python
total = 0                # 1. start before the loop
for size in [200, 350, 120]:
    total += size        # 2. update it on every iteration
print(total)             # 3. use it after the loop → 670
```

The same idea also keeps a **running best**:
```python
biggest = 0
for size in [200, 350, 120]:
    if size > biggest:
        biggest = size
print(biggest)   # 350
```

Exercise 3 and the LeetCode problem both use this pattern, so make sure it makes sense before moving on.

---

## Now do

1. Warm-up: `session_duration` from memory.
2. `exercises.py`: 3 exercises. Check them with `python -m pytest day02`
3. `leetcode.md`: today's problem.
4. Tick Day 2 in the README, then `add` → `commit` → `push`.

**Stuck?** Give it 20 minutes, then ask for **Hint 1**.
