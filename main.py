"""The Funniest Thing Your Washing Machine Would Say.

Writes one first-person line in the washing machine's voice to the
output file the grader reads. The machine has had enough: it gets
crammed full, its door slammed, and then blamed for walking across
the floor on spin cycle.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "You overstuff me, slam my door, and then gasp when I walk "
    "across the floor. I'm not haunted \u2014 I'm furious."
)


def resolve_output_path() -> Path:
    """Pick where entry.txt goes.

    ENTRY_OUT may name a file or a directory. MAKEFUN_OUTPUT_DIR
    names a directory. Fall back to /output/entry.txt, then to
    entry.txt in the current working directory.
    """
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        candidate = Path(entry_out)
        if candidate.suffix == ".txt" or candidate.is_file():
            return candidate
        return candidate / "entry.txt"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        return Path(output_dir) / "entry.txt"
    default = Path("/output/entry.txt")
    try:
        default.parent.mkdir(parents=True, exist_ok=True)
        return default
    except OSError:
        return Path.cwd() / "entry.txt"


def main() -> None:
    target = resolve_output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
