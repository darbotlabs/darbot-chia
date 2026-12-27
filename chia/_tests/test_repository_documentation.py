from __future__ import annotations

import re
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).parents[2]
DOCS_INDEX = REPOSITORY_ROOT / "docs" / "index.md"


def test_repository_documentation_entry_points_are_linked() -> None:
    readme = (REPOSITORY_ROOT / "README.md").read_text(encoding="utf-8")
    html_preview = (REPOSITORY_ROOT / "docs" / "index.html").read_text(encoding="utf-8")

    assert "(docs/index.md)" in readme
    assert "(docs/index.html)" in readme
    assert 'href="index.md"' in html_preview


def test_documentation_covers_required_topics_and_evidence() -> None:
    documentation = DOCS_INDEX.read_text(encoding="utf-8")

    for heading in (
        "## Setup",
        "## Quick start",
        "## Architecture",
        "## Configuration",
        "## APIs and workflows",
        "## Troubleshooting",
        "## Evidence and revision",
    ):
        assert heading in documentation

    assert "574816986b85b6b94e10e81cb68e3e52b9e4128a" in documentation
    assert "Inference:**" in documentation


def test_local_documentation_links_resolve() -> None:
    for document in (REPOSITORY_ROOT / "README.md", DOCS_INDEX, REPOSITORY_ROOT / "docs" / "index.html"):
        contents = document.read_text(encoding="utf-8")
        targets = re.findall(r'(?:\]\(|href=")([^)#"]+)', contents)
        for target in targets:
            if "://" in target or target.startswith("#"):
                continue
            assert (document.parent / target).exists(), f"{document}: unresolved link {target}"
