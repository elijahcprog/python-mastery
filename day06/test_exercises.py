"""
Tests for Day 6. Don't edit this file.
Run with:  python -m pytest day06

`tmp_path` (used below) is a pytest feature: pytest creates a fresh, empty
temporary folder for that test, so the tests never touch your real files.
"""

from pathlib import Path

from exercises import suspicious_users, parse_line, count_failures_in_file, write_report

LOG_PATH = Path(__file__).parent / "auth.log"


# Warm-up
def test_warmup_suspicious():
    logins = [("alice", "1.1.1.1"), ("alice", "3.3.3.3"), ("alice", "4.4.4.4"),
              ("bob", "2.2.2.2"), ("bob", "2.2.2.2")]
    assert suspicious_users(logins, max_ips=2) == ["alice"]
    assert suspicious_users(logins, max_ips=0) == ["alice", "bob"]


# Exercise 1
def test_parse_basic():
    assert parse_line("2026-12-01 09:15:02 FAIL alice 10.0.0.5") == {
        "date": "2026-12-01", "time": "09:15:02", "status": "FAIL",
        "user": "alice", "ip": "10.0.0.5",
    }


def test_parse_strips_whitespace_and_newline():
    result = parse_line("   2026-12-01 09:20:11 OK bob 172.16.0.3   \n")
    assert result["user"] == "bob"
    assert result["ip"] == "172.16.0.3"
    assert result["status"] == "OK"


# Exercise 2
def test_count_from_sample_file():
    assert count_failures_in_file(LOG_PATH) == {"alice": 3, "carol": 1, "bob": 1}


def test_count_skips_comments_and_blanks(tmp_path):
    log = tmp_path / "mini.log"
    log.write_text(
        "# just a comment\n"
        "\n"
        "    \n"
        "2026-12-01 10:00:00 FAIL dave 1.1.1.1\n"
        "2026-12-01 10:00:05 OK dave 1.1.1.1\n",
        encoding="utf-8",
    )
    assert count_failures_in_file(log) == {"dave": 1}


def test_count_no_failures(tmp_path):
    log = tmp_path / "clean.log"
    log.write_text("2026-12-01 10:00:00 OK erin 1.1.1.1\n", encoding="utf-8")
    assert count_failures_in_file(log) == {}


# Exercise 3
def test_report_exact_contents(tmp_path):
    out = tmp_path / "report.txt"
    flagged = write_report({"alice": 3, "carol": 1, "bob": 1}, out)
    assert flagged == 1
    assert out.read_text(encoding="utf-8") == (
        "SECURITY REPORT\n"
        "===============\n"
        "alice       3  ALERT\n"
        "bob         1\n"
        "carol       1\n"
    )


def test_report_custom_threshold(tmp_path):
    out = tmp_path / "report.txt"
    flagged = write_report({"alice": 3, "bob": 1}, out, threshold=1)
    assert flagged == 2
    lines = out.read_text(encoding="utf-8").splitlines()
    assert lines[2] == "alice       3  ALERT"
    assert lines[3] == "bob         1  ALERT"


def test_report_overwrites_old_file(tmp_path):
    out = tmp_path / "report.txt"
    out.write_text("OLD JUNK\n", encoding="utf-8")
    write_report({"zed": 10}, out)
    assert "OLD JUNK" not in out.read_text(encoding="utf-8")


def test_report_empty(tmp_path):
    out = tmp_path / "report.txt"
    assert write_report({}, out) == 0
    assert out.read_text(encoding="utf-8") == "SECURITY REPORT\n===============\n"
