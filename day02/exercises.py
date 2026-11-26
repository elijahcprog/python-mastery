"""
Day 2 exercises: if/elif/else, for loops, while loops, running totals.

Theme: more helpers for your security monitoring tool.

Check your answers (from the python-mastery folder):
    python -m pytest day02

Remember: replace `return None` with your own code. Python stops at the first
`return` it reaches, so don't leave `return None` above your code. Save (Ctrl + S)
before running the tests.
"""


# ---------------------------------------------------------------------------
# Warm-up: from memory (about 5 min)
# ---------------------------------------------------------------------------
# Rewrite Day 1's session_duration WITHOUT looking at your old code.
#   session_duration(3661) -> "01:01:01"
def session_duration(total_seconds):
    # YOUR CODE HERE
    return None


# ---------------------------------------------------------------------------
# Exercise 1: Classify a port (about 10 min)
# ---------------------------------------------------------------------------
# Every network service listens on a numbered "port", such as 22 for SSH or
# 443 for HTTPS. Ports are grouped into ranges:
#
#   0 to 1023        -> "well-known"   (core services, e.g. SSH, HTTP)
#   1024 to 49151    -> "registered"   (apps such as databases)
#   49152 to 65535   -> "dynamic"      (temporary ports)
#   anything else    -> "invalid"      (e.g. -1 or 70000)
#
# Examples:
#   classify_port(22)    -> "well-known"
#   classify_port(3306)  -> "registered"
#   classify_port(50000) -> "dynamic"
#   classify_port(70000) -> "invalid"
def classify_port(port):
    # YOUR CODE HERE
    return None


# ---------------------------------------------------------------------------
# Exercise 2: Worm spread (about 15 min)
# ---------------------------------------------------------------------------
# A computer worm starts on `start` machines and DOUBLES every hour.
# Return how many whole hours until it has infected AT LEAST `target` machines.
# If start is already >= target, the answer is 0.
#
# Examples:
#   hours_to_reach(1, 100)  -> 7     (1, 2, 4, 8, 16, 32, 64, 128)
#   hours_to_reach(5, 5)    -> 0
#   hours_to_reach(3, 50)   -> 5     (3, 6, 12, 24, 48, 96)
#
# Use a while loop: you don't know in advance how many steps it takes.
def hours_to_reach(start, target):
    # YOUR CODE HERE
    return None


# ---------------------------------------------------------------------------
# Exercise 3: Longest failure streak (about 25 min, the hardest one)
# ---------------------------------------------------------------------------
# A login log is a string of letters: "S" = successful login, "F" = failed login.
# Many failures IN A ROW are a sign of a brute-force attack (someone guessing
# passwords). Return the length of the longest run of consecutive "F"s.
#
# Examples:
#   longest_fail_streak("SFFSFFFS") -> 3
#   longest_fail_streak("SSSS")     -> 0
#   longest_fail_streak("FFFF")     -> 4
#   longest_fail_streak("")         -> 0
#
# Hint for later: you'll need TWO variables that you update inside the loop.
def longest_fail_streak(log):
    # YOUR CODE HERE
    return None


# Playground: python day02\exercises.py
if __name__ == "__main__":
    print(session_duration(3661))
    print(classify_port(22))
    print(hours_to_reach(1, 100))
    print(longest_fail_streak("SFFSFFFS"))
