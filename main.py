"""Write the dying laptop's last words to /output/entry.txt."""

import os

LINE = "Tell my charger I loved her. I'm taking your unsaved document with me."


def main() -> None:
    # Guard the entry gate: exactly one line of 1-120 characters.
    assert 1 <= len(LINE) <= 120 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
