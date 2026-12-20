"""make.fun entry for What the Fridge Grumbles at 2 AM."""

from pathlib import Path

COMPLAINT = (
    "It's 2 AM. My compressor's in sync with your headboard. "
    "I keep your milk cold and your neighbors convinced you're getting laid."
)


def main(output: Path = Path("/output")) -> None:
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(COMPLAINT, encoding="utf-8")


if __name__ == "__main__":
    main()
