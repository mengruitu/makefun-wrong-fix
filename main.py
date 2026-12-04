from pathlib import Path

LINE = "Sorry, I fixed the wrong bug. I found the one typo in your crash report and told you to try again."


def main():
    # The entry must contain between 1 and 200 characters.
    if not 1 <= len(LINE) <= 200:
        raise ValueError("LINE must contain 1 to 200 characters")

    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
