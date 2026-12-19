#!/usr/bin/env python3
"""Write the Kitchen Libre entry text to /output/entry.txt."""

import os
import tempfile
from pathlib import Path

ENTRY = """Libre-Inspired Kitchen Perfume (one 15 g bottle, original blend)
Weigh on a 0.01 g scale into a clean glass cup:
Top: lavender oil 0.40 g, mandarin oil 0.35 g, blackcurrant bud absolute 0.15 g, petitgrain oil 0.20 g.
Heart: lavender absolute 0.25 g, orange blossom absolute 0.35 g, jasmine absolute 0.30 g.
Base: white musk oil 0.40 g, vanilla absolute 0.30 g, cedarwood oil 0.20 g, ambergris accord 0.10 g.
Beginners: add base first, then heart, then top, then perfumer's alcohol 12.00 g; total formula 15.00 g. Swirl until clear, cap tightly, and macerate in a dark cupboard for 14 days, shaking gently once a day for the first week. Rest 2 days, then funnel into a spray bottle.
Patch test: dab a little on your inner elbow, wait 24 hours, and do not wear it if redness or itching appears.
"""


def write_entry(output: Path) -> None:
    """Validate ENTRY and write it atomically (temp file + os.replace)."""
    if not ENTRY.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if len(ENTRY) > 800:
        raise ValueError(f"entry must be 1-800 characters, got {len(ENTRY)}")
    output.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(
        dir=output.parent, prefix="entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as tmp:
            tmp.write(ENTRY)
            tmp.flush()
            os.fsync(tmp.fileno())
        # mkstemp makes a private 0600 file; the grader reads /output as
        # another user, so the renamed entry must be world-readable.
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, output)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except FileNotFoundError:
            pass
        raise


def main() -> None:
    write_entry(Path("/output/entry.txt"))


if __name__ == "__main__":
    main()
