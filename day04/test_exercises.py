"""
Tests for Day 4. Don't edit this file.
Run with:  python -m pytest day04
"""

from exercises import is_palindrome_number, newest_first, risky_ports, compress_log


# Warm-up
def test_warmup_palindrome():
    assert is_palindrome_number(121) is True
    assert is_palindrome_number(-121) is False
    assert is_palindrome_number(10) is False
    assert is_palindrome_number(0) is True
    assert is_palindrome_number(12321) is True


# Exercise 1
def test_newest_basic():
    assert newest_first(["a", "b", "c", "d"], 2) == ["d", "c"]


def test_newest_default():
    assert newest_first(["a", "b", "c", "d"]) == ["d", "c", "b"]


def test_newest_more_than_list():
    assert newest_first(["a", "b"], 10) == ["b", "a"]


def test_newest_zero():
    assert newest_first(["a", "b", "c"], 0) == []


def test_newest_does_not_change_original():
    alerts = ["a", "b", "c"]
    newest_first(alerts, 2)
    assert alerts == ["a", "b", "c"], "Your function changed the original list"


# Exercise 2
def test_risky_basic():
    assert risky_ports([22, 80, 443, 3306, 21]) == [22, 21]


def test_risky_none():
    assert risky_ports([80, 443, 8080]) == []
    assert risky_ports([]) == []


def test_risky_edges():
    assert risky_ports([1023, 1024, 0]) == [1023, 0]


# Exercise 3
def test_compress_basic():
    assert compress_log("SSFFFFS") == [("S", 2), ("F", 4), ("S", 1)]


def test_compress_small():
    assert compress_log("F") == [("F", 1)]
    assert compress_log("") == []


def test_compress_alternating():
    assert compress_log("SFSF") == [("S", 1), ("F", 1), ("S", 1), ("F", 1)]


def test_compress_last_run():
    assert compress_log("SFFF") == [("S", 1), ("F", 3)]
