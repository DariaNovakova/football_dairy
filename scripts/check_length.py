"""Strážce: soubor delší než 300 řádků je důvod ho rozdělit."""
import sys
from pathlib import Path

LIMIT = 300
ROOT = Path(__file__).resolve().parent.parent
SKIP = {".git", ".venv", "venv", "node_modules", "migrations", "__pycache__"}
SUFFIXES = {".py", ".html", ".css", ".js"}


def main() -> int:
    too_long = []
    for path in ROOT.rglob("*"):
        if path.suffix in SUFFIXES and not SKIP & set(path.relative_to(ROOT).parts):
            lines = len(path.read_text(encoding="utf-8").splitlines())
            if lines > LIMIT:
                too_long.append(f"{path.relative_to(ROOT)}: {lines} řádků")
    for item in too_long:
        print(f"PŘÍLIŠ DLOUHÉ  {item}")
    return 1 if too_long else 0


if __name__ == "__main__":
    sys.exit(main())
