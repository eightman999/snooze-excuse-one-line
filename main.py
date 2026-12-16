import os
from pathlib import Path

LINE = "I hit snooze for medical reasons: never wake a man mid-dream, and I was finally winning an argument in that one."


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
