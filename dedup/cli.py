"""Command line interface."""
import argparse
import os
import sys

from . import __version__
from .report import to_json, to_text
from .scanner import find_duplicates


def build_parser():
    p = argparse.ArgumentParser(prog="dedup", description="Find duplicate files.")
    p.add_argument("root", help="folder to scan")
    p.add_argument("--min-size", type=int, default=1, help="ignore files smaller than N bytes")
    p.add_argument("--json", action="store_true", help="print JSON instead of text")
    p.add_argument("--version", action="version", version=__version__)
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    if not os.path.isdir(args.root):
        print("error: not a directory: " + args.root, file=sys.stderr)
        return 2
    groups = find_duplicates(args.root, min_size=args.min_size)
    print(to_json(groups) if args.json else to_text(groups))
    return 1 if groups else 0


if __name__ == "__main__":
    sys.exit(main())
