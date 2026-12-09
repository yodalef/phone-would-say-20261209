"""Phone's one-line complaint for the make.fun bounty.

The program holds a single line spoken in the phone's own voice and
writes it to entry.txt under the output directory.
"""

import os

# The line the phone would say if it could talk: it gets blamed for the
# owner's own screen habits every single Sunday.
# The joke turns on the owner gasping at a report the owner made by
# staring at the screen all week, as if the phone did the staring.
PHONE_LINE = (
    "Every Sunday you open my screen time report and gasp "
    "like I forced you to watch six hours of cat videos."
)

MAX_CHARS = 200


def check_line(line, limit):
    """Make sure the line fits the competition's character gate."""
    stripped = line.strip()
    if not stripped:
        raise ValueError("entry line is empty")
    if len(stripped) > limit:
        raise ValueError(
            f"entry line is {len(stripped)} characters, over the {limit} limit"
        )
    return stripped


def emit(line, out_dir):
    """Write the checked line to entry.txt inside the output directory."""
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    return target


if __name__ == "__main__":
    destination = os.environ.get("OUTPUT_DIR", "/output")
    final_line = check_line(PHONE_LINE, MAX_CHARS)
    written_path = emit(final_line, destination)
    print(f"wrote {len(final_line)} characters to {written_path}")
