"""Guards the roadmap layout so sections and the tracker stay in sync."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SECTIONS = sorted(p for p in ROOT.iterdir() if p.is_dir() and re.match(r"\d{2}-", p.name))


def test_every_section_has_readme():
    assert len(SECTIONS) == 13
    for section in SECTIONS:
        assert (section / "README.md").is_file(), section.name


def test_root_readme_links_every_section():
    readme = (ROOT / "README.md").read_text()
    for section in SECTIONS:
        assert f"]({section.name}/)" in readme, section.name


def test_tracker_has_checkboxes():
    readme = (ROOT / "README.md").read_text()
    assert len(re.findall(r"^- \[[ x]\] ", readme, flags=re.M)) >= 80
