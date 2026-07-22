import json
from pathlib import Path

REPORT = Path("/app/report.json")


def load_report():
    assert REPORT.exists(), "report.json not found"
    with REPORT.open() as f:
        return json.load(f)


def test_total_requests():
    """Success Criterion 2"""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Success Criterion 3"""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Success Criterion 4"""
    report = load_report()
    assert report["top_path"] == "/index.html"