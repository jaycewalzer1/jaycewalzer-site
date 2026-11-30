"""Fail if index.html points at a local file that isn't in the repo.

    python3 tools/check.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
page = (ROOT / "index.html").read_text()
refs = set(re.findall(r'(?:src|href|poster)="([^"#?:]+)"', page))
missing = sorted(r for r in refs if not (ROOT / r).exists())
for r in missing:
    print(f"missing: {r}")
print(f"{len(refs)} local links, {len(missing)} missing")
sys.exit(1 if missing else 0)
