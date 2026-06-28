#!/usr/bin/env python3
"""
Script to display the research brief.
"""

import pathlib

def main() -> None:
    brief_path = pathlib.Path(__file__).parent / "brief.md"
    if brief_path.is_file():
        print(brief_path.read_text(encoding="utf-8"))
    else:
        print("Brief not found.")

if __name__ == "__main__":
    main()
