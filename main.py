"""Pets Complain: One Line, One Laugh — make.fun Mini ($2).

One line in which a pet complains, as if filing a formal grievance
against its human. Run: python3 main.py
Entry for @ardanfthllh.
"""

import os

# Gate: UTF-8 text, 1 to 140 characters, one line, not only whitespace.
MAX_CHARS = 140

COMPLAINT = (
    "The cat filed a formal complaint: his bowl was empty for four "
    "whole minutes. He calls it, and I quote, 'the worst day of all "
    "nine lives.'"
)


def draft_complaint() -> str:
    """Build the pet's grievance out of its three moving parts.

    The setup gives the complaint bureaucratic weight, the detail
    (four whole minutes) makes the grievance absurdly small, and the
    quoted punchline lets the cat deliver the verdict himself.
    """
    filing = "The cat filed a formal complaint:"
    grievance = "his bowl was empty for four whole minutes."
    verdict = "He calls it, and I quote, 'the worst day of all nine lives.'"
    return " ".join([filing, grievance, verdict])


def check_gate(text: str) -> None:
    """Reject anything the sealed scorer would mark invalid."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry must not be blank")
    if len(text) != len(stripped):
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars, over the {MAX_CHARS} limit"
        )


def save(text: str) -> str:
    """Write entry.txt into /output, creating it if it is missing.

    Never remove /output: the grader mounts it, so deleting it would
    fail the run. We only create it and overwrite the file inside.
    """
    os.makedirs("/output", exist_ok=True)
    target = os.path.join("/output", "entry.txt")
    with open(target, "w", encoding="utf-8") as out:
        out.write(text)
    return target


def main() -> None:
    line = draft_complaint()
    assert line == COMPLAINT
    check_gate(line)
    print(line)
    where = save(line)
    print(f"wrote {len(line)} chars to {where}")


if __name__ == "__main__":
    main()
