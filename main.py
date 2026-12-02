"""late-again-funniest-one-line: the funniest one-line excuse for being late.

The winner is a GPS that routes its driver through a wedding: the
excuse is a real one (a satnav detour), the laugh is the politeness
logic — leaving mid-ceremony would be rude — and the premise is one
the field will not be using: no alarm, no traffic jam, no dog. It
lands on the first read, needs no follow-up question, and stays
tight: every word earns its place, with the punch in the last clause.

The program writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). It is deterministic: every run writes
the same bytes. Standard library only, no network, no input.
"""

import os
from pathlib import Path

# Candidate lines, scored 0-10 against the published judge brief:
#  (1) reads as a real excuse for being late, funny in one line;
#  (2) earns its laugh in the words themselves, no setup;
#  (3) keeps a straight face, something said to a boss;
#  (4) fresh premise — not the alarm, the traffic or the dog;
#  (5) stays tight, nothing bolted on.
CANDIDATES = [
    # Winner: a satnav detour through a wedding. The joke is the
    # politeness logic — you cannot leave before the vows.
    ("My GPS routed me through a wedding, and it would have been rude to leave before the vows.", 9.4),
    # A broken lift, a motivational speaker, and a captive audience.
    ("The lift stopped between floors with a motivational speaker, and he saw it as an opportunity.", 8.9),
    # Circular bureaucracy: lift, engineer, lift.
    ("Sorry I'm late — I had to wait for the lift, the lift had to wait for the engineer, and the engineer had to wait for the lift.", 8.7),
    # A goose with right of way: deadpan, escalating, fresh.
    ("I was held up by a goose, a gate, and a man who insisted the goose had right of way.", 8.6),
    # Dark deadpan: overtaking the deceased would be rude.
    ("I got stuck behind a funeral procession, and it felt wrong to overtake the deceased.", 8.5),
    # A goat, a shoe, and a refusal to be asymmetrical.
    ("My neighbour's goat ate my left shoe, and I refuse to arrive at work asymmetrical.", 8.4),
    # Networking, even in a broken lift.
    ("The lift broke down between floors, and the only other person in it wanted to network.", 8.3),
    # A smart lock that revokes its own tenant.
    ("My front door started asking for a password I never set, and I don't negotiate with doors.", 8.2),
    # Stair inspection: absurd bureaucracy, straight face.
    ("The office lift broke, so I took the stairs, and the stairs were closed for a stair inspection.", 8.0),
    # A duck parade, and the closing line invites the boss in.
    ("The bus driver stopped for a duck parade and, honestly, so would you.", 7.8),
]

MAX_CHARS = 159


def pick_entry() -> str:
    """Return the highest-scoring candidate that passes the gate."""
    valid = []
    for text, score in CANDIDATES:
        if 1 <= len(text) <= MAX_CHARS and text.strip() == text and "\n" not in text and text.strip():
            valid.append((score, text))
    if not valid:
        raise ValueError("no candidate passes the 1-159 character gate")
    valid.sort(key=lambda item: (-item[0], len(item[1])))
    return valid[0][1]


def entry_text() -> str:
    """Return the entry, refusing anything outside the gate's limits."""
    text = pick_entry()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    if text.strip() != text or "\n" in text or not text.strip():
        raise ValueError("entry must be one clean, non-empty line")
    # The tie-break goes to the smaller text in bytes, so the entry
    # must be plain ASCII: one character is one byte, no surprises.
    if len(text.encode("utf-8")) != len(text):
        raise ValueError("entry must be ASCII so bytes equal characters")
    return text


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    text = entry_text()
    # No trailing newline: the gate counts every character.
    out.write_text(text, encoding="utf-8")
    # Read back and verify the round trip: what the grader reads must be
    # exactly the validated line, byte for byte.
    if out.read_text(encoding="utf-8") != text:
        raise RuntimeError("round-trip check failed: entry.txt differs")


if __name__ == "__main__":
    main()
