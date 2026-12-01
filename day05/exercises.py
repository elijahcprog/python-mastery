"""
Day 5 exercises: dictionaries, sets, counting, and dicts of sets.

Theme: analysing login events from a server.

Check your answers (from the python-mastery folder):
    python -m pytest day05
"""


# ---------------------------------------------------------------------------
# Warm-up: from memory (about 10 min)
# ---------------------------------------------------------------------------
#   compress_log("SSFFFFS") -> [("S", 2), ("F", 4), ("S", 1)]
#   compress_log("")        -> []
def compress_log(log):
    if len(log) == 0:
        return []

    encoding_set = []
    current_run = 0
    last_letter = log[0]
    for letter in log:
        if letter == last_letter:
            current_run += 1
        else:
            encoding_set.append((last_letter, current_run))
            current_run = 1
            last_letter = letter
    encoding_set.append((letter, current_run))
    return encoding_set


# ---------------------------------------------------------------------------
# Exercise 1: Failed logins per IP (about 10 min)
# ---------------------------------------------------------------------------
# `events` is a list of tuples: (ip, result), where result is "OK" or "FAIL".
# Return a dict mapping each IP to how many times it FAILED.
# Only include IPs that failed at least once.
#
# Example:
#   events = [("10.0.0.5", "FAIL"), ("1.2.3.4", "OK"),
#             ("10.0.0.5", "FAIL"), ("8.8.8.8", "FAIL")]
#   count_failures(events) -> {"10.0.0.5": 2, "8.8.8.8": 1}
#
# Use the counting pattern from Part B.
def count_failures(events):
    failures = {}
    for ip, outcome in events:
        if outcome == "FAIL":
            failures[ip] = failures.get(ip,0) + 1
    return failures
# ---------------------------------------------------------------------------
# Exercise 2: New vs returning IPs (about 15 min)
# ---------------------------------------------------------------------------
# `today` is a list of IPs that connected today (it may contain repeats).
# `known` is a list of IPs seen before today.
#
# Return a dict with two keys:
#   "new"       -> sorted list of IPs seen today that were NOT known
#   "returning" -> sorted list of IPs seen today that WERE known
# Each IP appears at most once in each list.
#
# Example:
#   ip_report(["1.1.1.1", "2.2.2.2", "1.1.1.1", "3.3.3.3"], ["2.2.2.2", "9.9.9.9"])
#   -> {"new": ["1.1.1.1", "3.3.3.3"], "returning": ["2.2.2.2"]}
#
# Use set maths from Part C. No loops needed!
def ip_report(today, known):
    todays_ip = set(today)
    known_ips = set(known)
    report = {}
    report["new"] = sorted(list(todays_ip - known_ips))
    report["returning"] = sorted(list(todays_ip & known_ips))
    return report


# ---------------------------------------------------------------------------
# Exercise 3: Accounts used from too many places (about 25 min, the hardest)
# ---------------------------------------------------------------------------
# `logins` is a list of tuples: (username, ip).
# A single account logging in from many DIFFERENT IPs can mean the password
# has been stolen and shared.
#
# Return a SORTED list of usernames that logged in from MORE THAN `max_ips`
# different IPs.
#
# Example:
#   logins = [("alice", "1.1.1.1"), ("bob", "2.2.2.2"), ("alice", "3.3.3.3"),
#             ("alice", "1.1.1.1"), ("alice", "4.4.4.4"), ("bob", "2.2.2.2")]
#   suspicious_users(logins, max_ips=2) -> ["alice"]
#   (alice: 3 different IPs; bob: only 1, even though he logged in twice)
#
# Hint for structure: build a dict where each value is a SET of IPs.
def suspicious_users(logins, max_ips=2):
    user_logins = {}
    for user, ip in logins:
        if user not in user_logins:
            user_logins[user] = set()
        user_logins[user].add(ip)
    return sorted([user for user, ips in user_logins.items() if len(ips) > max_ips])



# Playground: python day05\exercises.py
if __name__ == "__main__":
    print(count_failures([("10.0.0.5", "FAIL"), ("1.2.3.4", "OK"), ("10.0.0.5", "FAIL")]))
    print(ip_report(["1.1.1.1", "2.2.2.2"], ["2.2.2.2"]))
    print(suspicious_users([("alice", "1.1.1.1"), ("alice", "3.3.3.3"), ("alice", "4.4.4.4")]))
