# file-deduplicator

A small command line tool that scans a folder and lists files with identical content, so you can see how much disk space duplicates waste. It never deletes or moves anything; it only reports.

This is a learning project written to practise Python packaging, file handling and testing with pytest.

## Problem it solves

Downloads, photo exports and project folders slowly fill up with copies of the same file under different names. Comparing names is unreliable, so this tool compares content.

## Features

- Three-stage matching: group by file size, then by a hash of the first 4 KB, then confirm with a full SHA-256 hash. Most files are never fully read.
- Text report or JSON output (--json) for use in scripts.
- Reports the total space that could be freed by keeping one copy per group.
- Skips symbolic links and unreadable files instead of crashing.
- Optional --min-size filter; empty files are ignored by default.
- Exit codes: 0 no duplicates, 1 duplicates found, 2 bad input.

## Tech stack

Python 3.9+ standard library only (hashlib, os, argparse, json). pytest for tests.

## Project structure

~~~
file-deduplicator/
  dedup/
    __init__.py     version
    __main__.py     python -m dedup entry point
    cli.py          argument parsing and exit codes
    hasher.py       full and quick content hashing
    scanner.py      directory walk and duplicate grouping
    report.py       text/JSON formatting, wasted space
  tests/
    conftest.py
    test_hasher.py
    test_scanner.py
    test_cli.py
  pyproject.toml
  requirements-dev.txt
~~~

## Setup

~~~
git clone https://github.com/Asm-Rumman/python-file-deduplicator.git
cd python-file-deduplicator
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
~~~

## Usage

~~~
python -m dedup ~/Downloads
python -m dedup ~/Downloads --min-size 1024
python -m dedup ~/Downloads --json
~~~

Example text output (described): for each group it prints a line such as "Group 1 (2.0 KB each, 2 copies)", then the file paths indented below it, and finally "Space that could be freed: 2.0 KB". With no duplicates it prints "No duplicate files found."

## Running the tests

~~~
pytest
~~~

The tests build temporary folders with pytest's tmp_path fixture, so they never touch real files.

## Limitations and next steps

- Reports only; an interactive "keep one, remove the rest" mode is a possible next step.
- Hard links to the same file are listed as duplicates.
- Hashing is single-threaded; a thread pool could speed up large folders.
- Possible additions: ignore patterns, a progress bar, CSV export.
