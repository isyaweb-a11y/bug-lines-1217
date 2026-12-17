"""Self-incriminating bug-report subject line.

The reporter files a perfectly serious complaint about a banking app,
then casually confesses -- in the same breath, without noticing -- that
the PIN he is typing came off a tattoo he had inked on his own ankle
backwards. The blunder is the reporter's, the app is innocent, and the
turn is saved for the very last word.
"""

import os

LINE = (
    "Bug: my banking app rejects the PIN I tattooed "
    "on my left ankle backwards"
)


def main() -> None:
    # Gate from the kit: UTF-8 text, 1-200 characters, not only whitespace.
    # Self-checks beyond the gate: one subject line (no newline), framed
    # as a bug report, and the self-incriminating turn kept on the final
    # word so the line reads in one breath.
    assert 1 <= len(LINE) <= 200, "gate: 1-200 characters"
    assert LINE.strip() == LINE and LINE.strip(), "gate: not only whitespace"
    assert "\n" not in LINE, "one subject line, no newline"
    assert LINE.startswith("Bug: "), "subject line of a bug report"
    assert LINE.endswith("backwards"), "turn lands on the last word"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
