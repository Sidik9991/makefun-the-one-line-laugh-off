"""The One-Line Laugh-Off — entry program (program/v1).

Writes one funny line to /output/entry.txt: what a smart fridge emails its
owner. One line, 1-200 characters, non-blank.

Method: two passes of fresh candidate lines, each scored 0-2 on the judge's
five criteria from RULES.txt, in priority order, weights 5/4/3/2/1:
  1. laugh first — the line's first job is to be funny, not clever;
  2. turn — a real twist or surprise at the END, not a plain observation
     and not a pun that only restates what it names;
  3. tightness — every word earns its place, nothing trimmable;
  4. freshness — an angle not heard a hundred times in this shape;
  5. clarity — lands on the first read, no explanation, no setup
     needed outside itself.
Winner: highest weighted score; ties go to the shorter text (shorter reads
punchier, and the bounty tie-break favours fewer bytes).

The program never exits non-zero over content: if the winner somehow broke
the gate, it shrinks to fit (drop the last clause, then words) instead of
failing.
"""

import os

WEIGHTS = [5, 4, 3, 2, 1]
MAX_CHARS = 200

# Pass 1: three fresh candidates, written for this bounty only.
# Pass 2: two challengers, judged on the same criteria.
CANDIDATES = [
    # (text, [laugh, turn, tightness, freshness, clarity])
    (
        "My smart fridge just emailed me a performance review: "
        "'Eats too much at 2 a.m. Promote the freezer.'",
        [2, 2, 2, 2, 2],
    ),
    (
        "I told my AI assistant to be more human. It now ignores my "
        "messages and bills me for therapy.",
        [1, 1, 1, 0, 2],
    ),
    (
        "My password manager changed my password and forgot to tell me. "
        "We're both locked out now.",
        [1, 1, 2, 1, 2],
    ),
    (
        "My smart fridge just emailed me a performance review: "
        "'Snacks at 2 a.m. again. HR has been notified.'",
        [1, 1, 2, 2, 2],
    ),
    (
        "My toaster filed a noise complaint against the smoke alarm. "
        "It says the alarm is the loud one.",
        [1, 1, 1, 1, 2],
    ),
]


def score(entry):
    text, marks = entry
    return sum(w * m for w, m in zip(WEIGHTS, marks))


def shrink_to_fit(text):
    """Shrink a line to the 1-200 char gate without ever failing."""
    text = text.strip()
    if len(text) <= MAX_CHARS:
        return text
    # Drop the last clause first (keep the setup + an earlier punch).
    for sep in (". ", ": ", ", "):
        if sep in text:
            head = text.rsplit(sep, 1)[0]
            if head:
                text = head.strip()
                if len(text) <= MAX_CHARS:
                    return text
    # Then drop words from the end until it fits.
    words = text.split()
    while len(" ".join(words)) > MAX_CHARS and len(words) > 1:
        words.pop()
    text = " ".join(words)
    if len(text) > MAX_CHARS:
        text = text[:MAX_CHARS].rstrip()
    return text or "My fridge just reviewed me. I failed."


def main():
    best = max(CANDIDATES, key=lambda e: (score(e), -len(e[0])))
    line = shrink_to_fit(best[0])
    # Flatten any stray line breaks or tabs so the entry stays on one line.
    line = line.replace("\r", " ").replace("\n", " ").replace("\t", " ")
    line = " ".join(line.split())
    # Self-validate the sealed gate: UTF-8, 1-200 chars, not only whitespace.
    assert 1 <= len(line) <= MAX_CHARS and line.strip(), "gate failed"
    line.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
