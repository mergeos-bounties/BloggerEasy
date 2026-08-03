from __future__ import annotations

from pathlib import Path

from bloggereasy.export.preview_sidecar import write_preview_sidecar


def write_theme(xml: str, out_path: Path) -> Path:
    """Write theme XML to ``out_path``."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(xml, encoding="utf-8")
    return out_path


def write_theme_with_preview(
    xml: str,
    out_path: Path,
    structure: dict,
) -> tuple[Path, Path]:
    """Write theme XML and a responsive HTML preview sidecar beside it.

    Returns ``(xml_path, preview_path)``.
    """
    xml_path = write_theme(xml, out_path)
    preview_path = write_preview_sidecar(structure, xml_path)
    return xml_path, preview_path
