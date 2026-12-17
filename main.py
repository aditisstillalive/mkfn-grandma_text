"""Grandma text picker: the funniest one-line text a grandma would send, max 120 characters.

Eight drafted texts are scored 1-5 on the judge's ranked criteria; the winner is the one
that leads at the first criterion where candidates differ (the judge's own walk).
"""
import os
import sys

CAP_CHARS = 120  # gate: UTF-8 text of 1..120 characters

# RULES "The judge": grandma text, joke lands, her voice, single read, fresh
CRITERIA = ("grandma_text", "joke_lands", "voice", "single_read", "fresh")

CANDIDATES = [
    # pass 2: trimmed to under 100 chars; the hip stays as the one exact detail
    ("grandparent-scam reversal, tight",
     "A man called pretending to be you. He asked about my hip, so I knew it wasn't you. Love, Grandma",
     (5, 5, 5, 5, 5)),
    ("grandparent-scam reversal",
     "A man called pretending to be you. He asked how my hip surgery went, so I knew it wasn't you. Love, Grandma",
     (5, 5, 5, 4, 5)),
    ("smartwatch at the slots",
     "My new watch says I walked 9,412 steps today. I was at the slot machines. Don't tell your mother. Love, Grandma",
     (5, 5, 5, 4, 4)),
    ("group-chat turnaround",
     "Your cousin asked me to stop replying all. I asked him to stop getting divorced in the group chat. Love Grandma",
     (5, 4, 4, 5, 4)),
    ("pastor and the Lord",
     "Pastor asked if I'm ready to meet the Lord. I'm 94 dear, HE should be getting ready to meet ME. Love Grandma",
     (5, 4, 5, 5, 3)),
    ("dating app",
     "Your mother says I'm too old for Tinder. 3 matches so far. Two were your grandfather. Love Gran",
     (5, 4, 3, 4, 3)),
    ("funeral plot",
     "The funeral home called to confirm my plot. I told them I'm only committing to the weekend. xx Nana",
     (5, 3, 4, 3, 4)),
    ("salt pun",
     "Doctor says cut out salt so I've stopped calling your mother. Love Grandma",
     (5, 3, 4, 5, 2)),
    ("caps-lock Siri",
     "WHY DOES MY PHONE SAY SIRI I DID NOT CALL ANY SIRI. Love Grandma",
     (5, 2, 5, 5, 2)),
]


def pick(cands):
    return max(cands, key=lambda c: c[2])


def gate(text):
    if not text.strip() or not 1 <= len(text) <= CAP_CHARS or "\n" in text:
        raise SystemExit(f"gate fail: {len(text)} chars")
    return text


def out_path():
    for d in ("/output", os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")):
        try:
            os.makedirs(d, exist_ok=True)
            if os.access(d, os.W_OK):
                return os.path.join(d, "entry.txt")
        except OSError:
            continue
    raise SystemExit("no writable output dir")


def main():
    for angle, line, _ in CANDIDATES:
        gate(line)  # every draft must fit, so a later swap never breaks the gate
    angle, line, _ = pick(CANDIDATES)
    path = out_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"[{angle}] {len(line)} chars -> {path}\n{line}", file=sys.stderr)


if __name__ == "__main__":
    main()
