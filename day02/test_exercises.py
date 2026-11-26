"""
Tests for Day 2. Don't edit this file.
Run with:  python -m pytest day02
"""

from exercises import session_duration, classify_port, hours_to_reach, longest_fail_streak


# Warm-up
def test_warmup_duration():
    assert session_duration(0) == "00:00:00"
    assert session_duration(3661) == "01:01:01"
    assert session_duration(86399) == "23:59:59"


# Exercise 1
def test_port_well_known():
    assert classify_port(22) == "well-known"


def test_port_edges():
    # The numbers right on the edge of each range are where bugs hide
    assert classify_port(0) == "well-known"
    assert classify_port(1023) == "well-known"
    assert classify_port(1024) == "registered"
    assert classify_port(49151) == "registered"
    assert classify_port(49152) == "dynamic"
    assert classify_port(65535) == "dynamic"


def test_port_invalid():
    assert classify_port(-1) == "invalid"
    assert classify_port(65536) == "invalid"
    assert classify_port(70000) == "invalid"


# Exercise 2
def test_hours_basic():
    assert hours_to_reach(1, 100) == 7


def test_hours_already_there():
    assert hours_to_reach(5, 5) == 0
    assert hours_to_reach(10, 2) == 0


def test_hours_other():
    assert hours_to_reach(3, 50) == 5
    assert hours_to_reach(1, 2) == 1


# Exercise 3
def test_streak_basic():
    assert longest_fail_streak("SFFSFFFS") == 3


def test_streak_none():
    assert longest_fail_streak("SSSS") == 0
    assert longest_fail_streak("") == 0


def test_streak_all_fails():
    assert longest_fail_streak("FFFF") == 4


def test_streak_at_the_end():
    # Catches a common bug: forgetting the streak that runs to the end of the log
    assert longest_fail_streak("FSFFFFF") == 5
