"""A sleepy negotiation with an alarm, in one sentence.

The comedy is manners, not magic: the pillow is treated like a
friend mid-confession, so getting up becomes a social betrayal
rather than a failure of willpower. The closing turn, that the
pillow is about to name names, gives the plea a reason to last
exactly five more minutes and not a minute longer.
"""

from os import environ
from pathlib import Path

EXCUSE = (
    "Alarm, please, five more minutes — my pillow is mid-confession "
    "and it would be cruel to leave before it names names."
)
LIMIT = 200
REQUIRED_TELLS = ("five more minutes", "pillow", "names names")


def validate(text: str) -> str:
    """Enforce the brief: one English sentence, 1 to 200 characters."""
    if "\n" in text:
        raise ValueError("the entry must stay on one line")
    if not text.strip():
        raise ValueError("the entry must not be blank")
    if len(text) > LIMIT:
        raise ValueError(f"entry runs {len(text)} chars, over {LIMIT}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("the entry must be exactly one sentence")
    missing = [tell for tell in REQUIRED_TELLS if tell not in text]
    if missing:
        raise ValueError(f"missing tells: {', '.join(missing)}")
    return text


def main() -> None:
    destination = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(
        validate(EXCUSE) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
