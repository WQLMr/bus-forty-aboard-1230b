"""The bus explains itself in exactly one sentence.

Three beats carry the joke: the runner seen through the windscreen,
the timetable already lost, and the forty riders who outranked two
lattes. The beats are joined, checked against the one-sentence gate,
and written to /output/entry.txt.
"""

from pathlib import Path

BEATS = (
    "I saw you sprinting with a coffee in each hand "
    "and your card still in your teeth",
    "but I was four minutes late with forty people aboard",
    "so I saved the forty and left the lattes to fend for themselves",
)
LIMIT = 280


def compose(beats: tuple) -> str:
    """Join the beats into a single punctuated sentence."""
    return ", ".join(beats) + "."


def check(sentence: str) -> str:
    """Enforce the gate: one line, one sentence, within the limit."""
    problems = []
    if not sentence.strip():
        problems.append("blank")
    if "\n" in sentence:
        problems.append("more than one line")
    if len(sentence) > LIMIT:
        problems.append("over the character limit")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        problems.append("not exactly one sentence")
    if problems:
        raise ValueError("; ".join(problems))
    return sentence


def main():
    sentence = check(compose(BEATS))
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(sentence + "\n", encoding="utf-8")
    print(sentence)
    print(f"characters: {len(sentence)}/{LIMIT}")


if __name__ == "__main__":
    main()
