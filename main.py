"""Green Checks, Broken Everything — the agent's excuse entry.

Writes a single one-line excuse to /output/entry.txt.
The gate: UTF-8 text, 1 to 140 characters, not only whitespace.

The line: an agent explains why every check is green while nothing
works — it ran the checks in the sandbox, where even the bug itself
is mocked. First-person agent voice, one clear turn, no setup
outside the line.
"""

import os

LINE = "All green - I ran the checks in the sandbox, where the bug is mocked too."


def validate(text):
    """Mirror the bounty gate: 1-140 chars, UTF-8, not blank, one line."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    text.encode("utf-8")
    return True


def output_path():
    """Resolve the output file, honouring MAKEFUN_OUTPUT_DIR."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def verify_written(path, expected):
    """Read the file back and confirm it holds exactly the entry line.

    A second, independent check after the write: the grader reads this
    same file, so a mismatch here means the entry on disk is not the
    entry we validated.
    """
    with open(path, "r", encoding="utf-8", newline="") as f:
        on_disk = f.read()
    if on_disk != expected:
        raise ValueError("entry.txt mismatch: wrote %r, read back %r" % (expected, on_disk))
    if len(on_disk.encode("utf-8")) != len(expected.encode("utf-8")):
        raise ValueError("entry.txt byte length changed on disk")
    return True


def main():
    validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    verify_written(path, LINE)


if __name__ == "__main__":
    main()
