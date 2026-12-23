#!/usr/bin/env python3
"""Humanizer: scan a draft for Wikipedia "Signs of AI writing" (Sept 2026 edition).

Reports each matching SENTENCE under its numbered sign, so a fix can address
what the sentence is doing rather than the word that tripped the scanner.

Companion to content-os/banned_terms_check.py, which enforces the RecruiterGTM
house bans (Reyhan's own flagged phrases). Run BOTH. This one catches the
generic AI tells; that one catches ours.

House overrides applied here (stricter than the Wikipedia guide):
  - Em dashes: guide allows 1-2 per long piece. We allow ZERO (max 1 in a long
    piece, never in email). feedback_em_dashes.
  - Headings: we additionally require plain English, no metaphors.
    feedback_plain_english_headings.

Usage:
    python3 .claude/skills/humanizer/scripts/check_ai_signs.py <file> [<file>...]
    python3 .claude/skills/humanizer/scripts/check_ai_signs.py <file> --summary
    cat draft.md | python3 .claude/skills/humanizer/scripts/check_ai_signs.py -

Exit 0 = clean. Exit 1 = hits. A hit kept on purpose (a quotation, a proper
noun, a word used literally) is fine - note it in the report.
"""
import re
import sys

# (sign id, label, [regex patterns])  - matched case-insensitively per sentence
SIGNS = [
    ("1.1", "Undue significance / legacy", [
        r"\bstands as\b", r"\bserves as a\b", r"\bis a testament\b", r"\bis a reminder\b",
        r"\b(crucial|pivotal|vital|significant|key) (role|moment|turning point)\b",
        r"\bunderscor\w+ (its|the) (importance|significance)\b",
        r"\bhighlight\w+ (its|the) (importance|significance)\b",
        r"\breflects broader\b", r"\bsymbolis\w+ its (ongoing|enduring|lasting)\b",
        r"\bsetting the stage for\b", r"\brepresents a shift\b", r"\bmarks a shift\b",
        r"\bevolving landscape\b", r"\bindelible mark\b", r"\bdeeply rooted\b",
        r"\bprompted broader reflection\b",
    ]),
    ("1.2", "Canned notability / media coverage", [
        r"\bindependent coverage\b", r"\b(local|national) media outlets\b",
        r"\btrade publications\b", r"\bfeatured in\b", r"\bprofiled in\b",
        r"\bactive social media presence\b", r"\bwritten by a leading expert\b",
    ]),
    ("1.3", "Superficial -ing analysis", [
        r",\s*(highlighting|underscoring|emphasis\w+|ensuring|reflecting|symbolis\w+|"
        r"contributing to|cultivating|fostering|encompassing|enhancing|showcasing)\b",
        r"\bvaluable insights\b", r"\b(align|resonate)s? with\b",
    ]),
    ("1.4", "Promotional / brochure language", [
        r"\bboasts a\b", r"\bvibrant\b", r"\bnestled\b", r"\bin the heart of\b",
        r"\bdiverse array\b", r"\bworld-class\b", r"\bstate-of-the-art\b",
        r"\bbreathtaking\b", r"\bstunning\b", r"\brenowned\b", r"\bgroundbreaking\b",
        r"\bcommitment to\b", r"\bexemplifies\b", r"\bseamless\b",
    ]),
    ("1.5", "Vague attribution", [
        r"\bexperts (say|argue|agree)\b", r"\bobservers (note|have cited)\b",
        r"\bstudies show\b", r"\bwidely regarded\b", r"\bindustry reports\b",
        r"\bsome critics argue\b", r"\bseveral sources\b", r"\bit is believed\b",
    ]),
    ("1.6", "Challenges/future-prospects formula", [
        r"\bdespite (its|these) (challenges|success)\b", r"\bfaces several challenges\b",
        r"\bcontinues to thrive\b", r"\bfuture outlook\b",
    ]),
    ("1.7", "Title-defining lead", [r"^\s*\w[\w\s]{0,40}\brefers to\b", r"\bis a curated (compilation|list)\b"]),
    ("2.1", "AI vocabulary", [
        r"^additionally\b", r"\bdelve\b", r"\bcrucial\b", r"\bpivotal\b", r"\btapestry\b",
        r"\btestament\b", r"\bmeticulous\w*\b", r"\bintricac\w+\b", r"\binterplay\b",
        r"\bgarner\w*\b", r"\bbolster\w+\b", r"\bunderscore\w*\b", r"\bfoster(ing|s)?\b",
        r"\benhance\w*\b", r"\bshowcas\w+\b", r"\bleverag\w+\b", r"\brobust\b",
    ]),
    ("2.2", "Copula avoidance (is/are/has)", [
        r"\bserves as\b", r"\bfunctions as\b", r"\boperates as\b", r"\brepresents\b",
        r"\bboasts\b", r"\bmaintains\b", r"\bbegan (his|her|their) career as\b",
    ]),
    ("2.3", "Vague association", [r"\bassociated with\b", r"\bin connection with\b", r"\bconnected to\b"]),
    ("2.4", "Negative parallelism", [
        r"\bnot only\b[^.!?]*\bbut (also)?\b",
        r"\bit('?s| is| was)? not just\b[^.!?]*\bit('?s| is| was)\b",
        r"\bthis (isn'?t|is not)\b[^.!?]*\bit('?s| is)\b",
        r"\bnot a\b[^.!?]*\bbut a\b",
        r"\bno \w+, no \w+, just\b",
    ]),
    ("3.1", "Title Case heading", [r"^#{1,6}\s+(?:[A-Z][a-z]+\s+){2,}[A-Z][a-z]+\s*$"]),
    ("3.3", "Bold-label bullet list", [r"^\s*[-*•]\s*\*\*[^*]+:\*\*", r"^\s*[-*•]\s*\*\*[^*]+\*\*:"]),
    ("3.5", "Emoji as formatting", [r"^#{1,6}\s*[\U0001F300-\U0001FAFF]", r"^\s*[-*•]\s*[\U0001F300-\U0001FAFF]"]),
    ("4.1", "Chatbot leftovers", [
        r"\bi hope this helps\b", r"^certainly[,!]", r"\bgreat question\b",
        r"\blet me know if\b", r"\bwould you like me to\b", r"\bin this section,? we will\b",
    ]),
    ("4.2", "Knowledge-cutoff / speculation about gaps", [
        r"\bas of my last update\b", r"\bwhile specific details are limited\b",
        r"\bnot widely (documented|disclosed)\b", r"\bbased on available information\b",
        r"\bmaintains a low profile\b",
    ]),
    ("4.3", "Placeholders", [r"\[your name\]", r"\[describe\b", r"INSERT_[A-Z]+", r"20\d\d-XX-XX"]),
    ("5.1", "Didactic disclaimer", [
        r"\bit'?s important to (note|remember|consider)\b", r"\bit is worth noting\b",
        r"\bmay vary\b", r"\bkeep in mind\b",
    ]),
    ("5.2", "Section summary / wrap-up opener", [
        r"^in (summary|conclusion)\b", r"^overall,", r"^ultimately,",
    ]),
]

SENT = re.compile(r"[^.!?\n]+[.!?]?")


def sentences(text):
    out = []
    for i, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        if line.lstrip().startswith(("#", "-", "*", "•", ">")) or len(line) < 200:
            out.append((i, line.strip()))
        for m in SENT.finditer(line):
            s = m.group().strip()
            if len(s) > 3:
                out.append((i, s))
    return out


def scan(text):
    hits = []
    seen = set()
    for lineno, sent in sentences(text):
        for sid, label, pats in SIGNS:
            for pat in pats:
                if re.search(pat, sent, re.I | re.M):
                    key = (sid, lineno, sent[:60])
                    if key in seen:
                        break
                    seen.add(key)
                    hits.append((sid, label, lineno, sent))
                    break
    return hits


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    summary = "--summary" in sys.argv
    if not args:
        print(__doc__)
        return 2

    total = 0
    for path in args:
        text = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
        hits = scan(text)
        # The `——` sign-off separator on every LinkedIn post is mandatory and exempt
        # (content-os Section D). Counting it as 2 violations was failing 27 of
        # Reyhan's own 35 published posts - a guaranteed false fail on anything
        # carrying the standard footer. Measured 2026-10-14.
        dashes = text.replace("——", "").count("—")
        print(f"\n=== {path} ===")
        print(f"em dashes in prose: {dashes}  (HOUSE RULE: default 0, max 1 in a long "
              f"piece, never in an email. The `——` sign-off separator is exempt.)")
        if dashes:
            total += dashes
        if not hits:
            print("signs of AI writing: NONE")
            continue
        total += len(hits)
        by_sign = {}
        for sid, label, lineno, sent in hits:
            by_sign.setdefault((sid, label), []).append((lineno, sent))
        print(f"signs of AI writing: {len(hits)} hit(s) across {len(by_sign)} sign(s)\n")
        for (sid, label), items in sorted(by_sign.items()):
            print(f"  [{sid}] {label}  x{len(items)}")
            if not summary:
                for lineno, sent in items[:4]:
                    s = sent if len(sent) <= 150 else sent[:150] + "..."
                    print(f"      L{lineno}: {s}")
                if len(items) > 4:
                    print(f"      ... and {len(items) - 4} more")
            print()

    if total:
        print("Fix what each sentence is DOING (puffing up, hedging, correcting a "
              "misconception nobody raised), not just the word that matched.")
        print("Then re-scan. Also run: content-os/banned_terms_check.py for house bans.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
