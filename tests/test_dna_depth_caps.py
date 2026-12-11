"""Depth-cap regression tests for DNA decoding (security review A2).

A malicious .egp could nest ParentDNA descriptors thousands of levels deep
and exhaust the Python call stack during recursive decoding. decode_dna now
caps ParentDNA recursion at MAX_DNA_DEPTH levels and XML element nesting at
MAX_DNA_ELEMENT_DEPTH, raising ValueError past either limit.
"""

import time
from dataclasses import asdict
from html import escape

import pytest

from pyegp_parser.parsers.dna_parser import MAX_DNA_DEPTH, decode_dna
from pyegp_parser.redaction import redact


def _dna(inner: str = "") -> str:
    return f"<DNA><Type>t</Type><Name>n</Name><Version>1</Version>{inner}</DNA>"


def _inline_chain(depth: int) -> str:
    """DNA with ParentDNA nested `depth` levels deep as child elements."""
    cur = _dna()
    for _ in range(depth):
        cur = _dna(f"<ParentDNA>{cur}</ParentDNA>")
    return cur


def _escaped_chain(depth: int) -> str:
    """DNA with ParentDNA nested `depth` levels deep as escaped text."""
    cur = _dna()
    for _ in range(depth):
        cur = _dna(f"<ParentDNA>{escape(cur)}</ParentDNA>")
    return cur


def _parent_count(descriptor) -> int:
    count = 0
    while descriptor.parent_dna is not None:
        count += 1
        descriptor = descriptor.parent_dna
    return count


def test_inline_depth_1500_raises_quickly():
    start = time.monotonic()
    with pytest.raises(ValueError):
        # The element cap fires first for this payload shape; either cap
        # raising ValueError (not RecursionError) is the contract.
        decode_dna(_inline_chain(1500))
    assert time.monotonic() - start < 5


def test_escaped_depth_1500_raises():
    # No wall-clock assert here: the multi-MB escaped payload is parsed
    # (and unescaped) a few times before the recursion cap fires, which
    # takes seconds on slow CI runners. The contract is that the cap
    # raises ValueError instead of recursing to the depth of the payload.
    with pytest.raises(ValueError):
        decode_dna(_escaped_chain(1500))


def test_inline_depth_at_cap_succeeds():
    descriptor = decode_dna(_inline_chain(MAX_DNA_DEPTH))
    assert _parent_count(descriptor) == MAX_DNA_DEPTH


def test_inline_depth_one_past_cap_raises():
    with pytest.raises(ValueError, match="ParentDNA nesting exceeds 32 levels"):
        decode_dna(_inline_chain(MAX_DNA_DEPTH + 1))


def test_escaped_depth_one_past_cap_raises():
    with pytest.raises(ValueError, match="ParentDNA nesting exceeds 32 levels"):
        decode_dna(_escaped_chain(MAX_DNA_DEPTH + 1))


def test_element_depth_cap_raises():
    # 100 inline levels put ~202 elements on the root's depth path, past the
    # 128 element cap, which must fire with its own message.
    with pytest.raises(ValueError, match="element nesting exceeds 128 levels"):
        decode_dna(_inline_chain(100))


def test_at_cap_survives_serialise_and_redact():
    descriptor = decode_dna(_inline_chain(MAX_DNA_DEPTH))
    data = asdict(descriptor)  # serializer's dataclass conversion path
    redacted, _count = redact(data)
    depth = 0
    node = redacted
    while node.get("parent_dna") is not None:
        depth += 1
        node = node["parent_dna"]
    assert depth == MAX_DNA_DEPTH
