"""Save the Burnt Rice: exactly three short rescue steps.

Pure Python stdlib. Writes the entry text to /output/entry.txt,
falling back to ./entry.txt when /output is not writable locally.
"""

import os

ENTRY = (
    "1. Off heat; don't stir. Spoon only pale top rice into a clean bowl, "
    "stopping well above the scorched layer\u2014never scrape.\n"
    "2. Spread thin on a plate 5 min to vent smoke; no water, no lid, "
    "so grains stay separate, not mushy.\n"
    "3. Pick out any dark grains, fluff gently, serve."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY.count("\n") == 2
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY
    assert [line[:2] for line in written.splitlines()] == ["1.", "2.", "3."]
    print(path, len(written))


if __name__ == "__main__":
    main()
