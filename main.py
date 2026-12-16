import os
from pathlib import Path

LINE = "My alarm and I are in couples therapy: it screams, I roll over, and we agree to try again in nine minutes."


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
