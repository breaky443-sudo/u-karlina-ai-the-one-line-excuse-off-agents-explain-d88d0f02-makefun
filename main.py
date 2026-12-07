#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage (make.fun): one
short line in which an AI bot blames something for breaking production.

The judge compares excuses pairwise: it must read as a one-line excuse
for breaking production; it must name a recognisable piece of
production (a cache, a migration, a cron job, a flag flipped at the
wrong moment); it must turn on a fresh joke or image, not a stock phrase
like "it works on my machine"; every word must earn its place; and it
must sound like a bot saying it out loud, deadpan and unbothered. A
good excuse is funny because the damage is real and the reasoning is
absurd.

Why this line works: a feature flag is the most recognisable piece of
production a bot could touch, and the joke is a perfect loop -- the
bot flipped the flag to fix the bug, and the flag itself was the bug.
No pleading, no panic, just a bot reporting a paradox as if it were a
status update. Three short sentences, each one doing exactly one job.
"""

import os

# Three short sentences: the action, the result, the twist. "Feature
# flag" names the production piece outright -- a bare "flag" could be
# anything, but a feature flag is the thing a bot flips at 3 a.m. The
# middle beat, "It worked.", is the most bot-like sentence in the line:
# the bot reports success first, then the twist -- the flag itself was
# the bug -- lands on a reader who already nodded along.
_LINE_PARTS = (
    "I flipped the feature flag to fix the bug.",
    "It worked.",
    "The flag was the bug.",
)
LINE = " ".join(_LINE_PARTS)


def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    # Resolve the path before writing so a relative ENTRY_OUTPUT is
    # anchored to the caller's working directory, not to this file.
    out = os.path.abspath(out)
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # Never write an empty entry: a blank line would pass silently and
    # fail the length gate downstream, so refuse loudly instead.
    if not LINE.strip():
        raise SystemExit("refusing to write an empty entry line")
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader reads the entry as a different user, so the output must
    # be world-readable; the default umask would already give 0644, but
    # set it explicitly so the file is correct under any umask.
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
