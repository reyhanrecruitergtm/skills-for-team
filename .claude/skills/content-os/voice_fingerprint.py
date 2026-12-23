#!/usr/bin/env python3
"""ContentOS voice fingerprint — the POSITIVE gate.

Every other script in this pipeline is subtractive: it tells you which words to
avoid. None of them measures whether a draft RESEMBLES Reyhan. That gap is why
drafts have cleared banned_terms_check + check_ai_signs + hollow_line_check +
the anti-slop rubric and still come back "it sucks" (2026-09-28) or "that is not
how I would say it" (2026-10-11, twice).

This script measures resemblance. It derives the baseline from Reyhan's own
finalized posts in content/linkedin-posts.md, so it self-updates every time a
post is appended, then scores a draft against that baseline and names the
specific sentences that break the pattern.

CALIBRATION RULE (do not break it): the median score of the corpus against
itself must stay >= 85. Any new metric that drops Reyhan's own posts below that
is measuring the wrong thing and must be removed. Validate with --self-test.

Usage:
    python3 voice_fingerprint.py <draft.txt>
    python3 voice_fingerprint.py <draft.txt> --mode reflection
    python3 voice_fingerprint.py --baseline        # print corpus stats
    python3 voice_fingerprint.py --self-test       # calibrate against corpus

Modes: framework (default) · reflection · video
Exit 0 = >= 85 and no hard break. Exit 1 = below bar.
"""
import json
import os
import re
import statistics as st
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
# Reyhan's corpus is the default. Override with --corpus <path> or the env var
# CONTENTOS_CORPUS to measure ANYBODY's voice: a client's (contentos-daleo and
# contentos-patrickhow already keep a recent-posts.md), or a community member's
# own export. The whole tool is corpus-relative, so it has no opinion about
# whose voice is correct - it only measures distance from the corpus you give it.
CORPUS = os.environ.get("CONTENTOS_CORPUS") or os.path.join(
    HERE, "..", "..", "..", "content", "linkedin-posts.md")

SEPARATOR = "——"

# --- Additive habits. These are the five edits Reyhan makes most often. Every
# one of them survives all four existing gates, because none is a banned word.
HABITS = [
    # L10 / L16 / L47 / L50 - the single most repeated edit in edit-learnings.md
    ("aphorism-close", 5,
     "Aphoristic closing line. Reyhan deletes these every time (5 logged instances). "
     "End on a CTA (comment keyword, DM ask, book a call) or a plain fact. Never a question (L67).",
     [r"\bis not a system\b", r"\bthat is (the|what) (whole )?(point|game|job|work)\b",
      r"\bthe (harder|deeper|more) .{0,40}, the (harder|deeper|more|less)\b",
      r"^\w[\w\s]{0,30} is (just|simply|only) \w+\.$",
      r"\bnobody (else )?(is|will be) (willing|going) to\b"]),
    # L1 / L32 - he states things flatly and larger than the draft hedges them
    ("hedge", 4,
     "Hedge. He cuts these and makes the claim bigger and shorter.",
     [r"\bstill the closest thing\b", r"\bthe closest thing i have to\b", r"\barguably\b",
      r"\bpretty much\b", r"\bsomewhat\b", r"\bfairly \w+\b", r"\bkind of\b", r"\bsort of\b",
      r"\bi (would|'d) argue\b", r"\bit could be said\b", r"\bperhaps\b", r"\bin some ways\b",
      r"\bto some extent\b", r"\bmore or less\b"]),
    # L3 / L9 / L17 / L19 / L47 - 5 logged instances
    ("negation-setup", 5,
     "Setting a point up with what it is NOT. He converts these into a direct "
     "question or a direct statement (B2.9). Lead with what it IS.",
     [r"\bwas never (the|about|my)\b", r"\bdoes not look like\b[^.?!]*\bit looks like\b",
      r"\bthis is not (about|only)\b", r"\bit is not (just|only) \w+[,.]",
      r"\bnot just \w+[.!]", r"\bnot a \w+\.\s+not a \w+", r"\bis not \w+\.\s+it is\b",
      # the contracted / plural form of the same move, and the paired restatement
      r"\b(aren'?t|isn'?t|are not|is not|do not|don'?t|was not|wasn'?t)\b[^.?!]*[.?!]\s*"
      r"(they'?re|it'?s|they are|it is|he is|she is|the \w+ is)\b",
      r"\b\w+ (isn'?t|is not) the same thing as\b",
      r"\bthe (problem|issue|gap) (isn'?t|is not)\b"]),
    # L18 / B2.10 - he inserts a human-situation beat where the draft writes a label
    ("label-thesis", 4,
     "Labelled thesis sentence. He deletes these and lets the behaviour carry it "
     "(B2.10) - name who is doing the opposite and what it costs them.",
     [r"\bthe (part|thing) that (decides|matters|makes the difference)\b",
      r"\bwhat (makes|made) (this|that|it) work is\b",
      r"\bthe real (problem|question|issue) (here )?is\b",
      r"\bthat is where .{0,30} (comes in|lives|sits)\b"]),
    # L33 / L44 / L45 - traded substance for a nice image, three logged instances
    ("vague-scope", 3,
     "Hand-waving where a mechanism or a threshold belongs (L44/L45). Name the "
     "number, the tool, or the step.",
     [r"\bthe numbers are there\b", r"\beverything that (comes|follows) after\b",
      r"\bat scale\b", r"\bunder the hood\b", r"\bdo the heavy lifting\b",
      r"\bmoves? the needle\b"]),
]

CONTRACTED = re.compile(
    r"\b(i'm|i've|i'll|i'd|don't|can't|won't|didn't|doesn't|isn't|aren't|wasn't|haven't|"
    r"hasn't|it's|that's|you're|you've|they're|we're|we've|here's|there's|let's|couldn't|"
    r"shouldn't|wouldn't)\b", re.I)
EXPANDED = re.compile(
    r"\b(i am|i have|i will|do not|does not|cannot|can not|will not|did not|is not|are not|"
    r"was not|have not|has not|it is|that is|you are|you have|they are|we are|we have|"
    r"here is|there is|could not|should not|would not)\b", re.I)
CONNECTOR = {"so", "and", "but", "then", "because", "which", "or", "now", "yet"}

STOPCAPS = {
    "I", "I'd", "I'll", "I'm", "I've", "The", "This", "That", "We", "You", "Your", "It",
    "And", "But", "So", "On", "In", "At", "As", "If", "Then", "Before", "After", "Let",
    "Here", "There", "What", "When", "Where", "Why", "How", "Thanks", "Best", "Hi", "Hey",
    "Are", "Do", "Is", "Would", "Could", "Can", "All", "Both", "Every", "Now", "Most",
    "Comment", "Drop", "DM", "My", "His", "Her", "Their", "Our", "One", "Two", "Three",
}


def body_of(text: str) -> str:
    """Strip the audit stamp, the sign-off block and braille spacers."""
    text = text.split("`Checks:")[0]
    text = re.split(r"^\s*Checks:", text, flags=re.M)[0]
    text = text.split(SEPARATOR)[0]
    text = re.sub(r"^\s*---\s*(RECORDING|GRAPHIC).*", "", text, flags=re.M | re.S)
    return re.sub("⠀", "", text).strip()


def sentences(body: str):
    out = []
    for line in body.splitlines():
        line = line.strip()
        if not line:
            continue
        line = re.sub(r"^[🪓✔️→•✅❌⚡\-\*]\s*", "", line)
        line = re.sub(r"^[1-9]⃣\s*|^[1-9]️⃣\s*", "", line)
        for s in re.split(r"(?<=[.!?])\s+", line):
            s = s.strip()
            if s:
                out.append(s)
    return out


def blocks_of(body: str):
    return [b for b in re.split(r"\n\s*\n", body) if b.strip()]


def measure(text: str) -> dict:
    body = body_of(text)
    ss = sentences(body)
    wl = [len(s.split()) for s in ss] or [0]
    blks = blocks_of(body)
    single = sum(1 for b in blks if len([l for l in b.splitlines() if l.strip()]) == 1)
    words = re.findall(r"[A-Za-z']+", body)

    nums = len(re.findall(r"\d", body))
    propers = 0
    for s in ss:
        for tok in s.split()[1:]:
            bare = tok.strip(".,;:!?()'\"")
            if len(bare) > 1 and bare[0].isupper() and bare not in STOPCAPS:
                propers += 1

    conn = sum(1 for s in ss
               if re.sub(r"^[^A-Za-z]+", "", s).split()
               and re.sub(r"^[^A-Za-z]+", "", s).split()[0].lower() in CONNECTOR)
    c = len(CONTRACTED.findall(body))
    e = len(EXPANDED.findall(body))

    return {
        "chars": len(body),
        "sentences": len(ss),
        "blocks": len(blks),
        "single_line_block_pct": 100.0 * single / len(blks) if blks else 0.0,
        "sent_mean": st.mean(wl),
        "sent_sd": st.pstdev(wl) if len(wl) > 1 else 0.0,
        "pct_short": 100.0 * sum(1 for w in wl if w <= 7) / len(wl),
        "pct_long": 100.0 * sum(1 for w in wl if w >= 15) / len(wl),
        "opener_words": wl[0] if wl else 0,
        "connector_pct": 100.0 * conn / len(ss) if ss else 0.0,
        "contraction_pct": 100.0 * c / (c + e) if (c + e) else 0.0,
        "contract_per_100w": 100.0 * c / len(words) if words else 0.0,
        "em_dash": body.count("—"),
        "questions": body.count("?"),
        "concrete_per_100w": 100.0 * (nums + propers) / len(words) if words else 0.0,
        "presence_per_100w": 100.0 * len(re.findall(
            r"\b(i|my|me|mine|you|your|yours|we|our|us)\b", body, re.I)) / len(words)
            if words else 0.0,
        "has_bullets": bool(re.search(r"^\s*[🪓✔️→•✅❌⚡]|^\s*[1-9]️⃣", body, re.M)),
        "_body": body,
        "_sentences": ss,
    }


def load_corpus(path=None):
    path = os.path.normpath(path or CORPUS)
    src = open(path, encoding="utf-8").read()
    # Format A: fenced blocks (content/linkedin-posts.md)
    posts = [b.strip() for b in re.findall(r"^```\n(.*?)^```", src, flags=re.S | re.M)
             if len(b.strip()) > 150]
    if not posts:
        # Format B: "## [n] date · reactions" sections from an Apify/LinkedIn scrape,
        # as used by the client ContentOS skills' recent-posts.md.
        for chunk in re.split(r"^## ", src, flags=re.M)[1:]:
            body = re.sub(r"^.*$", "", chunk, count=1, flags=re.M)          # drop header
            body = re.sub(r"^\[Post URL\].*$", "", body, flags=re.M)        # drop link line
            body = re.sub(r"^\*\*.*?\*\*.*$", "", body, flags=re.M)        # drop bold meta
            body = body.strip()
            if len(body) > 150:
                posts.append(body)
    if not posts:
        raise SystemExit(f"no posts found in {path} - expected ``` fenced blocks or "
                         f'"## " delimited sections')
    return [measure(p) for p in posts]


def baseline(ms):
    keys = ["chars", "single_line_block_pct", "sent_mean", "sent_sd", "pct_short",
            "pct_long", "connector_pct", "contraction_pct", "contract_per_100w",
            "concrete_per_100w", "presence_per_100w", "opener_words", "questions",
            "em_dash"]
    out = {}
    for k in keys:
        v = sorted(m[k] for m in ms)
        out[k] = {"median": st.median(v), "p10": v[int(0.10 * len(v))],
                  "p90": v[min(len(v) - 1, int(0.90 * len(v)))],
                  "mean": st.mean(v)}
    out["_n"] = len(ms)
    out["bullet_pct"] = 100.0 * sum(1 for m in ms if m["has_bullets"]) / len(ms)
    return out


# metric -> (label, low, high, penalty, fix)  — bands are corpus-derived, widened
# to the p10/p90 envelope so his own posts sit inside them.
# metric -> (label, low, high, penalty, fix)  — every band is the corpus p05/p95
# envelope, so Reyhan's own posts sit inside it. ADVISORY metrics carry penalty 0:
# they are reported as a nudge because the corpus itself is split on them.
# Distributional metrics (rhythm, short/long mix, connectors) are skipped on
# drafts under 8 sentences, where percentages are noise.
DISTRIBUTIONAL = {"sent_sd", "pct_short", "pct_long", "connector_pct"}


def bands(bl, mode):
    """Every statistical band is DERIVED from the corpus you pointed at, not
    hard-coded (2026-10-15). Before this, the thresholds were Reyhan's numbers
    even when the baseline came from somebody else's posts, so running it on
    Justin Daleo's corpus reported MISCALIBRATED at 84 purely because he uses
    contractions and Reyhan does not. A voice tool that encodes one person's
    voice in its thresholds cannot be handed to anybody.

    What stays FIXED is only what is voice-independent: the additive habits in
    HABITS (an aphoristic close, a negation setup, a fragment naming a withheld
    noun) are AI tells in anybody's writing, so they are not corpus-relative.
    """
    def lo(metric, floor=None):
        v = bl[metric]["p10"]
        return max(floor, v) if floor is not None else v

    def hi(metric, ceil=None):
        v = bl[metric]["p90"]
        return min(ceil, v) if ceil is not None else v

    pad = lambda x, f: x * f

    b = {
        "contract_per_100w": ("contractions /100w", 0, max(0.5, pad(hi("contraction_pct"), 0)
                              if False else bl["contract_per_100w"]["p90"] * 1.4), 10,
                              f"Contraction rate is outside this corpus. This author runs a median of "
                              f"{bl['contract_per_100w']['median']:.1f} per 100 words. Reyhan's is ZERO, and it is "
                              f"the marker a model breaks by default - check yours before trusting a draft."),
        "em_dash": ("em dashes in body", 0, max(0, bl["em_dash"]["p90"]), 12,
                    f"Em dashes outside this corpus (author median {bl['em_dash']['median']:.0f}). "
                    f"Rewrite as two sentences."),
        "single_line_block_pct": ("one-line paragraphs", pad(lo("single_line_block_pct"), 0.85),
                                  100, 8,
                                  f"Paragraph blocks are longer than this author writes them - "
                                  f"{bl['single_line_block_pct']['median']:.0f}% of theirs are a single line."),
        "sent_sd": ("rhythm spread (sd)", pad(lo("sent_sd"), 0.88), 99, 10,
                    f"Sentence lengths are more uniform than this author's (their sd is "
                    f"{bl['sent_sd']['median']:.1f}) - the clearest machine tell. Put a short line "
                    f"next to a long one."),
        "pct_short": ("short sentences <=7w", pad(lo("pct_short"), 0.9), 100, 6,
                      "Fewer short beats than this author uses."),
        "pct_long": ("long sentences >=15w", pad(lo("pct_long"), 0.8), 100, 6,
                     "Fewer long sentences than this author uses. All-staccato is its own "
                     "tell."),
        "connector_pct": ("conversational openers", max(3.0, lo("connector_pct")), 100, 0,
                          "ADVISORY. Share of sentences opening on So / And / Then / But. "
                          "Cheapest humanising move there is, but do not force it - a third "
                          "of Reyhan's posts use none."),
        "presence_per_100w": ("presence /100w", pad(lo("presence_per_100w"), 0.9), 99, 8,
                              f"The draft is impersonal: this author runs "
                              f"{bl['presence_per_100w']['median']:.1f} I/you/we per 100 words. Measured across "
                              f"Reyhan's posts vs 40 machine drafts this was the ONE feature that "
                              f"separated them, while sentence mechanics showed no gap at all. "
                              f"Put a person back in it."),
        "concrete_per_100w": ("concreteness /100w", pad(lo("concrete_per_100w"), 0.9), 99, 10,
                              f"Too few names, numbers, tools or dates - this author averages "
                              f"{bl['concrete_per_100w']['median']:.1f} per 100 words. Every paragraph needs one."),
        "opener_words": ("hook length", 2, max(12, hi("opener_words") * 1.3), 6,
                         f"Hook runs longer than this author's (median {bl['opener_words']['median']:.0f} words)."),
        "chars": ("body length", pad(lo("chars"), 0.8), pad(hi("chars"), 1.1), 8,
                  f"Body length outside this author's range (median "
                  f"{bl['chars']['median']:.0f} chars). Prose padding is what pushes a draft over."),
    }
    if mode == "reflection":
        lab, l_, h_, _, fix = b["chars"]
        b["chars"] = (lab, l_, h_ * 1.3, 4, fix)
        b.pop("pct_short", None)
    if mode == "video":
        b["chars"] = ("body length", 200, 950, 8,
                      "Video caption: under ~80 words of body (content-os L0-L3).")
        b.pop("pct_long", None)
        b.pop("single_line_block_pct", None)
    return b


# ---- voice-INDEPENDENT checks -------------------------------------------------
# Everything below is an AI tell in anybody's writing, so unlike bands() these are
# NOT corpus-relative and stay fixed when the tool is pointed at another author.

# L59 (2026-10-15). Mine: "...arrives in the same place. His inbox." Reyhan:
# "adding a full stop then 'His Inbox' is a common AI pattern trying to use 2
# word sentence to sound impactful."
#
# Calibrated against his own 35 posts, where a blunt 2-3-word-fragment rule
# flagged NINE legitimate lines ("No MCP. No open API.", "Skilled. Meticulous.",
# "Lazy automation is.", "Free."). His fragments either come in RUNS or carry a
# verdict with a verb. The AI move is narrower and this targets only it: the
# preceding clause withholds the noun, and the fragment then names it.
WITHHOLD = re.compile(
    r"\b(the same place|one place|the same thing|one thing|somewhere|the reason|"
    r"the answer|the problem|the difference|the same person|one person|the first place)"
    r"[^.!?]*[.!]$", re.I)
# An explicit list only. A wildcard for third-person verbs (\w+s) matched "His"
# in "His inbox." and silently exempted the exact line this check exists for.
HAS_VERB = re.compile(
    r"\b(is|are|was|were|be|been|do|does|did|doesn'?t|has|have|had|can|cannot|"
    r"will|won'?t|would|should|gets|goes|works|runs|comes|stays|wins|counts)\b", re.I)


def rhythm_fragment_check(m):
    lines = [l.strip() for l in m["_body"].splitlines() if l.strip()]
    hits = []
    for i, line in enumerate(lines):
        if i == len(lines) - 1:                        # final beat is his (L11)
            continue
        if re.match(r"^[\U0001F300-\U0001FAFF\u2714\u2192\u2022\u26a1]|^[1-9]\ufe0f\u20e3", line):
            continue
        frags = [f.strip() for f in re.split(r"(?<=[.!?])\s+", line) if f.strip()]
        if len(frags) < 2:
            continue
        shorts = [f for f in frags if 1 <= len(f.split()) <= 3]
        if len(shorts) != 1:                           # a RUN of fragments is his
            continue
        frag = shorts[-1]
        if frag is not frags[-1]:
            continue
        if not WITHHOLD.search(" ".join(frags[:-1])):
            continue
        if HAS_VERB.search(frag.rstrip(".!")):         # a verdict with a verb is his
            continue
        hits.append(frag)
    return hits


IMPERATIVE_OPEN = re.compile(
    r"^(comment|drop|dm|send|show|name|pick|go|take|put|hit|book|reply|tell|try|read|"
    r"start|stop|look|count|repeat|steal|watch|get|ask|share|join|subscribe|if|hope|"
    r"what|which|how|when|who|why|are|do|does|have|has|can|could|would|is)\b", re.I)


def question_close_check(m):
    """Returns the final body line if it is a question (L67, locked 2026-10-17)."""
    lines = [l.strip() for l in m["_body"].splitlines() if l.strip()]
    if lines and lines[-1].rstrip().endswith("?"):
        return lines[-1]
    return None


def closing_check(m):
    """The final body line. In Reyhan's corpus every one of the 35 published posts
    closes on a comment-keyword CTA, a question, an instruction, or a plain fact
    with a number or a name. An abstract generalisation in that slot is the
    aphorism he deletes (5 logged instances: edit-learnings L10, L16, L47, L50)."""
    lines = [l.strip() for l in m["_body"].splitlines() if l.strip()]
    if not lines:
        return None
    last = re.sub(r"^[\U0001F300-\U0001FAFF\u2714\u2192\u2022\u26a1]\s*", "", lines[-1])
    if "?" in last or IMPERATIVE_OPEN.match(last):
        return None
    if re.search(r"\d", last):
        return None
    for tok in last.split()[1:]:
        bare = tok.strip(".,;:!?()'\"")
        if len(bare) > 1 and bare[0].isupper() and bare not in STOPCAPS:
            return None
    if len(last.split()) <= 2:          # "Repeat." - his own one-word beat, L11
        return None
    return last


def score(text, mode, bl):
    m = measure(text)
    rows, penalty = [], 0
    for key, (label, lo, hi, pen, fix) in bands(bl, mode).items():
        if key in DISTRIBUTIONAL and m["sentences"] < 8:
            continue
        v = m[key]
        ok = lo <= v <= hi
        if not ok:
            penalty += pen
        rows.append((ok, label, v, lo, hi, fix, pen))

    habits = []
    for name, pen, why, pats in HABITS:
        for s in m["_sentences"]:
            for p in pats:
                if re.search(p, s, re.I):
                    habits.append((name, why, s))
                    penalty += pen
                    break
            else:
                continue
            break

    for mm in re.finditer(r"\binside (recruitment agencies|recruitment firms|agencies|firms)\b",
                          m["_body"], re.I):
        habits.append(("inside-not-for",
                       "L65 (2026-10-15): we build things FOR recruitment agencies, not "
                       "\"inside\" them. Reyhan: \"Excessive use of the word inside, it is "
                       "unnecessary here.\" Keep \"inside\" only where the location is the point.",
                       mm.group(0)))
        penalty += 5

    # Cross-sentence negation pair: "X does NOT do A. X does A-alternative."
    # The signature is a REPEATED VERB, negated then affirmed - not merely a
    # negation followed by a pronoun, which fires all over his real corpus
    # (calibrated 2026-10-15: pronoun-only matching dropped his own pass rate
    # from 97% to 80%).
    NEG = re.compile(r"\b(aren'?t|isn'?t|are not|is not|do not|don'?t|doesn'?t|was not|"
                     r"wasn'?t|never)\b", re.I)
    SUBJ = re.compile(r"^(they|it|he|she|we|you|that|this|the \w+)\b", re.I)
    STOP = {"the","a","an","of","to","in","on","with","for","and","but","that","this",
            "they","it","he","she","we","you","is","are","was","were","be","been","not",
            "do","does","did","have","has","had","their","them","there","here","what",
            "which","who","from","at","by","as","so","if","then","one","most","all"}
    ss_ = m["_sentences"]
    for i in range(min(4, max(0, len(ss_) - 1))):
        a, b = ss_[i], ss_[i + 1]
        if not (NEG.search(a) and SUBJ.match(b.strip())):
            continue
        wa = {w.lower().strip(".,!?;:") for w in a.split()} - STOP
        wb = {w.lower().strip(".,!?;:") for w in b.split()} - STOP
        shared = wa & wb
        if shared:
            habits.append(("negation-setup",
                           "A verb negated in one sentence and affirmed in the next "
                           f"(shared: {', '.join(sorted(shared)[:3])}) - the textbook AI "
                           "hook. Lead with what it IS (B2.9); a direct question is his "
                           "preferred way in.",
                           f"{a} / {b}"))
            penalty += 5
            break

    for frag in rhythm_fragment_check(m):
        habits.append(("rhythm-fragment",
                       "A two or three word fragment after a full stop, used for impact "
                       "(L59, 2026-10-15). Reyhan: \"a common AI pattern trying to use 2 word "
                       "sentence to sound impactful\". Fold it into the sentence before it. "
                       "A closing beat is exempt (L11); this one is mid-post.",
                       frag))
        penalty += 6

    # 2026-10-17, Reyhan: "why are we ending the post with an open-ended question,
    # this should be a rule to never do." A question in the closing slot is a
    # hard fail regardless of what the corpus statistics say (his live
    # instruction beats the gate, SKILL.md THE FINGERPRINT consequence 2).
    qclose = question_close_check(m)
    if qclose:
        penalty += 15
        habits.append(("question-close",
                       "The post closes on a question. Reyhan locked this as never-do on "
                       "2026-10-17 (L67). Close on a CTA: a comment keyword, a DM ask, "
                       "or a book-a-call line.", qclose))

    close = closing_check(m)
    if close:
        penalty += 5
        habits.append(("aphorism-close", 
                       "The closing line is an abstract generalisation. All 35 published "
                       "posts close on a keyword CTA, an instruction, or a fact with a number "
                       "or a name. He deletes the clever last line every time "
                       "(L10/L16/L47/L50).", close))

    total = max(0, 100 - penalty)
    if qclose:
        total = min(total, 84)   # a question close can never pass the 85 bar (L67)
    return total, rows, habits, m


def render(path, mode, bl):
    text = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
    total, rows, habits, m = score(text, mode, bl)
    print(f"=== voice fingerprint · {path} · mode={mode} ===")
    print(f"baseline: {bl['_n']} finalized posts in content/linkedin-posts.md\n")
    print(f"{'':3} {'metric':<26} {'draft':>8}   {'his range':<14} ")
    for ok, label, v, lo, hi, fix, pen in rows:
        rng = f"{lo:g}-{hi:g}" if hi < 99 else f">={lo:g}"
        tag = "ok " if ok else ("adv" if pen == 0 else "OFF")
        print(f"{tag} {label:<26} {v:>8.1f}   {rng:<14}")
    off = [r for r in rows if not r[0]]
    if off:
        print("\n--- what to change ---")
        for _, label, v, lo, hi, fix, pen in off:
            print(f"  [{label}]{'' if pen else ' (advisory)'} {fix}")
    if habits:
        print(f"\n--- additive habits ({len(habits)}) · the edits he actually makes ---")
        for name, why, s in habits:
            print(f"  [{name}] {why}")
            print(f"     \"{s[:120]}\"")
    if mode == "framework" and not m["has_bullets"]:
        print("\n  [framework] No bullet list. In framework mode the bullets carry the post "
              f"(hook -> intro -> bullets -> proof -> CTA). {bl['bullet_pct']:.0f}% of his "
              "posts have one; a framework post without one is the 2026-09-28 rejection.")
    print(f"\nSCORE {total}/100   " + ("PASS" if total >= 85 else "BELOW BAR - revise"))
    print("Resemblance only. Still run banned_terms_check.py + hollow_line_check.py.")
    return 0 if total >= 85 else 1


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return 2
    corpus_path = None
    if "--corpus" in args:
        corpus_path = args[args.index("--corpus") + 1]
        args = [a for a in args if a != corpus_path]
    ms = load_corpus(corpus_path)
    bl = baseline(ms)
    globals()["CORPUS"] = os.path.normpath(corpus_path or CORPUS)

    if "--baseline" in args:
        print(f"corpus: {bl['_n']} posts · bullets in {bl['bullet_pct']:.0f}%")
        for k, v in bl.items():
            if k.startswith("_") or k == "bullet_pct":
                continue
            print(f"  {k:<24} median {v['median']:>8.1f}   p10 {v['p10']:>7.1f}   p90 {v['p90']:>7.1f}")
        return 0

    if "--self-test" in args:
        scores = [score(m["_body"], "framework", bl)[0] for m in ms]
        med = st.median(scores)
        print(f"self-test over {len(scores)} posts in {os.path.basename(os.path.normpath(corpus_path or CORPUS))}")
        print(f"  median {med:.0f} · mean {st.mean(scores):.0f} · min {min(scores)} · max {max(scores)}")
        print(f"  pass rate (>=85): {100*sum(1 for s in scores if s>=85)/len(scores):.0f}%")
        print("  CALIBRATED" if med >= 85 else "  MISCALIBRATED - a metric is measuring the wrong thing")
        return 0 if med >= 85 else 1

    mode = "framework"
    if "--mode" in args:
        mode = args[args.index("--mode") + 1]
    return render(args[0], mode, bl)


if __name__ == "__main__":
    sys.exit(main())
