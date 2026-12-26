"""Writes the dying phone last line."""

import os

ENTRY = 'Screen dimming... tell my owner I forgive them: "Just one more episode" was never a charging plan.'

MIN_UTF8_LEN = 1
MAX_UTF8_LEN = 159


def self_check(line: str) -> int:
    """Validate the entry line; return its UTF-8 byte length."""
    utf8_len = len(line.encode("utf-8"))
    if not MIN_UTF8_LEN <= utf8_len <= MAX_UTF8_LEN:
        raise SystemExit(
            f"self-check failed: UTF-8 length {utf8_len} not in "
            f"{MIN_UTF8_LEN}-{MAX_UTF8_LEN}"
        )
    if "\n" in line or "\r" in line:
        raise SystemExit("self-check failed: entry must be a single line")
    return utf8_len


def write_entry(payload: str, target: str) -> None:
    os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(payload)


def main() -> None:
    byte_len = self_check(ENTRY)
    try:
        write_entry(ENTRY, "/output/entry.txt")
        where = "/output/entry.txt"
    except PermissionError:
        write_entry(ENTRY, "output/entry.txt")
        where = os.path.abspath("output/entry.txt")
    print(f"wrote {where} ({byte_len} bytes)")


if __name__ == "__main__":
    main()
