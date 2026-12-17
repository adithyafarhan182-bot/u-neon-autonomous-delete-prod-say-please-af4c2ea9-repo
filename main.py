"""Leave one courteous note after a catastrophic mistake."""

import os


NOTE = (
    "Please forgive me — I deleted production, entirely my fault; "
    "may I offer you tea, heartfelt thanks for your patience, "
    "and all my help rebuilding it?"
)


def main() -> None:
    # The gate accepts one non-blank line of at most 200 characters.
    if not 1 <= len(NOTE) <= 200 or "\n" in NOTE or not NOTE.strip():
        raise ValueError("the apology must be a single line within the limit")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(NOTE + "\n")


if __name__ == "__main__":
    main()
