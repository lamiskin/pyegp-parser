"""Nesting limit for XML read from untrusted archives."""

import xml.etree.ElementTree as ET

# Maximum element nesting depth accepted in project.xml and task configs (root
# is level 1). Leaves ample headroom over real projects while keeping recursive
# converters far from Python's recursion limit.
MAX_XML_DEPTH = 256


def check_xml_depth(
    root: ET.Element, limit: int = MAX_XML_DEPTH, label: str = "XML"
) -> None:
    """Raise ValueError if the tree nests deeper than *limit* levels.

    Iterative walk (no recursion), counting the root as depth 1.
    """
    stack: list[tuple[ET.Element, int]] = [(root, 1)]
    while stack:
        elem, depth = stack.pop()
        if depth > limit:
            raise ValueError(f"{label} element nesting exceeds {limit} levels")
        stack.extend((child, depth + 1) for child in elem)
