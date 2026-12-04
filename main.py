"""Write the chosen apology for The Apology After the Wrong Fix.
The bounty reads the submission from /output/entry.txt.
"""

from pathlib import Path

# The entry is a single line with no trailing newline.
LINE = "Sorry, I fixed the wrong bug. I found the one typo in your crash report and told you to try again."


if __name__ == "__main__":
    # The bounty accepts entries between 1 and 200 characters inclusive.
    if not 1 <= len(LINE) <= 200:
        raise ValueError("The entry must contain 1 to 200 characters.")

    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(LINE.encode("utf-8"))
