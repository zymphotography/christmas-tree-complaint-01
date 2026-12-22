"""Print the Christmas tree's one-line complaint and save it as the entry."""

from pathlib import Path

COMPLAINT = (
    "Three weeks holding your crooked star, a dry water bowl, and the cat "
    "at 3 a.m. — and at six you wake me to watch you shred paper on my roots."
)


def main() -> None:
    assert len(COMPLAINT) <= 200, len(COMPLAINT)
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(COMPLAINT + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(COMPLAINT + "\n", encoding="utf-8")
    print(COMPLAINT, flush=True)


if __name__ == "__main__":
    main()
