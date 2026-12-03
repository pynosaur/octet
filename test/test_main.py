#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Author: @spacemany2k38
# 2026-12-03

import io
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.core.dump import dump, format_line


class TestOctet(unittest.TestCase):

    def test_format_line(self):
        self.assertEqual(
            format_line(0, b"Hi\n", 4),
            "00000000  48 69 0a     |Hi.|",
        )

    def test_full_row_has_no_padding(self):
        self.assertEqual(
            format_line(16, b"ABCD", 4),
            "00000010  41 42 43 44  |ABCD|",
        )

    def test_dump_splits_rows(self):
        rows = list(dump(io.BytesIO(bytes(range(20))), width=16))
        self.assertEqual(len(rows), 2)
        self.assertTrue(rows[0].startswith("00000000  00 01 02"))
        self.assertTrue(rows[1].startswith("00000010  10 11 12 13 "))

    def test_empty_stream(self):
        self.assertEqual(list(dump(io.BytesIO(b""))), [])

    def test_skip_moves_the_offset(self):
        rows = list(dump(io.BytesIO(b"abcdefgh"), width=4, skip=4))
        self.assertEqual(rows, ["00000004  65 66 67 68  |efgh|"])

    def test_limit_stops_early(self):
        rows = list(dump(io.BytesIO(b"abcdefgh"), width=4, limit=6))
        self.assertEqual(rows[-1], "00000004  65 66        |ef|")
        self.assertEqual(len(rows), 2)

    def test_skip_past_the_end(self):
        self.assertEqual(list(dump(io.BytesIO(b"abc"), skip=10)), [])

    def test_non_printable_bytes_are_dots(self):
        row = format_line(0, bytes([0, 127, 255, 65]), 4)
        self.assertTrue(row.endswith("|...A|"))


if __name__ == "__main__":
    unittest.main()
