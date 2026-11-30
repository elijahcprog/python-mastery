"""
Day 4 exercises: lists, tuples, indexing, slicing, list comprehensions.

Theme: handling alert feeds and port scan results.

Check your answers (from the python-mastery folder):
    python -m pytest day04
"""


# ---------------------------------------------------------------------------
# Warm-up: from memory (about 10 min)
# ---------------------------------------------------------------------------
# Day 3's LeetCode, using MATHS (% and //), not str().
#   is_palindrome_number(121)  -> True
#   is_palindrome_number(-121) -> False
#   is_palindrome_number(10)   -> False
def is_palindrome_number(x):
    if x < 0:
        return False
    original_num = x
    reversed = 0
    while x:
        digit = x % 10
        reversed = reversed * 10 + digit
        x = x // 10

    if original_num == reversed:
        return True
    else: 
        return False

    
# ---------------------------------------------------------------------------
# Exercise 1: Newest alerts first (about 10 min)
# ---------------------------------------------------------------------------
# `alerts` is a list ordered OLDEST to NEWEST.
# Return the newest n alerts, with the NEWEST FIRST.
# If n is bigger than the list, return all of them (newest first).
#
# Examples:
#   newest_first(["a", "b", "c", "d"], 2)  -> ["d", "c"]
#   newest_first(["a", "b", "c"])          -> ["c", "b", "a"]   (n defaults to 3)
#   newest_first(["a", "b"], 10)           -> ["b", "a"]
#   newest_first(["a", "b", "c"], 0)       -> []
#
# Don't change the original list. Slicing is your friend (re-read the trap in Part C).
def newest_first(alerts, n=3):
    if n > len(alerts):
        return alerts[::-1]
    else:
        return alerts[:-n-1:-1]


# ---------------------------------------------------------------------------
# Exercise 2: Risky open ports (about 15 min)
# ---------------------------------------------------------------------------
# A port scan found these open ports on a server. Ports below 1024 run core
# services. Ports 80 and 443 (web) are expected, but any OTHER port below
# 1024 should be reviewed.
#
# Return a list of the ports that are below 1024 AND not 80 or 443,
# in the same order they appeared.
#
# Examples:
#   risky_ports([22, 80, 443, 3306, 21])  -> [22, 21]
#   risky_ports([80, 443, 8080])          -> []
#
# Do it in ONE line with a list comprehension.
def risky_ports(ports):
    return [port for port in ports if port < 1024 and port not in (80, 443)]


# ---------------------------------------------------------------------------
# Exercise 3: Compress a login log (about 25 min, the hardest one)
# ---------------------------------------------------------------------------
# Long logs like "SSFFFFS" are easier to read as runs:
#   "SSFFFFS" -> [("S", 2), ("F", 4), ("S", 1)]
# Each tuple is (letter, how many times in a row).
#
# Examples:
#   compress_log("SSFFFFS") -> [("S", 2), ("F", 4), ("S", 1)]
#   compress_log("F")       -> [("F", 1)]
#   compress_log("")        -> []
#   compress_log("SFSF")    -> [("S", 1), ("F", 1), ("S", 1), ("F", 1)]
#
# This is called run-length encoding, and it's a real compression technique.
# Watch out for the last run: it's the one people forget to add.
def compress_log(log):
    if len(log) == 0:
        return []

    current_run = 0
    encoding_list = []
    current_letter = log[0]
    for letter in log:
        if letter == current_letter:
            current_run += 1
        else:
            encoding_list.append((current_letter, current_run))
            current_letter = letter
            current_run = 1
    encoding_list.append((letter, current_run))
    return encoding_list
    


# Playground: python day04\exercises.py
if __name__ == "__main__":
    print(newest_first(["a", "b", "c", "d"], 2))
    print(risky_ports([22, 80, 443, 3306, 21]))
    print(compress_log("SSFFFFS"))
