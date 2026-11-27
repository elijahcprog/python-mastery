"""
Tests for Day 3. Don't edit this file.
Run with:  python -m pytest day03
"""

from exercises import (
    longest_fail_streak,
    has_digit,
    has_upper,
    is_strong_password,
    risk_score,
    risk_level,
    assess_login,
)


# Warm-up
def test_warmup_streak():
    assert longest_fail_streak("SFFSFFFS") == 3
    assert longest_fail_streak("") == 0
    assert longest_fail_streak("FSFFFFF") == 5


# Exercise 1
def test_has_digit():
    assert has_digit("hunter2") is True
    assert has_digit("2hunter") is True
    assert has_digit("hunter") is False
    assert has_digit("") is False


def test_has_upper():
    assert has_upper("Hunter") is True
    assert has_upper("huntER") is True
    assert has_upper("hunter") is False
    assert has_upper("1234") is False


# Exercise 2
def test_strong_password():
    assert is_strong_password("Hunter2024") is True


def test_weak_passwords():
    assert is_strong_password("hunter2024") is False   # no uppercase
    assert is_strong_password("HunterHunter") is False # no digit
    assert is_strong_password("Hunt3r") is False       # too short


def test_custom_min_length():
    assert is_strong_password("Hunt3r", 6) is True
    assert is_strong_password("Hunter2024", min_length=12) is False


# Exercise 3
def test_risk_score_basic():
    assert risk_score(0) == 0
    assert risk_score(2) == 20


def test_risk_score_cap():
    assert risk_score(5) == 50
    assert risk_score(9) == 50


def test_risk_score_flags():
    assert risk_score(1, is_admin=True) == 40
    assert risk_score(0, new_country=True) == 20
    assert risk_score(6, is_admin=True, new_country=True) == 100


def test_risk_level_edges():
    assert risk_level(0) == "low"
    assert risk_level(29) == "low"
    assert risk_level(30) == "medium"
    assert risk_level(69) == "medium"
    assert risk_level(70) == "high"


def test_assess_login():
    assert assess_login(2) == "low (20)"
    assert assess_login(1, new_country=True) == "medium (30)"
    assert assess_login(6, is_admin=True, new_country=True) == "high (100)"
