#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Author: @spacemany2k38
# 2026-12-03

"""Hex dump formatting: offset, hex bytes, printable text."""

from typing import BinaryIO, Iterator, Optional

BLOCK = 65536


def format_line(offset: int, chunk: bytes, width: int) -> str:
    """Format one row: 8 digit offset, hex bytes, ASCII column."""
    hexed = " ".join(f"{byte:02x}" for byte in chunk)
    text = "".join(chr(byte) if 32 <= byte < 127 else "." for byte in chunk)
    return f"{offset:08x}  {hexed:<{width * 3 - 1}}  |{text}|"


def _skip(stream: BinaryIO, count: int) -> int:
    """Read and discard count bytes. Works on pipes, which cannot seek."""
    skipped = 0
    while skipped < count:
        block = stream.read(min(BLOCK, count - skipped))
        if not block:
            break
        skipped += len(block)
    return skipped


def dump(
    stream: BinaryIO,
    width: int = 16,
    skip: int = 0,
    limit: Optional[int] = None,
) -> Iterator[str]:
    """Yield hex dump rows for a binary stream."""
    offset = _skip(stream, skip)
    remaining = limit
    while remaining is None or remaining > 0:
        size = width if remaining is None else min(width, remaining)
        chunk = stream.read(size)
        if not chunk:
            break
        yield format_line(offset, chunk, width)
        offset += len(chunk)
        if remaining is not None:
            remaining -= len(chunk)
