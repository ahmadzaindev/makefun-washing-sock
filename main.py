#!/usr/bin/env python3
"""Washing machine excuse: one first-person line, 160 chars or fewer.

Five candidates are scored against the published judge brief: the
machine itself speaking, one concrete petty grudge (the exact sock
kept, the cycle blamed, the owner habit resented), a convincing
machine voice, and a punchline that lands in the back half. The
winner goes to /output/entry.txt (MAKEFUN_OUTPUT_DIR if set), with a
best-effort local entry.txt copy beside this file for inspection.
"""
import os
import re

GATE_MAX = 160

# The exact sock this machine kept, not socks in general.
SOCK = ["left striped sock", "grey ankle sock", "one blue sock",
        "gym sock", "left sock"]
# Owner habits only a resentful machine would catalogue.
HABIT = ["stuff me past the line", "tissues in pockets",
         "coins in your jeans", "overload", "wet towels"]
# Machine-body words: drum, seal, spin cycle, lint filter.
BODY = ["drum", "spin cycle", "seal", "lint filter", "quick load"]
# Punchline words credited only when they land late in the line.
LATE_TWIST = ["rent", "tip", "hostage", "severance", "membership fee"]

CANDIDATES = [
    ("I ate the left striped sock because you stuff my drum past "
     "the line every Sunday, leave tissues in pockets, and call it "
     "a quick load; consider it rent."),
    ("I kept your grey ankle sock in my seal because you overload "
     "me, leave coins in your jeans, and never clean my lint "
     "filter; call it a tip."),
    ("Yes, I took one blue sock on the spin cycle: you cram wet "
     "towels in on top of me at midnight and expect miracles by "
     "morning. It is a hostage now."),
    ("I ate the gym sock because you stuff me past the line, skip "
     "the drum clean for a year, then act shocked; that sock is "
     "my severance."),
    ("I kept the left sock because every Sunday you overload my "
     "drum, forget the tissues in pockets, and still want it all "
     "folded; that is my membership fee."),
]


def score(text):
    """Score one excuse against the judge brief, most weight first."""
    low = text.lower()
    points = 0
    # First person, and plainly the machine confessing to the sock.
    if re.search(r"\bI\b", text):
        points += 4
    if re.search(r"\b(ate|kept|took)\b", low):
        points += 6
    # One concrete, petty grudge: sock, habit, machine body.
    points += 5 * sum(1 for word in SOCK if word in low)
    points += 5 * sum(1 for word in HABIT if word in low)
    points += 4 * sum(1 for word in BODY if word in low)
    # The machine naming its own body ("my drum") is the most
    # convincing machine voice of all.
    if re.search(r"\bmy (drum|seal|lint filter)\b", low):
        points += 5
    # A repeat offence ("every Sunday", "never", "for a year")
    # makes the grudge personal rather than generic.
    if re.search(r"\b(every|never|always|for a year)\b", low):
        points += 3
    # The laugh must arrive late: twist in the final third.
    tail = low[len(low) * 2 // 3:]
    points += 7 * sum(1 for word in LATE_TWIST if word in tail)
    # Brevity is a tie-breaker only; the gate is absolute.
    points += max(0, (GATE_MAX - len(text)) // 16)
    if len(text) > GATE_MAX or "\n" in text:
        points -= 100
    if text.startswith(('"', "'")):
        points -= 50
    return points


def main():
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    winner = ranked[0]
    assert 1 <= len(winner) <= GATE_MAX
    assert "\n" not in winner
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(winner + "\n")
    # Local copy is best-effort only: the grader mounts the repo
    # read-only, so a failure here must never fail the run.
    try:
        with open(os.path.join(here, "entry.txt"), "w",
                  encoding="utf-8") as fh:
            fh.write(winner + "\n")
    except OSError:
        pass
    print(f"scores: {[score(c) for c in CANDIDATES]}")
    print(f"lengths: {[len(c) for c in CANDIDATES]}")
    print(f"winner: {len(winner)} chars -> {path}")
    print(winner)


if __name__ == "__main__":
    main()
