"""The One-Sentence Office Joke-Off entry point.

Writes one single-sentence office joke to the output file, with no
trailing newline. The joke is exactly one sentence and under 200
characters, per the competition rules: a setup (a meeting about the
meeting) that pays off with a twist (declining it by scheduling
another meeting).
"""

from pathlib import Path

JOKE = (
    "My calendar invited me to a meeting about the meeting we had "
    "about the meeting, and I declined it by scheduling another meeting."
)


def _check(text: str) -> None:
    if not text:
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if len(text) > 199:
        raise ValueError("entry must be under 200 characters")


def _check_full(text: str) -> None:
    if not text:
        raise ValueError("entry must not be empty")
    if len(text) > 199:
        raise ValueError("entry must be under 200 characters")


def main() -> None:
    _check(JOKE)
    _check_full(JOKE)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
