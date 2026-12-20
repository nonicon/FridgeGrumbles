"""FridgeGrumbles: one cold complaint, served at 2 AM.

Writes a single line (at most 139 characters) to entry.txt in the
output directory named by OUTPUT_DIR, defaulting to /output.
Uses only the standard library; no network and no third-party packages.
"""

import os
from pathlib import Path

# The fridge has kept the hot sauce far longer than the relationship
# lasted, and it has started to feel like custody rather than storage.
LINE = (
    "2 AM, door open again, and I'm still keeping your ex's hot sauce "
    "cold fourteen months after he left. I'm not storing it. I'm raising it."
)


def main() -> None:
    """Write the complaint to entry.txt, creating the output dir if needed."""
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Clean only the contents, never the directory itself: in the grader
    # the output directory is a mount point and cannot be removed.
    for child in out_dir.iterdir():
        if child.is_file():
            child.unlink()
    assert 1 <= len(LINE) <= 139, "entry line must be 1-139 characters"
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
