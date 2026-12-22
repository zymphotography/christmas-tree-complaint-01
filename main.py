"""Christmas tree complaint: emit the one-liner entry."""

import os

LINE = "Three weeks holding your crooked star, a dry water bowl, and the cat at 3 a.m. — and at six you wake me to watch you shred paper on my roots."

assert len(LINE) <= 200


def _write_entry():
    """Persist the line, preferring /output and falling back locally."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


def main():
    _write_entry()
    print(LINE, flush=True)


if __name__ == "__main__":
    main()
