import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load():
    return json.loads(REPORT.read_text())


def test_total_requests():
    """Criterion 1: report.json total_requests equals count of all log lines."""
    assert _load().get("total_requests") == 6


def test_unique_ips():
    """Criterion 2: report.json unique_ips equals count of distinct client IPs."""
    assert _load().get("unique_ips") == 3


def test_top_path():
    """Criterion 3: report.json top_path is the most-requested request path."""
    assert _load().get("top_path") == "/index.html"