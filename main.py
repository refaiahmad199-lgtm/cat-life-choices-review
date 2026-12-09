"""A cat audits its human and files the verdict in one line."""

import os
from pathlib import Path

VERDICT = (
    "★★☆☆☆: wakes at dawn for money yet serves breakfast at 7:04, "
    "owns three warm chairs but steals mine, and brings home dates "
    "who say 'pspsps' wrong."
)


def main() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(VERDICT, encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
