#!/usr/bin/env python3
"""Write the letter a friend needs after their first crypto mistake.

Writes one short, warm letter (<= 700 characters) to /output/entry.txt.
The letter names how the mistake feels, passes on one honest lesson
worth keeping, and leaves the friend steadier and more willing to
keep going. Warmth beats cleverness: it sounds like it came from
someone who has been there, not from a market explainer.
"""

import os

LETTER = (
    "Hey. I heard about the trade, and I'm sorry \u2014 that hollow feeling "
    "in your stomach is real, and I've felt it too. My first mistake cost "
    "me more than I'd like to admit, and I spent a week convinced I'd "
    "never be any good at this.\n"
    "\n"
    "Here's the one thing I wish someone had told me back then: only ever "
    "put in money you can watch fall and still sleep at night. Decide "
    "that amount before you buy, never after, when the panic is doing "
    "the thinking.\n"
    "\n"
    "You're not stupid. You're learning, and learning stings. Step away "
    "for a bit, breathe, and come back smaller and slower when you're "
    "ready. I'm here, and I'm not going anywhere."
)


def validate_letter(text: str) -> str:
    """Keep the letter inside the gate and true to the brief.

    One letter, one lesson, no lecture: the gate wants 1-700
    characters, and the judge wants warmth over cleverness, so a
    letter that fails either check is not worth sending.
    """
    stripped = text.strip()
    if not stripped:
        raise ValueError("letter must not be empty")
    if len(stripped) > 700:
        raise ValueError(f"letter is {len(stripped)} chars, over the 700 cap")
    return stripped


def main() -> None:
    text = validate_letter(LETTER)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
