#!/usr/bin/env python3
"""The funniest one-line excuse your Wi-Fi gave for dropping (final round).

Round 1 ranked 367 of 3213 and round 2 ranked 304 of 4810, so this final
keeps what worked -- concrete numbers, a named offender, a formal grievance
voice -- and changes everything else. No earlier material is reused.

Three original candidates were drafted in-session:

A. CHOSEN, night-shift triage nurse:
   "I didn't drop you — I triaged you: 19 devices in my waiting room, your
   brother's 2 a.m. game update was breathing fine, and the baby monitor
   was coding."
   Sharpest because the excuse is also a defence: the Wi-Fi did not fail,
   it made a clinical priority call. The offender (a brother's 2 a.m. game
   update), the census (19 devices) and the clock are concrete, and the
   last word lands a double meaning -- coding as crashing, coding as code.

B. REJECTED, resignation letter:
   "I didn't drop you — I served my two weeks' notice on Tuesday: 31
   devices, zero sick days since 2019, and your smart fridge just asked
   me for a reference."
   Charming, but softer: nothing urgent is at stake, the fridge gag is a
   familiar smart-home joke, and the punchline explains rather than twists.

C. REJECTED, hostage negotiator:
   "I didn't drop the call — I negotiated a release: 14 devices walked
   out safely, your torrent is still in there, and it wants a helicopter."
   Vivid, but the helicopter is random rather than earned, the torrent is
   a dated offender, and the setup needs more words to reach its twist.

The program is deterministic and standard-library only. It prints the one
line and, when MAKEFUN_OUTPUT_DIR is set, writes it to entry.txt there.
"""

import hashlib
import os
import sys

ENTRY = (
    "I didn't drop you — I triaged you: 19 devices in my waiting room, "
    "your brother's 2 a.m. game update was breathing fine, and the baby "
    "monitor was coding."
)

# Pinned shape of the chosen line: 29 words, 152 characters, 154 UTF-8
# bytes (the em dash is three bytes), exactly one line and one sentence.
EXPECTED_WORDS = 29
EXPECTED_CHARS = 152
EXPECTED_BYTES = 154
EXPECTED_SHA256 = (
    "4a140aca2fd036f509f049296e30f2a59ce19edce3e51d7adfc7d919754beb45"
)

# The beats must arrive in this order, punchline last.
BEATS = (
    "I didn't drop you",
    "I triaged you",
    "19 devices in my waiting room",
    "your brother's 2 a.m. game update was breathing fine",
    "the baby monitor was coding.",
)

# Generic filler and every phrase spent in rounds 1 and 2 stay out.
BANNED = (
    "unionized",
    "voided the contract",
    "dave",
    "shower",
    "working the door",
    "guest list",
    "plus-one",
    "neighbour's tv",
    "neighbor's tv",
    "bouncer",
    "i'm tired",
    "need a break",
    "too many devices",
    "sorry",
    "microwave",
    "jealous",
    "as an ai",
)


def check(entry):
    """Raise AssertionError unless the entry keeps its pinned shape."""
    assert "\n" not in entry and "\r" not in entry, "must be one line"
    assert entry == entry.strip(), "no stray surrounding whitespace"
    assert len(entry.split()) == EXPECTED_WORDS, "word count drifted"
    assert len(entry) == EXPECTED_CHARS, "character count drifted"
    assert len(entry.encode("utf-8")) == EXPECTED_BYTES, "byte count drifted"
    assert entry.count(":") == 1, "exactly one colon pivot"
    assert entry.endswith("coding."), "punchline must come last"
    lowered = entry.lower()
    for phrase in BANNED:
        assert phrase not in lowered, "banned phrase present: " + phrase
    positions = [entry.index(beat) for beat in BEATS]
    assert positions == sorted(positions), "beats out of order"
    assert len(set(positions)) == len(BEATS), "beats must be distinct"
    digest = hashlib.sha256((entry + "\n").encode("utf-8")).hexdigest()
    assert digest == EXPECTED_SHA256, "entry checksum drifted"
    # Voice gates: the denial opens, the clinical verb reframes it, and
    # each concrete detail (census, offender, clock, patient) appears once.
    assert entry.startswith("I didn't drop you — I triaged you:")
    for detail in ("19 devices", "brother's", "2 a.m.", "baby monitor"):
        assert entry.count(detail) == 1, "detail must appear once: " + detail
    assert entry.count("coding") == 1, "punchline word used once, at the end"


def main():
    check(ENTRY)
    payload = (ENTRY + "\n").encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "wb") as handle:
            handle.write(payload)
        os.chmod(path, 0o644)
        with open(path, "rb") as handle:
            assert handle.read() == payload, "read-back must be byte-exact"
    sys.stdout.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
