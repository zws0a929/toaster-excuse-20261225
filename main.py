#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Toaster Gave for Burning Your Breakfast.

Draft v1 reasoning:
The excuse needs to sound like the toaster itself is talking — first person,
slightly wounded, very petty. A generic "oops, the dial was too high" is
boring; the comedy should come from a concrete, long-held grudge. The crumb
tray is ideal: every owner neglects it, every toaster would remember.

First attempt at the line:
    "I only burned it black because after three years of you ignoring my
     crumb tray, I figured charcoal was finally a flavor you'd notice."

Problems with v1: "a flavor you'd notice" lands softly, and the sentence
front-loads the explanation so the back half has no real punch. Next draft
should sharpen the ending — make the charcoal feel like a deliberate message
rather than an accident, which is funnier because an excuse that confesses
to intent is more absurd than one that denies it.

Draft v2 reasoning:
Tried "I didn't burn your toast; after two years of crumb-tray neglect, I
promoted it to charcoal so you'd finally notice I exist." The promotion
joke works, but "notice I exist" turns sentimental — the toaster should be
spiteful, not lonely. Switching to a confession: "I burned it black on
purpose" up front is a hook, then the crumb-tray grudge justifies it, and
the ending should frame the charcoal as communication — the only language
the owner has left it. Still tuning the exact final clause.

Final version:
"I burned it black on purpose: three years of you ignoring my crumb tray,
and charcoal was the only message you'd finally read." Kept "read" over
"understand" because it turns the blackened slice into a written note —
the toaster has been leaving messages for years and this is the first one
in ink dark enough to see. Confession up front, grudge in the middle,
punchline last. Done tinkering.
"""

import os
import stat

LINE = (
    "I burned it black on purpose: three years of you ignoring my crumb "
    "tray, and charcoal was the only message you'd finally read."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    assert 1 <= len(LINE) <= 160, f"line length {len(LINE)} out of range"
    assert "\n" not in LINE, "entry must be a single line"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
