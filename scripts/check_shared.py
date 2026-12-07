"""Strážce jedné pravdy: názvy metrik Playermakeru a barvy smí žít jen v shared/.

Šablony a moduly berou názvy z shared/metric_catalog.py a barvy z shared/design_tokens.py.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from shared.metric_catalog import METRIC_CATALOG  # noqa: E402

SKIP_DIRS = {".git", ".venv", "venv", "shared", "tests", "migrations", "docs", "scripts",
             ".claude", "__pycache__"}
SUFFIXES = {".py", ".html", ".css", ".js"}
HEX_COLOR = re.compile(r"#[0-9A-Fa-f]{6}\b")
NAMES = sorted({m.original_name for m in METRIC_CATALOG}, key=len, reverse=True)


def main() -> int:
    problems = []
    for path in ROOT.rglob("*"):
        rel = path.relative_to(ROOT)
        if path.suffix not in SUFFIXES or SKIP_DIRS & set(rel.parts):
            continue
        for no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if HEX_COLOR.search(line):
                problems.append(f"{rel}:{no}: barva mimo shared/design_tokens.py")
            for name in NAMES:
                if f'"{name}"' in line or f"'{name}'" in line or f">{name}<" in line:
                    problems.append(f"{rel}:{no}: název metriky „{name}“ mimo katalog")
    for p in problems:
        print(p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
