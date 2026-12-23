#!/usr/bin/env python3
"""
Hollow-line check — content-os Section C, made mechanical.

The banned-terms and humanizer scripts catch WORDS and GRAMMAR. Neither can catch a
sentence that is simply empty: no banned vocabulary, no AI tell, and nothing the reader
did not already know. Those lines pass both gates and reach Reyhan.

Built 2026-09-30 after "That's the sequence the team is working to." survived both
scripts and shipped in a draft to Duncan Seward.

THE TEST (Section C): every line must trace back to a concrete anchor — a person, number,
date, project, tool, or decision. A line that only agrees with the line before it, or that
could sit in any other founder's email unchanged, is hollow. Delete it.

This flags candidates. It is a heuristic, so it over-flags on purpose: a WARNING to review,
never a hard fail. Judgement still belongs to the writer. Silence from this script is not
permission to skip reading the draft back.

Usage: python3 hollow_line_check.py <file> [file ...]
"""
import re
import sys

# Sentence frames whose job is to confirm, agree, or round off without adding anything.
HOLLOW_FRAMES = [
    (r"^that'?s\s+(the|what|how|why|exactly|where)\b", "confirm-only opener ('That's the/what/why...')"),
    (r"^this\s+is\s+(what|why|how|where)\b", "confirm-only opener ('This is what/why...')"),
    (r"^(we|i)'?re\s+(aligned|on the same page|in agreement)\b", "bare agreement, no substance"),
    (r"\bthat'?s\s+exactly\s+(why|what|how)\b", "self-congratulatory connective"),
    (r"\bis\s+what\s+.{0,40}\b(is all about|looks like|means to me)\b", "abstract summary line"),
    (r"\b(the team|we|i)\s+(is|are|am)\s+working\s+(to|towards|toward)\b\s*[.!?]?$", "vague statement of effort"),
    (r"\b(properly|genuinely|truly|effectively)\s*[.!?]$", "sentence ends on a bare intensifier"),
    (r"\beverything\s+that\s+(comes|follows)\s+after\b", "vague scope filler"),
    (r"^(and\s+)?(that|this|it)\s+(is|was)\s+(the|a)\s+\w+\s*[.!?]$", "pronoun-led filler with no content"),
    (r"\bwhich is (exactly )?(the point|why)\b\s*[.!?]$", "aphoristic tail"),
    (r"\bthat'?s\s+the\s+(whole\s+)?(point|idea|goal)\b", "aphoristic tail"),
]

# Words that are capitalised but do not count as a concrete anchor.
STOPCAPS = {
    "I", "I'd", "I'll", "I'm", "I've", "The", "This", "That", "We", "You", "Your", "It",
    "And", "But", "So", "On", "In", "At", "As", "If", "Then", "Before", "After", "Let",
    "Here", "There", "What", "When", "Where", "Why", "How", "Thanks", "Best", "Hi", "Hey",
    "Close", "Are", "Do", "Is", "Would", "Could", "Can", "All", "Both", "Every", "Now",
}


def has_anchor(sentence: str) -> bool:
    """A sentence is anchored if it names something real: a number, %, or a proper noun."""
    if re.search(r"\d", sentence):
        return True
    # a capitalised token that is not sentence-initial and not a common word
    tokens = sentence.split()
    for tok in tokens[1:]:
        bare = tok.strip(".,;:!?()'\"")
        if bare and bare[0].isupper() and bare not in STOPCAPS and len(bare) > 1:
            return True
    return False


def split_sentences(text: str):
    """Yield (sentence, line_no) skipping greetings, sign-offs and bullets."""
    for line_no, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        if not stripped or stripped.startswith(("-", "*", "•", ">", "#")):
            continue
        for sent in re.split(r"(?<=[.!?])\s+", stripped):
            sent = sent.strip()
            if len(sent.split()) >= 3:
                yield sent, line_no


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2

    total = 0
    for path in sys.argv[1:]:
        with open(path) as fh:
            text = fh.read()
        print(f"=== {path} ===")
        hits = []
        for sent, line_no in split_sentences(text):
            low = sent.lower()
            anchored = has_anchor(sent)
            for pattern, why in HOLLOW_FRAMES:
                if re.search(pattern, low):
                    # An anchored sentence earns its place even in a hollow frame.
                    if anchored:
                        continue
                    hits.append((line_no, why, sent))
                    break

        if not hits:
            print("hollow lines: NONE flagged")
            print("Heuristic only. Still read every sentence back and ask: "
                  "if I delete this, what does the reader lose?\n")
            continue

        total += len(hits)
        print(f"hollow lines: {len(hits)} to review\n")
        for line_no, why, sent in hits:
            print(f"  L{line_no}: {why}")
            print(f"    \"{sent}\"")
            print("    -> Delete it, or replace it with the concrete fact behind it.\n")

    if total:
        print("content-os Section C: a line that only agrees with the line before it is hollow. Cut it.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
