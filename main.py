"""Write the one-line entry for 'Your Phone at 3%: A One-Line Comedy Contest'.

Angle, chosen to differ from our earlier entries in this contest (a 2 a.m.
search-history reading and an unmuted dying wish): the phone is not
begging for its charger or confessing anything. Like the winning
fridge-profile lines, it is an appliance that has silently watched its
owner all day, so it spends its last words reading out the one report
only it could give -- the owner's screen time -- and the twist is that
the owner, not the phone, is the one being pronounced dead.
"""

import os
import sys

LINE = (
    "My dying words are your screen-time report: 9 hours, "
    "214 pickups today, and somehow I'm the one dying."
)
MAX_CHARS = 140


def validate(line: str) -> None:
    """Hold the line to the contest gate before writing anything."""
    if not line.strip():
        raise ValueError("entry is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over {MAX_CHARS}")
    if line != line.strip() or "\n" in line:
        raise ValueError("entry must be a single trimmed line")
    # One sentence: a single terminal period, no earlier full stops.
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    line.encode("utf-8")  # gate requires UTF-8 text


def output_path() -> str:
    """The grader reads /output/entry.txt; fall back locally for testing."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main() -> int:
    validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)}/{MAX_CHARS} chars to {path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
