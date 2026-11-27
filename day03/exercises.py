"""
Day 3 exercises: functions, return values, default values, keyword arguments,
and breaking a problem into smaller functions.

Theme: a login security checker.

Check your answers (from the python-mastery folder):
    python -m pytest day03

Reminder: return the answer (don't print it), delete `return None`, and save
with Ctrl + S before running the tests.
"""


# ---------------------------------------------------------------------------
# Warm-up: from memory (about 10 min)
# ---------------------------------------------------------------------------
# Rewrite Day 2's longest_fail_streak WITHOUT looking.
#   longest_fail_streak("SFFSFFFS") -> 3
def longest_fail_streak(log):
    if len(log) == 0:
        return 0

    current_streak = 0
    longest_streak = 0
    for char in log:
        if char == "S":
            current_streak = 0
            continue
        current_streak +=1
        longest_streak = current_streak
    return longest_streak
        


# ---------------------------------------------------------------------------
# Exercise 1: Helper functions (about 10 min)
# ---------------------------------------------------------------------------
# Write two small helpers. Each returns True or False.
#
# has_digit(text): True if text contains at least one digit (0-9).
#   has_digit("hunter2") -> True
#   has_digit("hunter")  -> False
#
# has_upper(text): True if text contains at least one uppercase letter.
#   has_upper("Hunter") -> True
#   has_upper("hunter") -> False
#
# Tip: loop over each character and use an early return as soon as you find one.
def has_digit(text):
    """Return True if text contains at least one digit."""
    for char in text:
        if char.isdigit():
            return True
    return False


def has_upper(text):
    """Return True if text contains at least one uppercase letter."""
    for char in text:
        if char.isupper():
            return True
    return False


# ---------------------------------------------------------------------------
# Exercise 2: Password strength (about 10 min)
# ---------------------------------------------------------------------------
# A password is strong if ALL of these are true:
#   - it is at least min_length characters long (default 8)
#   - it contains a digit
#   - it contains an uppercase letter
#
# REUSE your helpers from Exercise 1. Don't rewrite their loops here.
#
# Examples:
#   is_strong_password("Hunter2024")       -> True
#   is_strong_password("hunter2024")       -> False  (no uppercase)
#   is_strong_password("Hunt3r")           -> False  (too short)
#   is_strong_password("Hunt3r", 6)        -> True   (min_length is 6 here)
def is_strong_password(password, min_length=8):
    """Return True if the password meets the strength rules."""
    uppercase = has_upper(password)
    digit = has_digit(password)

    if uppercase and digit and len(password) >= min_length:
        return True
    else:
        return False


# ---------------------------------------------------------------------------
# Exercise 3: Login risk assessment (about 25 min, the hardest one)
# ---------------------------------------------------------------------------
# Security tools give each login a "risk score". Build it in three functions.
#
# Part A: risk_score(failed_logins, is_admin=False, new_country=False)
#   - 10 points per failed login, but failed logins add AT MOST 50 points
#   - +30 if the account is an admin account
#   - +20 if the login came from a country not seen before
#   Examples:
#     risk_score(2)                                   -> 20
#     risk_score(9)                                   -> 50   (capped)
#     risk_score(1, is_admin=True)                    -> 40
#     risk_score(6, is_admin=True, new_country=True)  -> 100
#
# Part B: risk_level(score)
#   - below 30        -> "low"
#   - 30 up to 69     -> "medium"
#   - 70 or more      -> "high"
#
# Part C: assess_login(failed_logins, is_admin=False, new_country=False)
#   Use Parts A and B to return a string like:  "high (100)"
#   Examples:
#     assess_login(2)                    -> "low (20)"
#     assess_login(1, new_country=True)  -> "medium (30)"
def risk_score(failed_logins, is_admin=False, new_country=False):
    """Return a numeric risk score for a login."""
    if failed_logins > 5:
        total = 50
    else:
        total = failed_logins * 10
    if is_admin:
        total += 30
    if new_country:
        total += 20
    return total


def risk_level(score):
    """Turn a risk score into 'low', 'medium' or 'high'."""
    if score < 30:
        return "low"
    elif score < 70:
        return "medium"
    else:
        return "high"


def assess_login(failed_logins, is_admin=False, new_country=False):
    """Return the risk level and score, e.g. 'high (100)'."""
    score = risk_score(failed_logins, is_admin, new_country)
    level = risk_level(score)
    return f"{level} ({score})"


# Playground: python day03\exercises.py
if __name__ == "__main__":
    print(is_strong_password("Hunter2024"))
    print(assess_login(6, is_admin=True, new_country=True))
