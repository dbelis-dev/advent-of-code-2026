from __future__ import annotations

import argparse
import sys
from pathlib import Path


def load_input(path: str | Path) -> str:
    return Path(path).read_text(encoding="utf-8").rstrip("\n")


def _default_input_path() -> Path:
    main_file = Path(getattr(sys.modules.get("__main__"), "__file__", "")).resolve()
    candidates = [
        Path.cwd() / "input.txt",          # old behavior when running from folder
        main_file.parent / "input.txt",    # same folder as solution.py
        main_file.parent.parent / "input.txt",  # e.g. day01/src -> day01/input.txt
    ]
    for p in candidates:
        if p.exists():
            return p
    return Path("input.txt")


def load_input_from_cli(default_path: str | None = None) -> str:
    parser = argparse.ArgumentParser()
    parser.add_argument("-i", "--input", default=default_path, help="Path to input file")
    args = parser.parse_args()

    path = Path(args.input) if args.input else _default_input_path()
    return load_input(path)