# Day 5: Dictionaries, sets, and keeping secrets out of Git

**Today's goal:** learn the two data structures that make lookups instant, and understand **why** they're instant. This unlocks a huge share of LeetCode problems, starting with the most famous one: Two Sum.

**Warm-up (10 min):** rewrite `compress_log` from Day 4 **from memory**. Don't forget the last run!

---

## Part A: Git refresher 5: `.gitignore`

Start with `git pull`, then copy the `day05` folder into `python-mastery` and commit it.

### What it is

`.gitignore` is a text file listing things Git should **pretend don't exist**. Ignored files never show in `git status` and can't be added by accident.

Open the `.gitignore` you added on Day 1. Each line is a **pattern**:

| Pattern | Means |
|---|---|
| `__pycache__/` | Ignore any folder called `__pycache__` (the `/` means "a folder") |
| `*.pyc` | Ignore every file ending `.pyc` (`*` means "anything") |
| `.env` | Ignore any file called exactly `.env` |
| `# comment` | Lines starting with `#` are notes for humans |

### Why it matters (a lot) in security

The most common way company secrets leak is a developer **committing a password or API key to GitHub**. Bots scan public GitHub around the clock for keys, and a leaked cloud key can be abused within minutes. A `.gitignore` covering `.env` is your first line of defence. You'll use `.env` files for API keys from Day 15.

### Try it

1. In `python-mastery`, create a file called `.env` containing:
   ```
   FAKE_API_KEY=not-a-real-key
   ```
2. Run `git status`. **The file doesn't appear.** Git is ignoring it.
3. Ask Git why:
   ```
   git check-ignore -v .env
   ```
   It tells you which line of `.gitignore` matched.
4. Now create `scratch.tmp`. Run `git status`: it **does** appear.
5. Add a new line `*.tmp` to `.gitignore`, save, and run `git status` again. The `.tmp` file has gone, and `.gitignore` itself shows as modified. Commit that change.

### ⚠️ The catch

`.gitignore` only affects files Git **isn't already tracking**. If you committed a secret before ignoring it, adding it to `.gitignore` doesn't remove it from history. You'd need to:
```
git rm --cached <file>
```
That stops tracking the file but keeps it on your PC. **And if the secret was already pushed, treat it as leaked: change the key.** History is permanent.

---

## Part B: Dictionaries

A **dictionary** (`dict`) stores **pairs**: each **key** maps to a **value**. It's like a real dictionary: you look up a word (the key) to find its meaning (the value).

```python
failures = {"10.0.0.5": 3, "8.8.8.8": 0, "1.2.3.4": 7}
#            key       : value
```

### Reading

```python
failures["1.2.3.4"]          # 7
failures["9.9.9.9"]          # KeyError: that key doesn't exist
failures.get("9.9.9.9")      # None: .get never crashes
failures.get("9.9.9.9", 0)   # 0: or give a default to use instead
"10.0.0.5" in failures       # True: `in` checks the KEYS
```

### Adding and changing

```python
failures["5.5.5.5"] = 1      # new key: added
failures["10.0.0.5"] = 4     # existing key: value replaced
del failures["8.8.8.8"]      # removed
```

Keys are **unique**: one key can only appear once. Values can repeat.

### Looping

```python
for ip in failures:                    # loops over the KEYS
    print(ip)

for ip, count in failures.items():     # keys AND values together (unpacking!)
    print(f"{ip} failed {count} times")

failures.keys()     # all the keys
failures.values()   # all the values
```

### The counting pattern (you'll use this forever)

```python
events = ["10.0.0.5", "1.2.3.4", "10.0.0.5"]
counts = {}
for ip in events:
    counts[ip] = counts.get(ip, 0) + 1
# {"10.0.0.5": 2, "1.2.3.4": 1}
```

`counts.get(ip, 0)` means "the count so far, or 0 if we haven't seen this IP yet", then add 1. One line handles both new and seen IPs.

(Python has a ready-made tool for this, `collections.Counter`, covered on Day 10. Learn the manual version first so you know what it's doing.)

### Values can be anything, even lists or sets

```python
logins = {"alice": ["10.0.0.5", "10.0.0.9"], "bob": ["1.2.3.4"]}
logins["alice"].append("5.5.5.5")
```

---

## Part C: Sets

A **set** is a collection of **unique** values with **no order**. Think of a bag where duplicates simply vanish.

```python
seen = {"10.0.0.5", "1.2.3.4", "10.0.0.5"}
print(seen)                # {"10.0.0.5", "1.2.3.4"}: the duplicate is gone
seen.add("8.8.8.8")
seen.remove("1.2.3.4")
"8.8.8.8" in seen          # True
len(seen)                  # 2

unique = set(["a", "b", "a"])   # turn a list into a set to remove duplicates
empty = set()                   # ⚠️ NOT {}. That makes an empty DICT
```

### Set maths

```python
today = {"1.1.1.1", "2.2.2.2", "3.3.3.3"}
known = {"2.2.2.2", "3.3.3.3", "4.4.4.4"}

today - known     # {"1.1.1.1"}                      in today but NOT known (difference)
today & known     # {"2.2.2.2", "3.3.3.3"}           in BOTH (intersection)
today | known     # all four                         in EITHER (union)
```

Sets have no order, so if you need a predictable order, turn the result into a sorted list:
```python
sorted(today - known)   # ["1.1.1.1"]
```

---

## Part D: Why dicts and sets are instant (hashing)

Checking `x in my_list` makes Python look at **every item one by one** until it finds a match. For a million items, that's up to a million checks.

Checking `x in my_set` (or `x in my_dict`) takes **about one step**, however big it is. How?

**Hashing.** Think of a cloakroom:
1. When you hand over a coat (a value), a **hash function** turns it into a **number**, like a ticket. The same input always gives the same number.
2. That number says **which hook** the coat goes on.
3. To find the coat later, Python hashes it again, goes **straight to that hook**, and checks. No searching.

```python
hash("10.0.0.5")   # some big number, the same every time during one run
```

**One rule follows from this:** keys and set items must be **immutable** (strings, numbers, tuples). If you could change a list after storing it, its hash would change and Python would look on the wrong hook. So:
```python
{(10, 20): "ok"}     # ✅ tuple key
{[10, 20]: "no"}     # ❌ TypeError: unhashable type: 'list'
```

**Speed comparison** (formally named on Day 9 as *Big-O*):

| Question | List | Set / dict |
|---|---|---|
| Is X in here? | Checks every item | About one step |

---

## Part E: Today's pattern: hash map lookup ("remember what you've seen")

Many problems ask you to compare each item with items you've **already seen**. The slow way loops over everything for every item. The fast way **stores what you've seen in a set or dict**, so each check is instant.

**Example: find the first IP that appears twice**

```python
def first_repeat(ips):
    seen = set()
    for ip in ips:
        if ip in seen:        # instant check
            return ip
        seen.add(ip)          # remember it for later
    return None

first_repeat(["1.1.1.1", "2.2.2.2", "3.3.3.3", "2.2.2.2"])   # "2.2.2.2"
```

**Use a set** when you only need to know *whether* you've seen something. **Use a dict** when you also need to remember *something about* it, such as a count, or the position where you saw it. 👀 That last idea is the key to today's LeetCode.

---

## Now do

1. Warm-up: `compress_log` from memory.
2. `exercises.py`: 3 exercises. Check them with `python -m pytest day05`
3. `leetcode.md`: Two Sum.
4. `git diff` → `add` → `commit` → `push`.

**Stuck?** Give it 20 minutes, then ask for **Hint 1**.
