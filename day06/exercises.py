"""
Day 6 exercises: string methods, reading files, writing files, f-string alignment.

Theme: turning a raw login log (day06/auth.log) into a security report.

Check your answers (from the python-mastery folder):
    python -m pytest day06
"""

from pathlib import Path

HERE = Path(__file__).parent       # the day06 folder
LOG_PATH = HERE / "auth.log"       # use this when trying things in the playground


# ---------------------------------------------------------------------------
# Warm-up: from memory (about 10 min)
# ---------------------------------------------------------------------------
#   logins = [("alice", "1.1.1.1"), ("alice", "3.3.3.3"), ("alice", "4.4.4.4"),
#             ("bob", "2.2.2.2"), ("bob", "2.2.2.2")]
#   suspicious_users(logins, max_ips=2) -> ["alice"]
def suspicious_users(logins, max_ips=2):
    # YOUR CODE HERE
    return None


# ---------------------------------------------------------------------------
# Exercise 1: Parse one log line (about 10 min)
# ---------------------------------------------------------------------------
# A log line looks like this (it may have extra spaces or a newline at the ends):
#   "2026-12-01 09:15:02 FAIL alice 10.0.0.5\n"
#
# Return a dict with these keys:
#   {"date": "2026-12-01", "time": "09:15:02", "status": "FAIL",
#    "user": "alice", "ip": "10.0.0.5"}
#
# Tools: .strip(), .split(), and unpacking.
def parse_line(line):
    # YOUR CODE HERE
    return None


# ---------------------------------------------------------------------------
# Exercise 2: Count failures from a file (about 15 min)
# ---------------------------------------------------------------------------
# Open the log file at `path` and return a dict of {user: number of FAILs}.
# Only include users with at least one FAIL.
#
# The file contains things to SKIP:
#   - blank lines (they may contain just spaces)
#   - comment lines starting with "#"
#
# For day06/auth.log the answer is: {"alice": 3, "carol": 1, "bob": 1}
#
# Reuse parse_line from Exercise 1 and the counting pattern from Day 5.
# Remember `with open(path, encoding="utf-8") as f:`
def count_failures_in_file(path):
    # YOUR CODE HERE
    return None


# ---------------------------------------------------------------------------
# Exercise 3: Write a report (about 25 min, the hardest one)
# ---------------------------------------------------------------------------
# Given `counts` (a dict like the one from Exercise 2), write a text report to
# the file at `path`, and RETURN how many users were flagged with ALERT.
#
# The file must look EXACTLY like this (for {"alice": 3, "carol": 1, "bob": 1}):
#
#   SECURITY REPORT
#   ===============
#   alice       3  ALERT
#   bob         1
#   carol       1
#
# Rules:
#   - Line 1 is "SECURITY REPORT", line 2 is 15 "=" signs.
#   - Then one line per user, sorted ALPHABETICALLY by username.
#   - Each user line: username LEFT-aligned in 10 characters, then the count
#     RIGHT-aligned in 3 characters.
#   - If count >= threshold, add two spaces and "ALERT" to the end of that line.
#   - Every line ends with "\n" (including the last one).
#
# For the example above with threshold=3, return 1.
def write_report(counts, path, threshold=3):
    # YOUR CODE HERE
    return None


# Playground: python day06\exercises.py
if __name__ == "__main__":
    print(parse_line("2026-12-01 09:15:02 FAIL alice 10.0.0.5\n"))
    counts = count_failures_in_file(LOG_PATH)
    print(counts)
    if counts:
        report_path = HERE / "report.txt"
        print(write_report(counts, report_path))
        print(report_path.read_text(encoding="utf-8"))
