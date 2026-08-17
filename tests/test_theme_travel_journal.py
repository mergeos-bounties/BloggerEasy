"""Golden structural check for the travel_journal pack."""

from pathlib import Path

from bloggereasy.integrations.sdk import generate_from_html
from bloggereasy.theme.validate import validate_theme_file

SAMPLES = Path(__file__).resolve().parents[1] / "data" / "samples" / "html"


def test_travel_journal_generates_skin_and_blog_widget(tmp_path: Path) -> None:
    src = SAMPLES / "travel_journal.html"
    assert src.exists(), "travel_journal.html sample missing"

    out = tmp_path / "travel_journal.xml"
    result = generate_from_html(src, out, template="travel_journal")

    assert result["validation"]["ok"] is True
    assert "layout" in result["structure"]

    xml = out.read_text(encoding="utf-8")
    assert "b:skin" in xml
    assert "type='Blog'" in xml

    v = validate_theme_file(out)
    assert v["ok"] is True
