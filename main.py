"""Write a one-line wallet horoscope to the output file."""

from pathlib import Path
# Path handling keeps the output location explicit and portable.

LINE = "Next week, Mercury enters your seed phrase; you'll screenshot it, call that backup, and sleep like a newborn: hourly."


def _write(target: Path) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


def main() -> None:
    try:
        _write(Path("/output/entry.txt"))
    except OSError:
        _write(Path("output/entry.txt"))


if __name__ == "__main__":
    main()
