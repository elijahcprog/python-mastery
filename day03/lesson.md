# Day 3: Functions properly, and reading your Git history

**Today's goal:** understand functions well enough to break any problem into small, testable pieces. That's the single most important habit in programming.

**Warm-up (10 min):** rewrite `longest_fail_streak` from Day 2 **from memory** in today's `exercises.py`.

---

## Part A: Git refresher 3: commit messages, `log` and `status`

### Start of session

```
git pull
```
Then copy the `day03` folder into `python-mastery`.

### Writing good commit messages

Your Git history is a diary of the project. In a job, your teammates (and you in six months) read it to understand **what changed and why**.

**Rules used across the industry:**
1. Write it as a command, as if finishing the sentence *"This commit will…"*:
   - ✅ `Add port classifier`
   - ❌ `added stuff` / `fixed it` / `asdfgh`
2. Keep the first line short, under about 50 characters.
3. One commit = one logical change. Don't put "finished exercises AND reorganised folders" in one commit.

For this course, a good format is:
```
git commit -m "Day 3: add password strength checker"
```

### Reading the history

```
git log --oneline
```
This shows one line per commit, newest at the top:
```
a1b2c3d (HEAD -> main, origin/main) Day 2: complete exercises
9f8e7d6 Update README.md
...
```
- `a1b2c3d` is the commit's **ID** (a *hash*): a unique fingerprint for that snapshot.
- `HEAD` means "where you are now".
- `origin/main` shows where GitHub's copy is. If it's on the same line as `HEAD`, you're in sync.

See exactly what one commit changed:
```
git show a1b2c3d
```
Lines in green starting with `+` were added. Lines in red starting with `-` were removed. Press **q** to quit the view.

### Reading `git status` properly

| Status says | Meaning | What to do |
|---|---|---|
| **Untracked files** (red) | New files Git isn't watching yet | `git add` them |
| **Changes not staged** (red) | Tracked files you edited but haven't added | `git add` them |
| **Changes to be committed** (green) | In the staging area, ready | `git commit -m "..."` |
| **Your branch is ahead by 2 commits** | You committed but haven't pushed | `git push` |
| **nothing to commit, working tree clean** | Everything is saved | Nothing |

**Tiny task:** run `git log --oneline` now and find your Day 1 commit. Then run `git show` on it.

---

## Part B: What a function really is

A **function** is a named, reusable block of code. You **define** it once, then **call** it as many times as you like.

```python
def risk_label(score):          # define: "def", a name, parameters in brackets, a colon
    if score >= 70:
        return "high"
    return "low"

risk_label(85)   # call → "high"
risk_label(10)   # call → "low"
```

### Parameters vs arguments

- A **parameter** is the name in the definition: `score`. It's an empty slot.
- An **argument** is the actual value you pass in when calling: `85`.

When you call `risk_label(85)`, Python sticks the name `score` onto `85`, then runs the function's body.

### `return` vs `print` (the most common beginner mix-up)

- `print` **shows** a value on the screen. The rest of your program can't use it.
- `return` **hands the value back** to whoever called the function, so they can store it, test it or use it.

```python
def add_print(a, b):
    print(a + b)

def add_return(a, b):
    return a + b

x = add_print(2, 3)    # shows 5, but x is None!
y = add_return(2, 3)   # shows nothing, but y is 5
```

A function with no `return` gives back `None`, which means "nothing". That's why the Day 1 tests said `assert None == ...`.

### `return` ends the function immediately

```python
def first_failure(log):
    for position in range(len(log)):
        if log[position] == "F":   # log[position] = the character at that position (Day 4)
            return position    # found it: leave the function right now
    return -1                  # only reached if the loop never found an "F"
```

This is called an **early return**, and it often makes code shorter and clearer.

---

## Part C: Default values and keyword arguments

### Default values

A parameter can have a **default**, a value used when the caller doesn't supply one:

```python
def is_long_enough(password, min_length=8):
    return len(password) >= min_length

is_long_enough("hunter2")        # uses 8 → False
is_long_enough("hunter2", 6)     # uses 6 → True
```

Rule: parameters with defaults must come **after** the ones without.

### Keyword arguments

You can name arguments when you call a function. This makes calls readable, and the order no longer matters:

```python
def risk_score(failed_logins, is_admin=False, new_country=False):
    ...

risk_score(3, new_country=True)   # is_admin stays False, new_country is True
```

Without names, `risk_score(3, False, True)` tells a reader nothing. With names it reads like English.

---

## Part D: Scope: where a variable lives

Variables created **inside** a function are **local**. They exist only while the function runs, then they're thrown away.

```python
def count_fails(log):
    total = 0            # local to count_fails
    for c in log:
        if c == "F":
            total += 1
    return total

count_fails("FSF")
print(total)             # NameError! total doesn't exist out here
```

**Why this is good:** each function is a sealed box. You can use the name `total` in 50 different functions and they'll never interfere with each other.

Variables created **outside** any function are **global**. A function can read them, but relying on globals makes code hard to test and full of surprises. **Pass values in as parameters, and get results out with `return`.**

---

## Part E: Docstrings

A **docstring** is a string written straight after the `def` line that explains what the function does:

```python
def risk_level(score):
    """Turn a numeric risk score into 'low', 'medium' or 'high'."""
    ...
```

Hover over any call to `risk_level` in VS Code and the docstring appears. Professional code has one on every function anyone else will use.

---

## Part F: Two string tools you'll need today

Strings have built-in **methods** that answer yes/no questions about characters:

```python
"7".isdigit()   # True: it's a digit 0-9
"a".isdigit()   # False
"A".isupper()   # True: it's an uppercase letter
"a".isupper()   # False
len("hunter2")  # 7: the number of characters
```

---

## Part G: Today's pattern: break the problem into functions

Big problems are hard. Small problems are easy. So **turn one big problem into several small ones**, each with its own function.

"Is this password strong?" is one fuzzy question. Split it up:
1. `has_digit(text)`: does it contain a number?
2. `has_upper(text)`: does it contain a capital letter?
3. `is_strong_password(password)`: is it long enough, **and** `has_digit`, **and** `has_upper`?

Each piece is tiny, easy to test on its own, and reusable. This is how all real software is built: functions calling functions.

---

## Now do

1. Warm-up: `longest_fail_streak` from memory.
2. `exercises.py`: 3 exercises. Check them with `python -m pytest day03`
3. `leetcode.md`: today's problem.
4. Commit with a **good message**, then push. Then run `git log --oneline` and admire your history.

**Stuck?** Give it 20 minutes, then ask for **Hint 1**.
