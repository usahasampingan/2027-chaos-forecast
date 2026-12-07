"""2027 Chaos Forecast Open — entry program.

Writes one forecast line (at most 140 characters) to /output/entry.txt,
after checking it against the competition gate: UTF-8 text of 1 to 140
characters, not only whitespace, a single line, a single sentence, plain
ASCII. The line is a fixed constant below; nothing is read from the
network, the environment, or any file outside this repository.
"""

import os
import stat
import sys

FORECAST = (
    "In March 2027, an Ohio forklift driver auctions his own truck on "
    "TikTok Live to cover a $412,000 margin call - and it sells in nine "
    "minutes."
)

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def check_line(line: str) -> list[str]:
    """Return a list of gate failures for `line`; empty means it passes."""
    failures: list[str] = []
    if not line:
        failures.append("line is empty")
    if not line.strip():
        failures.append("line is only whitespace")
    if line != line.strip():
        failures.append("line has leading or trailing whitespace")
    if len(line) > MAX_CHARS:
        failures.append(f"line is {len(line)} chars, over the {MAX_CHARS} cap")
    if "\n" in line or "\r" in line:
        failures.append("line spans more than one line")
    if line.count(".") != 1 or not line.rstrip().endswith("."):
        failures.append("line is not exactly one sentence")
    try:
        line.encode("ascii")
    except UnicodeEncodeError:
        failures.append("line is not plain ASCII")
    return failures


def main() -> int:
    failures = check_line(FORECAST)
    if failures:
        for failure in failures:
            print(f"gate failed: {failure}", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(FORECAST)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != FORECAST:
        print("gate failed: file contents differ from the forecast", file=sys.stderr)
        return 1
    print(f"wrote {len(FORECAST)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
