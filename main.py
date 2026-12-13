#!/usr/bin/env python3
"""One line to your boss you'd never send — round-2 polish entry.

Brief: ONE line, at most 200 characters, the line you would say to your
boss if there were no consequences; name the exact moment; judged
head-to-head on humour, specificity and relatability. Gate: entry.txt,
UTF-8, 1-200 characters.

Round 1 finished rank 3138/4263 (~44.1%) with a "per my last email"
stolen-credit/karaoke line, and its neighbours were per-my-last-email,
quick-sync, raise-in-review and rehearsing-quitting lines. All of those
angles are dropped entirely for round 2.

Three original candidates drafted in-session for round 2:

A (CHOSEN) "11:48 p.m., night before the board meeting: you bumped
   Calibri 11 to 11.5 across all 84 pages — now the directors see our
   losses at their true size."
   Exact named moment (11:48 p.m., night before the board meeting),
   concrete artefact and numbers (Calibri 11 -> 11.5, 84 pages), a
   fresh micromanagement angle the judge has not seen a hundred times,
   and the twist lands last: the half-point font bump only makes the
   losses bigger.

B (rejected) "At Thursday's all-hands you said your door is always
   open — it has an intake form, two approvals, and its next free slot
   is in 19 days."
   Relatable and specific, but the always-open-door is itself a
   well-worn boss cliché, so variants are likely all over the field;
   the twist is a list rather than one clean turn.

C (rejected) "You've flagged 214 emails urgent this quarter, including
   the office plant rota — when the building actually burns, I'll wait
   for the subject line."
   The 214 count and plant rota are specific, but inbox-urgency jokes
   sit close to the crowded email angles round 1 already punished, and
   the closer explains itself instead of snapping shut.

The program assembles candidate A from its five beats, gates it (one
line, one sentence, at most 200 characters, pinned word/char/byte
counts, beat order, twist last, banned round-1 and generic phrases),
prints it, and writes it byte-exact to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback ./entry.txt) with mode 0644 and a read-back check.
Deterministic, Python 3 standard library only.
"""

import hashlib
import os
import sys

# The five beats of the chosen line, in order: exact moment, artefact,
# the half-point bump, scale, twist last.
BEATS = (
    "11:48 p.m., night before the board meeting:",
    "you bumped Calibri 11 to 11.5",
    "across all 84 pages",
    "— now the directors see our losses",
    "at their true size.",
)

# Pinned shape of the assembled line (filled in after first assembly).
PIN_WORDS = 28
PIN_CHARS = 148
PIN_BYTES = 150
PIN_SHA256 = "5c3dca4ca222bcb3c202241c142bbb51ac6f24f2f111bb6c8504d5c8b69087cb"

# Round-1 angles and generic boss-joke phrases that must never return.
BANNED = (
    "per my last email",
    "karaoke",
    "quick sync",
    "phase 2",
    "slide 14",
    "raise",
    "quitting",
    "circle back",
    "synergy",
    "touch base",
    "as discussed",
    "going forward",
    "at the end of the day",
)


def assemble() -> str:
    """Join the five beats into the single entry line."""
    return " ".join(BEATS)


def gate(line: str) -> None:
    """Fail loudly if the line breaks the brief or its pinned shape."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    # Four dots total: two in "p.m.", one in "11.5", one closing stop.
    if line.count(".") != 4:
        raise ValueError("entry must be one sentence plus p.m. and 11.5")
    if not line.endswith("."):
        raise ValueError("entry must end with a full stop")
    if len(line.split()) != PIN_WORDS:
        raise ValueError(f"pinned word count drifted: {len(line.split())}")
    if len(line) != PIN_CHARS:
        raise ValueError(f"pinned char count drifted: {len(line)}")
    if len(line.encode("utf-8")) != PIN_BYTES:
        raise ValueError(f"pinned byte count drifted: {len(line.encode())}")
    positions = [line.index(beat) for beat in BEATS]
    if positions != sorted(positions):
        raise ValueError("beats out of order")
    if not line.endswith(BEATS[-1]):
        raise ValueError("the twist must land last")
    lowered = line.lower()
    for phrase in BANNED:
        if phrase in lowered:
            raise ValueError(f"banned phrase present: {phrase!r}")
    digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
    if digest != PIN_SHA256:
        raise ValueError(f"pinned SHA-256 drifted: {digest}")
    for anchor in ("11:48", "Calibri", "11.5", "84 pages", "true size"):
        if line.count(anchor) != 1:
            raise ValueError(f"anchor must appear exactly once: {anchor!r}")


def main() -> int:
    line = assemble()
    gate(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = line.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        if handle.read() != data:
            raise ValueError("entry.txt read-back mismatch")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
