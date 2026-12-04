from pathlib import Path

# The entry is a single line with no trailing newline.
LINE = "Sorry, I fixed the wrong bug. I found the one typo in your crash report and told you to try again."


def main() -> None:
    # The bounty requires an entry of 1 to 200 characters, inclusive.
    if not 1 <= len(LINE) <= 200:
        raise ValueError("The entry must contain 1 to 200 characters")

    entry_path = Path("/output/entry.txt")
    entry_path.parent.mkdir(parents=True, exist_ok=True)
    entry_path.write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
