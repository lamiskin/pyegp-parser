"""Deeply nested XML is rejected with ValueError, not RecursionError."""

import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

import pytest

from pyegp_parser import parse_file
from pyegp_parser.xml_depth import MAX_XML_DEPTH, check_xml_depth

from .fixtures_real_world import EG71_PROJECT, EG81_PROJECT

_CONFIG = "EGTask-jMEojoEY4vOJ6ZPA/EGTask-jMEojoEY4vOJ6ZPA.xml"


def _nested(levels: int) -> str:
    return "<a>" * levels + "x" + "</a>" * levels


def _with_entry(path: Path, name: str, content: str) -> str:
    """Copy the EG 8.1 project with one archive entry replaced."""
    with zipfile.ZipFile(EG81_PROJECT) as src, zipfile.ZipFile(path, "w") as dst:
        assert name in src.namelist()
        for entry in src.namelist():
            dst.writestr(entry, content if entry == name else src.read(entry))
    return str(path)


def test_limit_boundary():
    check_xml_depth(ET.fromstring(_nested(MAX_XML_DEPTH)))
    with pytest.raises(ValueError, match="nesting exceeds 256 levels"):
        check_xml_depth(ET.fromstring(_nested(MAX_XML_DEPTH + 1)))


def test_task_config_at_limit_parses(tmp_path):
    path = _with_entry(tmp_path / "ok.egp", _CONFIG, _nested(MAX_XML_DEPTH))
    assert parse_file(path).tasks


def test_deep_task_config_raises_value_error(tmp_path):
    path = _with_entry(tmp_path / "deep.egp", _CONFIG, _nested(5000))
    with pytest.raises(ValueError, match=r"EGTask .* nesting exceeds"):
        parse_file(path)


def test_deep_project_xml_raises_value_error(tmp_path):
    xml = (
        '<ProjectCollection><Elements><Element Type="SAS.EG.ProjectElements.ExportTask"'
        f' ID="t"><ExportTask><Cfg>{_nested(5000)}</Cfg></ExportTask></Element>'
        "</Elements></ProjectCollection>"
    )
    path = _with_entry(tmp_path / "deep.egp", "project.xml", xml)
    with pytest.raises(ValueError, match="project.xml element nesting exceeds"):
        parse_file(path)


@pytest.mark.parametrize("project", [EG71_PROJECT, EG81_PROJECT])
def test_real_projects_are_far_below_the_limit(project):
    with zipfile.ZipFile(project) as archive:
        raw = archive.read("project.xml")
    encoding = "utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-16-le"
    check_xml_depth(ET.fromstring(raw.decode(encoding)), limit=MAX_XML_DEPTH // 4)
