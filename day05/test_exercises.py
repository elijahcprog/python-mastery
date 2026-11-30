"""
Tests for Day 5. Don't edit this file.
Run with:  python -m pytest day05
"""

from exercises import compress_log, count_failures, ip_report, suspicious_users


# Warm-up
def test_warmup_compress():
    assert compress_log("SSFFFFS") == [("S", 2), ("F", 4), ("S", 1)]
    assert compress_log("SFFF") == [("S", 1), ("F", 3)]
    assert compress_log("") == []


# Exercise 1
def test_count_basic():
    events = [("10.0.0.5", "FAIL"), ("1.2.3.4", "OK"),
              ("10.0.0.5", "FAIL"), ("8.8.8.8", "FAIL")]
    assert count_failures(events) == {"10.0.0.5": 2, "8.8.8.8": 1}


def test_count_ignores_ok_only_ips():
    events = [("1.2.3.4", "OK"), ("1.2.3.4", "OK")]
    assert count_failures(events) == {}


def test_count_empty():
    assert count_failures([]) == {}


# Exercise 2
def test_report_basic():
    result = ip_report(["1.1.1.1", "2.2.2.2", "1.1.1.1", "3.3.3.3"],
                       ["2.2.2.2", "9.9.9.9"])
    assert result == {"new": ["1.1.1.1", "3.3.3.3"], "returning": ["2.2.2.2"]}


def test_report_all_new():
    assert ip_report(["5.5.5.5"], []) == {"new": ["5.5.5.5"], "returning": []}


def test_report_empty_today():
    assert ip_report([], ["1.1.1.1"]) == {"new": [], "returning": []}


# Exercise 3
LOGINS = [("alice", "1.1.1.1"), ("bob", "2.2.2.2"), ("alice", "3.3.3.3"),
          ("alice", "1.1.1.1"), ("alice", "4.4.4.4"), ("bob", "2.2.2.2")]


def test_suspicious_basic():
    assert suspicious_users(LOGINS, max_ips=2) == ["alice"]


def test_suspicious_repeats_dont_count():
    # bob logged in twice from the SAME IP: that's 1 different IP, not 2
    assert suspicious_users(LOGINS, max_ips=0) == ["alice", "bob"]
    assert suspicious_users(LOGINS, max_ips=1) == ["alice"]


def test_suspicious_default_and_sorted():
    logins = [("zoe", "1.1.1.1"), ("zoe", "2.2.2.2"), ("zoe", "3.3.3.3"),
              ("adam", "1.1.1.1"), ("adam", "2.2.2.2"), ("adam", "3.3.3.3")]
    assert suspicious_users(logins) == ["adam", "zoe"]


def test_suspicious_none():
    assert suspicious_users([], max_ips=2) == []
