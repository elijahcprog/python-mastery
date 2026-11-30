# Day 4: Lists, tuples, slicing, and undoing mistakes in Git

**Today's goal:** store many values in one variable, pull out exactly the ones you want, and change lists in place. Today's pattern (read and write pointers) is one of the most used tricks in LeetCode.

**Warm-up (10 min):** write `is_palindrome_number` from Day 3 **using maths, not strings**, from memory.

---

## Part A: Git refresher 4: `diff` and `restore`

Start with `git pull`, then copy the `day04` folder into `python-mastery` and commit it:
```
git add .
git commit -m "Day 4: add course files"
```

### See exactly what you changed: `git diff`

1. Open `day04/exercises.py` and type a comment anywhere, such as `# testing diff`. Save.
2. Run:
   ```
   git diff
   ```
   Git shows your change: a green line starting with `+`. Press **q** to quit if needed.

- `git diff` shows changes **not yet staged** (not `add`ed).
- `git diff --staged` shows changes that **are** staged and ready to commit.

**Habit:** run `git diff` before every commit to check you're only saving what you meant to.

### Throw away changes: `git restore`

Your edit was junk, so undo it:
```
git restore day04/exercises.py
```
The file goes back to how it was at your last commit. ⚠️ This really deletes your unsaved work in that file. There's no undo.

### Unstage something: `git restore --staged`

You ran `git add` on something by mistake:
```
git restore --staged day04/exercises.py
```
This takes it **out of the staging area** but **keeps your edits** in the file. Nothing is lost.

| I want to… | Command |
|---|---|
| See what I changed | `git diff` |
| See what I'm about to commit | `git diff --staged` |
| Undo edits to a file (lose them) | `git restore <file>` |
| Un-add a file (keep the edits) | `git restore --staged <file>` |

---

## Part B: Lists

A **list** is an ordered collection of values in square brackets:
```python
ports = [22, 80, 443, 3389]
mixed = ["admin", 42, True]    # a list can hold any types
empty = []
```

### Indexing: getting one item

Each item has a **position number** called an **index**, which **starts at 0**:

```
ports =   [ 22,  80,  443,  3389 ]
index:      0    1     2     3
negative:  -4   -3    -2    -1
```

```python
ports[0]     # 22    the first item
ports[2]     # 443
ports[-1]    # 3389  negative indexes count from the end: -1 is the last item
ports[4]     # IndexError: there is no position 4
len(ports)   # 4
```

**Why start at 0?** Think of the index as **how many steps from the start**. The first item is 0 steps away.

### Changing items

Lists are **mutable**: you can change them after creating them.
```python
ports[1] = 8080       # [22, 8080, 443, 3389]
ports.append(21)      # add to the end:     [22, 8080, 443, 3389, 21]
ports.insert(0, 25)   # add at position 0:  [25, 22, 8080, 443, 3389, 21]
ports.remove(8080)    # remove the first 8080
last = ports.pop()    # remove AND return the last item (21)
ports.sort()          # sort in place (changes the list itself)
```

### Checking membership: `in`

```python
22 in ports      # True
9999 in ports    # False
```

---

## Part C: Slicing: getting a chunk

A **slice** takes part of a list (or a string) using `[start:stop:step]`. It works just like `range`: **stop is not included**.

```python
logs = ["a", "b", "c", "d", "e"]
#        0    1    2    3    4

logs[1:3]     # ["b", "c"]          positions 1 and 2 (not 3)
logs[:2]      # ["a", "b"]          from the start
logs[2:]      # ["c", "d", "e"]     to the end
logs[-2:]     # ["d", "e"]          the last 2
logs[::-1]    # ["e", "d", "c", "b", "a"]   backwards
logs[::2]     # ["a", "c", "e"]     every 2nd item
```

Slicing **never** gives an IndexError: `logs[2:100]` just gives you whatever exists.

⚠️ **A trap worth remembering:** `logs[-0:]` is the **whole list**, not an empty one, because `-0` is just `0`. If your code builds a slice like `[-n:]`, think about what happens when `n` is 0.

Slicing always creates a **new** list. The original is untouched.

---

## Part D: Tuples: lists that can't change

A **tuple** uses round brackets and is **immutable**: once it's made, it can't change.
```python
login = ("bob", "10.0.0.5", 3)
login[0]       # "bob"
login[0] = "x" # TypeError: tuples can't be changed
```

**Unpacking** splits a tuple into variables, which is what the Day 1 tests did:
```python
user, ip, failures = login
```

**When to use which?**
- **List** for a collection of the same kind of thing that may grow or change, like all the alerts today.
- **Tuple** for a fixed group of related values, like one record of (user, ip, failures), or returning several values from a function.

---

## Part E: Mutable vs immutable, and a classic bug

Remember the idea that variables are name tags. With lists, two tags can be stuck on the **same** list:

```python
blocklist = ["1.2.3.4"]
backup = blocklist            # NOT a copy! Both names point to the same list
backup.append("5.6.7.8")
print(blocklist)              # ["1.2.3.4", "5.6.7.8"]  ← changed too!
```

To make a real, separate copy:
```python
backup = blocklist.copy()     # or blocklist[:]
```

Strings, numbers and tuples are **immutable**, so this can never happen with them. Anything that "changes" a string, like `.replace()`, actually builds a new one.

---

## Part F: List comprehensions

A **list comprehension** builds a new list in one line. It's one of Python's most loved features.

The long way:
```python
high_ports = []
for p in ports:
    if p > 1024:
        high_ports.append(p)
```

The comprehension:
```python
high_ports = [p for p in ports if p > 1024]
```

Read it as **"give me `p`, for each `p` in `ports`, if `p > 1024`"**. You can transform each item too:
```python
labels = [f"port-{p}" for p in ports]     # ["port-22", "port-80", ...]
doubled = [n * 2 for n in range(5)]        # [0, 2, 4, 6, 8]
```

Use comprehensions for simple build-a-list jobs. If it doesn't fit comfortably on one line, a normal loop is clearer.

### `enumerate`: index and item together

```python
for i, port in enumerate(ports):
    print(i, port)     # 0 22, then 1 80, ...
```
This is cleaner than `for i in range(len(ports)):` when you need both.

---

## Part G: Today's pattern: read and write pointers

Some problems say: **change the list in place**. That means don't make a new list, rearrange the existing one.

The trick uses two index variables (called **pointers**, because they point at positions):
- **read** walks through every item, one by one.
- **write** marks the next slot where a **kept** item should go.

When `read` finds an item you want to keep, copy it to position `write`, then move `write` forward by 1. When it finds one you don't want, just skip it.

**Example: remove every 0 from a list, in place**

```python
def remove_zeros(nums):
    write = 0
    for read in range(len(nums)):
        if nums[read] != 0:          # keep this one
            nums[write] = nums[read]
            write += 1
    return write                     # how many items were kept
```

With `nums = [3, 0, 5, 0, 7]`:

| read | nums[read] | Keep? | List after | write |
|---|---|---|---|---|
| 0 | 3 | yes | [**3**, 0, 5, 0, 7] | 1 |
| 1 | 0 | no | [3, 0, 5, 0, 7] | 1 |
| 2 | 5 | yes | [3, **5**, 5, 0, 7] | 2 |
| 3 | 0 | no | [3, 5, 5, 0, 7] | 2 |
| 4 | 7 | yes | [3, 5, **7**, 0, 7] | 3 |

The first 3 positions now hold `[3, 5, 7]`. Whatever is left after them doesn't matter. `write` is never ahead of `read`, so you never overwrite something you haven't read yet.

Today's LeetCode uses exactly this pattern, with a different rule for what to keep.

---

## Now do

1. Warm-up: `is_palindrome_number` from memory.
2. `exercises.py`: 3 exercises. Check them with `python -m pytest day04`
3. `leetcode.md`: today's problem.
4. Run `git diff` to check your changes, then `add` → `commit` → `push`.

**Stuck?** Give it 20 minutes, then ask for **Hint 1**.
