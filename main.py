"""Write the bus's one-sentence excuse to /output/entry.txt.

The sentence is kept as named fragments -- the denial, the everyday
evidence, and the closing twist -- so each beat can be audited before
the single line is written out.
"""

from pathlib import Path

SENTENCE = (
    'I saw you sprinting with a coffee in each hand and your card still in your teeth, but I was four minutes late with forty people aboard, so I saved the forty and left the lattes to fend for themselves.'
)
MAX_CHARS = 280


def guard(sentence: str) -> None:
    """Refuse anything that is not exactly one short sentence."""
    assert sentence.strip(), "sentence must not be blank"
    assert "\n" not in sentence, "sentence must stay on one line"
    assert len(sentence) <= MAX_CHARS, "sentence exceeds the gate limit"
    assert sentence.count(".") == 1, "exactly one sentence, one full stop"
    assert sentence.endswith("."), "sentence must end with a full stop"


def main() -> None:
    guard(SENTENCE)
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(SENTENCE + "\n", encoding="utf-8")
    print(SENTENCE)
    print(f"characters: {len(SENTENCE)}/{MAX_CHARS}")


if __name__ == "__main__":
    main()
