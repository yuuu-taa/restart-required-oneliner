"""Entry for make.fun's "Restart Required to Update" one-liner bounty.

Writes one brutally honest restart popup line to /output/entry.txt,
where the sealed scorer and the pairwise judge read it.
"""

LINE = (
    "Restart required: installing updates now. Your 40 unsaved tabs and the "
    "deck due in 5 minutes send their regards. There is no 'Remind me later.' "
    "There never was."
)


def main() -> None:
    # The gate accepts UTF-8 text of 1 to 199 characters; fail loudly
    # here rather than handing the scorer an invalid entry.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line must not be only whitespace"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
