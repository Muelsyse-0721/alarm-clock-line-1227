"""Write the one line said to an alarm clock to /output/entry.txt."""

import os

LINE = (
    "Please, deal: nine minutes of silence and tonight I finally "
    "change your batteries instead of turning you face-down like a hostage again."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
