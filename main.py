"""make.fun entry for What the Fridge Grumbles at 2 AM."""

from pathlib import Path

COMPLAINT = (
    "It's 2 AM. My compressor's in sync with your headboard. "
    "I gotta keep your milk cold AND your sex life believable?"
)


def main(output: Path = Path("/output")) -> None:
    if not 1 <= len(COMPLAINT) <= 139 or COMPLAINT.splitlines() != [COMPLAINT]:
        raise ValueError("Expected one line of at most 139 characters")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_bytes(COMPLAINT.encode("utf-8"))


if __name__ == "__main__":
    main()
