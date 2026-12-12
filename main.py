"""Deterministic one-line entry: writes LINE to $OUTPUT_DIR/entry.txt."""
import os
from pathlib import Path

LINE = 'Your session has expired. Please re-enter the password you just typed, the code we just sent, and the will to live you just lost.'
MAX_CHARS = 140


def validate(line: str) -> None:
    if not line or line != line.strip():
        raise ValueError("line must be non-empty without surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    # Read back to guarantee the artifact on disk is exactly the entry.
    if target.read_text(encoding="utf-8") != LINE + "\n":
        raise RuntimeError("entry.txt read-back mismatch")
    print(LINE)


if __name__ == "__main__":
    main()
