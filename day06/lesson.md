# Day 6: Strings in depth, reading and writing files, and Markdown

**Today's goal:** pull apart text, read a real log file, and write a report back out. Parsing text files is one of the most common jobs in security: logs, alerts and configs are all text.

**Warm-up (10 min):** rewrite `suspicious_users` from Day 5 **from memory**. Watch your indentation!

---

## Part A: Git refresher 6: a proper README in Markdown

Start with `git pull`, then copy the `day06` folder into `python-mastery` and commit it.

### What Markdown is

**Markdown** is plain text with a few symbols that turn into formatting. GitHub automatically displays any `README.md` on your repo's front page. It's the first thing a recruiter sees, so it's worth making it look good.

| You type | You get |
|---|---|
| `# Title` | A big heading (`##` is smaller, `###` smaller still) |
| `**bold**` | **bold** |
| `*italic*` | *italic* |
| `- item` | A bullet point |
| `1. item` | A numbered list |
| `` `code` `` | `code` in a monospace font |
| `[text](https://example.com)` | A link |
| three backticks on their own line, before and after | A code block |

Tables use `|` to separate columns, like the Progress table you already have.

### Try it

1. Open `README.md` in VS Code and press **Ctrl + Shift + V** to see a live preview.
2. Improve it. Add:
   - a short **About** section: who you are and what this repo is (keep it professional, since recruiters may read it)
   - a **How to run the exercises** section with a code block showing `python -m pytest day06`
   - Day 6 in the Progress table, with Days 1–5 ticked
3. `git diff` → `add` → `commit -m "Improve README"` → `push`, then look at your repo's front page on GitHub.

---

## Part B: String methods you'll use constantly

Strings are **immutable**, so every method below returns a **new** string. Nothing changes the original.

### Cleaning

```python
line = "  FAIL alice 10.0.0.5\n"
line.strip()        # "FAIL alice 10.0.0.5"   removes spaces/newlines from BOTH ends
line.lstrip()       # strips the left side only
line.rstrip()       # strips the right side only
"Admin".lower()     # "admin"
"admin".upper()     # "ADMIN"
```

**Always `.strip()` lines read from files.** They end with an invisible newline character, `\n`.

### Splitting and joining

`split` breaks a string into a **list**. `join` glues a list back into a string.

```python
"FAIL alice 10.0.0.5".split()          # ["FAIL", "alice", "10.0.0.5"]   splits on any whitespace
"10.0.0.5".split(".")                  # ["10", "0", "0", "5"]
"user=alice".split("=")                # ["user", "alice"]

".".join(["10", "0", "0", "5"])        # "10.0.0.5"   the string before .join is the glue
", ".join(["alice", "bob"])            # "alice, bob"
```

Combine `split` with unpacking to name each part in one line:
```python
status, user, ip = "FAIL alice 10.0.0.5".split()
```

### Searching

```python
log = "FAIL alice 10.0.0.5"
"alice" in log            # True
log.startswith("FAIL")    # True
log.endswith(".5")        # True
log.find("alice")         # 5: the index where it starts (-1 if not found)
log.count("0")            # 3
```

### Checking characters

```python
"42".isdigit()     # True
"abc".isalpha()    # True
"a1".isalnum()     # True: letters or digits only
```

---

## Part C: Special characters and raw strings

Some characters are written with a backslash, `\`, called an **escape**:

| Write | Means |
|---|---|
| `\n` | New line |
| `\t` | Tab |
| `\\` | A real backslash |
| `\"` | A quote inside a string |

⚠️ **Windows paths:** `"C:\new\test.txt"` breaks, because `\n` and `\t` become a newline and a tab. Either use forward slashes, `"C:/new/test.txt"` (Python accepts these on Windows too), or a **raw string** with `r` in front, `r"C:\new\test.txt"`, which tells Python to treat backslashes as plain backslashes.

---

## Part D: f-strings for neat output

You can control **width** and **alignment** inside the braces:

```python
name, count = "alice", 5
f"{name:<10}|"     # "alice     |"   < left-align in 10 characters
f"{name:>10}|"     # "     alice|"   > right-align
f"{name:^10}|"     # "  alice   |"   ^ centre
f"{count:>3}"      # "  5"
f"{3.14159:.1f}"   # "3.1"
f"{1234567:,}"     # "1,234,567"     comma separators
```

This is how you line up columns in a text report, which you'll do in Exercise 3.

---

## Part E: Reading files

### The `with` statement

```python
with open("day06/auth.log", encoding="utf-8") as f:
    for line in f:
        print(line.strip())
```

Step by step:
1. `open(...)` opens the file and gives you a **file object**, here called `f`.
2. `with ... as f:` means "use this file for the indented block, then **close it automatically**", even if an error happens halfway through. Forgetting to close files is a classic bug, and `with` makes it impossible.
3. `for line in f:` reads **one line at a time**. This works even on huge log files, because the whole file is never loaded into memory at once.
4. `encoding="utf-8"` tells Python how the text is stored. Always include it on Windows, where the default can be different and garble characters.

Other ways to read:
```python
text = f.read()          # the whole file as ONE string
lines = f.readlines()    # a list of lines (each still ends with \n)
```

### Where is the file? (the #1 file bug)

A path like `"auth.log"` is **relative**: Python looks for it in the folder **you ran the command from**, not the folder the script is in. Run from `python-mastery` and it looks in `python-mastery`, not `day06`.

The professional fix is to build the path from the script's own location:
```python
from pathlib import Path

HERE = Path(__file__).parent        # the folder this .py file lives in
log_path = HERE / "auth.log"        # / joins path pieces (works on Windows and Mac)
```
- `__file__` is a special variable that holds the path of the current `.py` file.
- `pathlib` is part of Python's standard library, and it's the modern way to handle paths.

---

## Part F: Writing files

```python
with open("report.txt", "w", encoding="utf-8") as f:
    f.write("SECURITY REPORT\n")
    f.write(f"{'alice':<10}{5:>3}\n")
```

The second argument is the **mode**:

| Mode | Means |
|---|---|
| `"r"` | Read (the default) |
| `"w"` | Write. ⚠️ **Wipes the file** first if it exists, or creates it |
| `"a"` | Append: add to the end, keeping what's there |

`.write()` does **not** add a newline for you. Put `\n` at the end of each line yourself.

---

## Part G: Today's pattern: counting how often things appear

You've already counted with a dict (`counts[x] = counts.get(x, 0) + 1`). Today's twist: **compare two counts**.

**Example: could this ransom note be made from the letters in this magazine?**

```python
def can_build(note, magazine):
    available = {}
    for ch in magazine:
        available[ch] = available.get(ch, 0) + 1
    for ch in note:
        if available.get(ch, 0) == 0:
            return False          # ran out of this letter
        available[ch] -= 1        # use one up
    return True
```

1. Count everything you **have**.
2. Walk through what you **need**, using each one up. If you ever hit 0, the answer is no.

Count once, then subtract, or count both and compare the two dicts. Both appear constantly in interview problems, including today's LeetCode.

---

## Now do

1. Warm-up: `suspicious_users` from memory.
2. Open `day06/auth.log` and read it. That's the file you'll parse.
3. `exercises.py`: 3 exercises. Check them with `python -m pytest day06`
4. `leetcode.md`: today's problem.
5. Improve your README (Part A), then `add` → `commit` → `push`.

**Stuck?** Give it 20 minutes, then ask for **Hint 1**.
