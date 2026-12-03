#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Author: @spacemany2k38
# 2026-12-03

import os
import sys
from pathlib import Path

if __name__ == "__main__" and __package__ is None:
    sys.path.append(str(Path(__file__).resolve().parent.parent))
    __package__ = "app"

from app import __version__
from app.core.dump import dump
from app.utils.doc_reader import format_help, read_app_doc

NAME = "octet"
NUMERIC_FLAGS = {"-n": "limit", "-s": "skip", "-w": "width"}


def print_help() -> None:
    print(format_help(NAME))


def print_version() -> None:
    print(read_app_doc(NAME).get("version", __version__))


def _die(message: str) -> None:
    print(f"{NAME}: {message}", file=sys.stderr)
    sys.exit(1)


def _number(flag: str, text: str) -> int:
    try:
        value = int(text, 0)
    except ValueError:
        _die(f"{flag} needs a whole number, got: {text}")
    if value < 0 or (flag == "-w" and value == 0):
        _die(f"{flag} is out of range: {text}")
    return value


def main() -> int:
    args = sys.argv[1:]

    if args and args[0] in ("-h", "--help", "help"):
        print_help()
        return 0

    if args and args[0] in ("-v", "--version"):
        print_version()
        return 0

    settings = {"limit": None, "skip": 0, "width": 16}
    source = None
    index = 0
    while index < len(args):
        arg = args[index]
        if arg in NUMERIC_FLAGS:
            index += 1
            if index >= len(args):
                _die(f"{arg} requires a number")
            settings[NUMERIC_FLAGS[arg]] = _number(arg, args[index])
        elif arg.startswith("-") and arg != "-":
            _die(f"unknown option: {arg}")
        elif source is not None:
            _die("only one file at a time")
        else:
            source = arg
        index += 1

    if source is None and sys.stdin.isatty():
        print_help()
        return 0

    try:
        if source in (None, "-"):
            stream = sys.stdin.buffer
        else:
            stream = open(source, "rb")
        with stream:
            for line in dump(stream, **settings):
                print(line)
    except BrokenPipeError:
        # The reader went away (octet big.bin | head). Not an error.
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
    except OSError as error:
        _die(f"{source}: {error.strerror}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
