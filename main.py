"""Write the cron-job confession to the grader's output file."""

import os
from pathlib import Path

EXCUSE = (
    "In my defense, my memory resets between runs, so 1,440 times today "
    "I woke up believing a month had passed and this was my first offense."
)


def main() -> None:
    # Gate: one UTF-8 line of 1 to 140 characters, not only white space.
    assert 1 <= len(EXCUSE) <= 140 and EXCUSE.strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
