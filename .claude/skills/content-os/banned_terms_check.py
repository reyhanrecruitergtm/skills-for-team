#!/usr/bin/env python3
"""ContentOS banned-terms checker.

Mechanically greps a draft against every banned word/phrase in content-os
SKILL.md Sections A and B, plus the em-dash count. Exists because the
audit stamp was being written from memory rather than from an actual check
(caught 2026-09-07: "here's where it lands" shipped in two consecutive
drafts while the stamp claimed an A-M pass).

Usage:
    python3 .claude/skills/content-os/banned_terms_check.py <file>
    python3 .claude/skills/content-os/banned_terms_check.py <file> --section MESSAGE
    cat draft.txt | python3 .claude/skills/content-os/banned_terms_check.py -

Exit 0 = clean. Exit 1 = hits found. Never write the audit stamp until
this exits 0 (or every hit is a deliberate, stated exception).
"""
import re
import sys

# Section A - banned words and phrases
SECTION_A = [
    "ship", "ships", "shipped", "shipping", "it ships", "ready to ship",
    "what actually matters", "here's what matters", "what truly matters",
    "the silence was loud", "silence said everything", "the quiet was telling",
    "no fluff", "no hype", "no bs",
    "valutainment", "hr teams",
    "leverage", "leveraging", "delve", "transformative", "guessing",
    "robust", "seamless", "it's worth noting", "in today's rapidly evolving",
    "seat", "seats", "lane", "lanes", "moat", "moats", "desk", "desks",
    # grandeur nouns
    "tapestry", "realm", "landscape", "ecosystem", "symphony", "beacon",
    "cornerstone", "bedrock", "testament", "odyssey", "kaleidoscope",
    # copula dodging
    "serves as", "serve as", "represents", "boasts", "showcases", "showcase",
    "underscores", "underscore", "fosters", "foster", "harnesses", "harness",
    # "smart"-sounding
    "unlock", "unlocks", "paradigm", "cutting-edge", "revolutionize", "crucial",
    "pivotal", "meticulous", "meticulously", "vibrant", "unparalleled",
    "game-changer", "groundbreaking", "synergy", "synergize", "unprecedented",
    "elevate", "streamline", "empower", "supercharge", "frictionless",
    "state-of-the-art",
    # filler openers
    "in today's fast-paced world", "in this digital age", "when it comes to",
    "at the end of the day", "needless to say", "the world of", "the realm of",
    # promotional filler
    "nestled", "bustling", "teeming", "myriad", "plethora", "treasure trove",
    "brimming", "breathtaking", "captivate", "mesmerize",
    # chatbot politeness
    "certainly", "absolutely", "i'd be happy to", "moreover", "furthermore",
    "additionally", "let's dive into", "let's explore",
    # significance inflation
    "marks a shift", "watershed moment", "turning point", "pivotal moment",
    "cannot be overstated",
]

# Section B - banned sentence patterns / verbs
SECTION_B = [
    # BANNED OUTRIGHT 2026-09-07 (Reyhan) - any use, any sense, and never
    # ending a sentence. Widened from the old placements-only rule.
    "land", "lands", "landed", "landing",
    "the thing is", "here is the thing", "here's the thing",
    "here is the kicker", "here's the kicker", "the catch",
    "here is the part most people miss", "here's what most people miss",
    "what most people get wrong", "the part everyone overlooks",
    "the result:", "here is what actually changed:", "the outcome was:",
    "great question", "hope this helps", "excited to share",
    "let me know what you think", "drop a comment below",
    "would love your thoughts",
    "moving the needle", "weight in the market",
    "sign or not", "win or lose", "pay or don't", "buy or pass", "in or out",
    # BANNED OUTRIGHT 2026-09-25 (Reyhan): "None of it theory" and every
    # variant of the not-theory brag. "it sucks" - never use again.
    "none of it theory", "not theory", "no theory", "this isn't theory",
    "this is not theory", "theory, not", "not just theory",
]

# The bans Reyhan named himself, on a date, about his own copy. A hit here is a
# STOP. Everything else in the lists above comes from the generic AI-slop canon
# (Wikipedia "Signs of AI Writing" + anti-slop repos, imported 2026-08-22) and is
# a REVIEW: look at what the sentence is doing before you rewrite it.
HOUSE_BANS = {
    "ship", "ships", "shipped", "shipping", "it ships", "ready to ship",
    "what actually matters", "here's what matters", "what truly matters",
    "the silence was loud", "silence said everything", "the quiet was telling",
    "no fluff", "no hype", "no bs", "valutainment", "hr teams",
    "leverage", "leveraging", "delve", "transformative", "guessing",
    "seat", "seats", "lane", "lanes", "moat", "moats", "desk", "desks",
    "land", "lands", "landed", "landing",
    "none of it theory", "not theory", "no theory", "this isn't theory",
    "this is not theory", "theory, not", "not just theory",
    "the thing is", "here is the thing", "here's the thing",
    "here is the kicker", "here's the kicker", "the catch",
    "here is the part most people miss", "here's what most people miss",
    "what most people get wrong", "the part everyone overlooks",
    "sign or not", "win or lose", "pay or don't", "buy or pass", "in or out",
    "moving the needle", "weight in the market",
}

# Density watch (2026-09-25, Reyhan): words that are fine once or twice and
# read as a verbal tic beyond that. Reyhan flagged "inside" being used in
# nearly every paragraph of the 100th-member campaign. Not a ban - a cap.
DENSITY_WATCH = {
    "inside": 2,
}

# Terms that are legitimate as PROPER NOUNS. "LinkedIn banned Apollo and Seamless
# overnight" (his 2026-08-04 post) tripped the 'seamless' ban on a tool name.
PROPER_NOUN_OK = {
    "seamless",   # Seamless.ai
    "harness",    # Harness (tool)
    "beacon", "cornerstone", "testament", "odyssey", "paradigm",
}

# Documented exceptions. Each one is a LATER, dated instruction from Reyhan that
# overrides the earlier ban. Do not add to this list without a dated quote.
EXCEPTIONS = {
    # edit-learnings L5 (2026-09-07): he wrote "transformative experience" himself
    # and the rule says "Use those phrases." The generic 'transformative' ban stands.
    "transformative": ["transformative experience"],
    # "landing page" is the literal name of a thing; the ban is on 'land' as a verb
    # for a result, a number, a decision or a win (2026-09-07).
    "landing": ["landing page", "landing pages"],
}

CONTEXT = 70


def scan(text: str):
    low = text.lower()
    hits = []
    for term in SECTION_A + SECTION_B:
        tier = "HARD" if term in HOUSE_BANS else "REVIEW"
        for m in re.finditer(r"(?<![a-z])" + re.escape(term) + r"(?![a-z])", low):
            s = max(0, m.start() - CONTEXT)
            e = min(len(text), m.end() + CONTEXT)
            window = low[max(0, m.start() - 20):m.end() + 20]
            # documented, dated exception
            if any(x in window for x in EXCEPTIONS.get(term, [])):
                continue
            # proper noun: capitalised in the source and a known brand/tool
            if term in PROPER_NOUN_OK and text[m.start():m.start() + 1].isupper():
                continue
            hits.append((f"{tier}: {term}", text[s:e].replace("\n", " ").strip()))
    return hits


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    path = sys.argv[1]
    text = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()

    # --section NAME  -> only scan under that "## NAME" heading
    if "--section" in sys.argv:
        name = sys.argv[sys.argv.index("--section") + 1]
        marker = f"## {name}"
        if marker in text:
            text = text.split(marker, 1)[1]
            # stop at the audit stamp if present
            text = text.split("`Checks:", 1)[0]

    hits = scan(text)
    # The `——` sign-off separator is mandatory and exempt (Section D). Counting it
    # as 2 violations was failing 27 of Reyhan's own 35 published posts.
    dashes = text.replace("——", "").count("—")

    # density watch - overuse, not a ban
    low = text.lower()
    for word, cap in DENSITY_WATCH.items():
        found = list(re.finditer(r"(?<![a-z])" + re.escape(word) + r"(?![a-z])", low))
        if len(found) > cap:
            for m in found:
                s_ = max(0, m.start() - CONTEXT)
                e_ = min(len(text), m.end() + CONTEXT)
                hits.append((f"OVERUSE: '{word}' x{len(found)} (cap {cap})",
                             text[s_:e_].replace("\n", " ").strip()))

    # hard fail: a sentence ending on "lands" (Reyhan, 2026-09-07)
    tail = re.findall(r"[^.!?\n]*\blands?\s*[.!?]", text, flags=re.I)
    for t_ in tail:
        hits.append(("SENTENCE ENDS ON 'LAND(S)' - hard fail", t_.strip()))

    print(f"em dashes in prose: {dashes}  (Section D: max 1, default 0; the `——` "
          f"sign-off separator is exempt and not counted)")
    if not hits:
        print("banned terms: NONE - clean")
        return 0

    hard = [h for h in hits if h[0].startswith("HARD")]
    print(f"banned terms: {len(hits)} hit(s) - {len(hard)} HARD (his own named bans), "
          f"{len(hits)-len(hard)} REVIEW (generic AI canon)\n")
    for term, ctx in hits:
        print(f"  [{term}]\n    ...{ctx}...\n")
    print("Fix these or state a deliberate exception. Do NOT write the audit stamp yet.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
