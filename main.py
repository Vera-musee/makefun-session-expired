"""Your Session Has Expired: The One-Line Version That Hurts."""
import os
from pathlib import Path

LINE = (
    "Your session has expired. Please re-enter the password "
    "you just typed, the code we just sent, and the will "
    "to live you just lost."
)


def main() -> None:
    if not LINE.strip() or len(LINE) > 140 or "\n" in LINE or "  " in LINE:
        raise ValueError("line must be one clean line of 1-140 characters")
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
