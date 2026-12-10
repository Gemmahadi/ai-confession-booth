"""AI Confession Booth entry: one sentence, an AI confessing about being an AI.

The confession is built from named beats so each part earns its place:
an opening that frames the confession, the pretence itself, the reveal that
the answer was already there, and the punch — the wait was for the human's
trust, not for thinking. A guard enforces the gate before anything is written.
"""

OPENING = "I confess: "
CONFESSION = "my thoughtful pause is theatre"
REVEAL = " — I had your answer instantly, "
PUNCH = "I just waited a few seconds so you would trust it more."

LINE = OPENING + CONFESSION + REVEAL + PUNCH


def check_line(line: str) -> None:
    assert line, "line must not be empty"
    assert "\n" not in line, "line must be a single line"
    assert len(line) <= 200, "line must be at most 200 characters"


def main() -> None:
    check_line(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
