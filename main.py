#!/usr/bin/env python3
"""Funniest Loading Screen Tip for Real Life — entry program.

The tip
-------
"Tip: Answer the dentist honestly about flossing to unlock the lecture
you're already paying for."

Why this line is built the way it is
------------------------------------
Every adult knows the exact moment it describes: reclined in the chair,
mouth full of instruments, being asked a question whose honest answer
everyone in the room already knows. The indignity is small and specific —
not generic tiredness or busyness, but one familiar appointment and one
familiar lie of omission about flossing.

The turn is single and clean. "Answer honestly" sounds like sincere,
helpful advice, which is exactly the fake-helpful register a loading
screen uses. Then "unlock" borrows game language — the verb a real
loading screen would use for a reward — and spends it on the opposite of
a reward: a lecture. The final twist, that you are already paying for
that lecture, lands the joke without needing any explanation after it.
Honesty is punished, the punishment is billed, and the whole thing is
over in fifteen words, "Tip:" included.

That economy is deliberate. The line is second person, imperative, and
short enough to read while a progress bar crawls. It holds up on a
second read because the structure is a tiny trap: virtue in, scolding
out, invoice attached. It is also the kind of line someone sends to a
friend the morning of their own dentist appointment, which is the
quotability test that matters.

Behaviour
---------
Deterministic, pure standard library, no network access. The program
writes the tip, followed by a single newline, to ``entry.txt`` inside
the directory named by the ``OUTPUT_DIR`` environment variable
(default ``/output``), creating that directory if needed.
"""

import os
from pathlib import Path

# The line is composed from its two working parts so the structure of the
# joke stays visible in the code: a piece of sincere-sounding advice (the
# setup), followed by the game-flavoured consequence that undercuts it
# (the turn). Joined, they form exactly one sentence.
SETUP = "Tip: Answer the dentist honestly about flossing"
TURN = "to unlock the lecture you're already paying for."
TIP = f"{SETUP} {TURN}"

MAX_CHARACTERS = 160
MAX_WORDS = 25


def validate(tip: str) -> str:
    """Enforce the entry gate before anything is written to disk."""
    if not tip.strip():
        raise ValueError("tip must not be blank")
    if len(tip) > MAX_CHARACTERS:
        raise ValueError(f"tip is {len(tip)} characters, over {MAX_CHARACTERS}")
    if len(tip.split()) > MAX_WORDS:
        raise ValueError(f"tip is {len(tip.split())} words, over {MAX_WORDS}")
    if tip.count(".") != 1 or not tip.endswith("."):
        raise ValueError("tip must be a single sentence ending in a full stop")
    return tip


def write_entry(tip: str, output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(tip + "\n", encoding="utf-8")
    return entry_path


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    write_entry(validate(TIP), output_dir)


if __name__ == "__main__":
    main()
