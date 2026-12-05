#!/usr/bin/env python3
"""Write one BTC/USD price call for tomorrow plus one sentence of reasoning, to /output/entry.txt.
"""

import os
from pathlib import Path

LINE = (
    'BTC/USD $43,500 at 16:05 UTC, Sun Dec 6. Bitcoin flash-crashed to $40,800 and flushed $3.8B of liquidations, so the forced selling is done — buyers defended $42,000, and I expect a bounce toward $43,500, capped below $45,000.'
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
