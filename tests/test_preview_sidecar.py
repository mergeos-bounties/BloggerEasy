"""Tests for responsive preview HTML sidecar (issue #78)."""

from __future__ import annotations

from pathlib import Path

from bloggereasy.export.preview_sidecar import (
    BREAKPOINTS,
    preview_sidecar_path,
    structure_to_responsive_preview_html,
    write_preview_sidecar,
)
from bloggereasy.export.writer import write_theme_with_preview
from bloggereasy.integrations.sdk import generate_from_html

SAMPLES = Path(__file__).resolve().parents[1] / "data" / "samples" / "html"


def test_preview_sidecar_path_next_to_xml(tmp_path: Path) -> None:
    xml = tmp_path / "theme.xml"
    assert preview_sidecar_path(xml) == tmp_path / "theme.preview.html"


def test_structure_to_responsive_preview_has_breakpoints() -> None:
    structure = {
        "title": "Responsive Demo",
        "colors": {"primary": "#112233", "secondary": "#445566"},
        "layout": "two-column",
        "features": {"sidebar": True},
        "template": "portfolio",
    }
    html = structure_to_responsive_preview_html(structure)
    assert "<!DOCTYPE html>" in html
    assert "Responsive Demo" in html
    assert "responsive preview" in html.lower()
    assert "#112233" in html
    assert 'data-breakpoint="mobile"' in html
    assert 'data-breakpoint="tablet"' in html
    assert 'data-breakpoint="desktop"' in html
    assert html.count("<iframe") == len(BREAKPOINTS)
    assert "srcdoc=" in html
    assert "@media" in html
    assert "Sidebar" in html
    # iframe layout widths must match breakpoints so CSS media queries apply
    assert 'data-width="375"' in html
    assert 'data-width="768"' in html
    assert 'data-width="1100"' in html
    assert 'width="375"' in html
    assert 'width="768"' in html
    assert 'width="1100"' in html
    assert "transform:scale(" in html


def test_write_preview_sidecar_creates_file(tmp_path: Path) -> None:
    xml = tmp_path / "demo.xml"
    xml.write_text("<xml/>", encoding="utf-8")
    path = write_preview_sidecar({"title": "Sidecar Blog"}, xml)
    assert path == tmp_path / "demo.preview.html"
    assert path.exists()
    text = path.read_text(encoding="utf-8")
    assert "Sidecar Blog" in text
    assert "Mobile" in text and "Tablet" in text and "Desktop" in text


def test_write_theme_with_preview_emits_both(tmp_path: Path) -> None:
    xml_path, preview_path = write_theme_with_preview(
        "<Theme>ok</Theme>",
        tmp_path / "out.xml",
        {"title": "Pair Export"},
    )
    assert xml_path.exists()
    assert preview_path.exists()
    assert preview_path.name == "out.preview.html"
    assert "Pair Export" in preview_path.read_text(encoding="utf-8")


def test_generate_from_html_writes_preview_sidecar(tmp_path: Path) -> None:
    out = tmp_path / "portfolio.xml"
    result = generate_from_html(SAMPLES / "portfolio.html", out, template="portfolio")

    preview = Path(result["preview_output"])
    assert out.exists()
    assert preview == tmp_path / "portfolio.preview.html"
    assert preview.exists()
    text = preview.read_text(encoding="utf-8")
    assert "<!DOCTYPE html>" in text
    assert result["preview_bytes"] == preview.stat().st_size
    assert result["preview_bytes"] > 500
    assert 'data-breakpoint="mobile"' in text
    assert 'data-breakpoint="tablet"' in text
    assert 'data-breakpoint="desktop"' in text
    assert text.count("<iframe") == 3


def test_preview_escapes_hostile_title(tmp_path: Path) -> None:
    path = write_preview_sidecar(
        {"title": '<script>alert("x")</script>'},
        tmp_path / "safe.xml",
    )
    text = path.read_text(encoding="utf-8")
    assert "<script>alert" not in text
    assert "&lt;script&gt;" in text


def test_preview_rejects_unsafe_css_color_injection() -> None:
    html = structure_to_responsive_preview_html(
        {"colors": {"primary": "red;body{display:none}"}}
    )
    assert "display:none" not in html
    assert "#1a73e8" in html  # falls back to default primary
