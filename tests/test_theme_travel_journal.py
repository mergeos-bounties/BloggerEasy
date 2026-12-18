from __future__ import annotations

from pathlib import Path

from bloggereasy.integrations.sdk import generate_from_html

SAMPLES = Path(__file__).resolve().parents[1] / "data" / "samples" / "html"
TEMPLATES = Path(__file__).resolve().parents[1] / "data" / "templates"


def test_travel_journal_gen_produces_valid_xml(tmp_path: Path) -> None:
    out = tmp_path / "travel_journal.xml"
    result = generate_from_html(SAMPLES / "travel_journal.html", out, template="simple")
    assert result["validation"]["ok"], result["validation"]
    assert out.exists()
    text = out.read_text(encoding="utf-8")
    assert "b:skin" in text
    assert "Blog" in text


def test_dark_dev_gen_produces_valid_xml(tmp_path: Path) -> None:
    out = tmp_path / "dark_dev.xml"
    result = generate_from_html(SAMPLES / "dark_dev.html", out, template="simple")
    assert result["validation"]["ok"], result["validation"]
    assert out.exists()
    text = out.read_text(encoding="utf-8")
    assert "b:skin" in text
    assert "Blog" in text


def test_travel_journal_golden_xml_exists() -> None:
    golden = TEMPLATES / "travel_journal.xml"
    assert golden.exists()
    text = golden.read_text(encoding="utf-8")
    assert "b:skin" in text
    assert "Travel journal sample for BloggerEasy" in text


def test_dark_dev_golden_xml_exists() -> None:
    golden = TEMPLATES / "dark_dev.xml"
    assert golden.exists()
    text = golden.read_text(encoding="utf-8")
    assert "b:skin" in text
    assert "Dark developer blog" in text
