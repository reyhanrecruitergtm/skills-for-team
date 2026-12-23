---
name: subject-lines
description: Generates and scores email subject lines for RecruiterGTM. Three modes with OPPOSITE rules - newsletter/broadcast (opted-in list, sender name already does the work), cold email (stranger, internal camouflage wins), and deadline/reoffer. Produces variants across distinct ANGLES, not rewordings of one idea, then scores and ranks them. Invoke before finalising any subject line, or when a draft's subject feels weak. Grounded in coreyhaines31/marketingskills (51.7k stars), CosmoBlk/email-marketing-bible, and Reyhan's own sent-and-opened archive.
---

# Subject Lines Skill

## What This Skill Does

Writes the one line that decides whether anything else gets read. It generates **8-12 variants across
different angles**, scores them, and returns the top 3 plus the reasoning. It never returns three
rewordings of the same idea, which is the failure mode this skill exists to fix.

Invoke it from `newsletter-writer`, `email-writer`, `copy-engine`, `rgtm-outbound` and
`proposal-followup-sequence` whenever a subject line is needed.

---

## Locked Rules

### A. The three modes have OPPOSITE rules. Pick the mode first.

Getting this wrong is the biggest single error. Cold-email subject data is the most widely cited
on the internet and it is **wrong for a newsletter**, because it works by making a stranger think a
colleague emailed them. A subscriber already knows who Reyhan is; the sender name does that job.

| | **A1. Newsletter / broadcast** | **A2. Cold email** | **A3. Deadline / reoffer** |
|---|---|---|---|
| Reader | Opted in, knows Reyhan | Stranger | Knows us, stalled |
| Job of the line | Earn the open on interest | Survive the filter, look internal | State the fact and the date |
| Length | Under 60 chars (house locked); under ~25 opens highest | **2-4 words** | Short, carries the number |
| Case | Sentence case | **all lowercase** | Sentence case |
| Shape | `Topic - Hook` (hyphen with spaces, house locked) | Bare noun phrase | `{$ or thing} {until/ends} {day}` |
| Personalisation | Rarely | **Never a first name** (-12% replies, signals automation) | The price they were quoted |
| Example | `Claude Cowork for Recruiters - Where to Start?` | `sourcing velocity` | `$3,000 off until Friday` |

### B. Hard bans in every mode
- B1. **No emoji.** B2. **No urgency markers** ("Don't miss!", "Last chance!" as decoration - a real
  date is fine). B3. **No excessive punctuation** (-36% opens). B4. **No ALL CAPS words.**
- B5. **No first-name tokens in cold email.** Use pain-point, competitor or trigger-event variables instead (+26-50%).
- B6. **The house banned-phrase list applies to subjects too.** Run `content-os/banned_terms_check.py`.
- B7. **A deadline in the subject REQUIRES the matching deadline line in the body** (locked in `email-writer`).
- B8. **Never write a subject the body does not deliver.** A subject that overpromises costs the next ten opens.

### C. Generate across ANGLES, never variations
Draft one per angle, minimum 8. The angles are the point; the wording is second.

1. **The number** - the most specific figure in the piece. `$6,890 of build work, free`
2. **The reader as subject** - puts them in it. `Are you our 100th member?`
3. **The plain announcement** - what happened, no spin. `We're giving one recruiter the whole engine`
4. **Curiosity gap** - a real question the body answers. Never clickbait. `Where do I actually start?`
5. **The named thing** - a proper noun we own. `The Lucky 100th`
6. **Loss/scarcity, factual only** - a true count or date. `5 places from 100`
7. **The objection** - names what they are thinking. `You don't need another course`
8. **Internal/plain** - reads like a note, not a campaign. `the 100th member`
9. **Contrast with the old way** - `Sourcing at 6am, or not`
10. **The result** - the state they end up in. `Your outreach, written before you wake up`

### D. Scoring (score every variant, report the top 3)
Out of 100: **Specificity 30** (a number, a name, a date beats an adjective) · **Self-interest 25**
(what does the reader get) · **Curiosity 20** (is there a reason to open) · **Voice 15** (would Reyhan
say this out loud) · **Length/scan 10** (does it survive a phone inbox). Deliver 80+.

### E. Honesty guardrail: open rate is noise
Apple Mail Privacy Protection pre-loads pixels and Gmail auto-opens for summaries, so **open rate is
inflated and not comparable across sends or tools**. Judge a subject on **clicks, replies and revenue
per recipient**, never on opens alone. Benchmarks for context only: newsletters 20-30%, welcome
emails 50-60%, both MPP-inflated. Never report an open-rate lift as proof a subject worked.
When A/B testing: ~1 in 7 tests produces a real winner, so test at 95% confidence and do not
re-write a subject line on one send's data.

### F. House tension to surface, never silently resolve
`newsletter-writer` locks the `Topic - Hook` hyphen pattern under 60 characters. The open-rate data
says **under ~25 characters opens highest** and lowercase beats title case by ~14%. These conflict.
The locked house pattern wins by default. When it matters, offer Reyhan a short lowercase variant
as an explicit A/B test rather than quietly breaking the pattern.

### G. Reyhan's actual pick beats the rubric on flagship moments
Scored for the 100th-member send: `$6,890 of build work, free` (92) · `The Lucky 100th - $6,890 of
work, free` (90) · `Are you our 100th member?` (89). **He chose `The Lucky 100th`** — 15 characters,
pure named-thing, no number, not even the hyphen pattern. Then he used the number as a body headline
instead. The lesson: on a **flagship or brand moment**, a short ownable NAME can beat the specific
number, because the number still gets its moment in the body where it has room to land properly.
Section D's Specificity-30 weighting over-rewards putting the figure in the subject. For a recurring
or transactional send the number still wins. Offer the named-thing option whenever the piece has a
name worth owning.

---

## Output Format

Always deliver:
1. **Three subject lines**, each on its own line, each labelled with its angle and character count.
2. **One line on why the top one won.**
3. **Two runner-ups** held back, so there is something to test against.

---

## Reyhan's sent-and-approved archive (the voice layer)

These are real sent subjects. Match this register before anything else.

| Subject | Mode | Why it worked |
|---|---|---|
| `Claude Cowork for Recruiters - Where to Start?` | Newsletter | Topic + the exact question the reader has. Pulled 79 replies. |
| `OutboundOS - The Lead Gen Engine for Recruiters` | Newsletter | Named product + plain description of what it is. |
| `Claude Code Ops Manager. Done for you. Free.` | Newsletter | Three full stops. The word "Free" doing the work. |
| `My 2026 Manifestation - It's Finally Happening` | Newsletter | Personal, curiosity, zero product. |
| `We Made It Happen - The First Mastermind` | Newsletter | Result first, subject second. |
| `$10M recruitment business with 0 employees` | Newsletter | Two numbers in tension. No verb needed. |
| `$3,000 off until Friday` | Reoffer | Approved over 5 variants. Amount + deadline, nothing else. |
| `Last chance - RecruiterGTM at $1,497 ends Friday 5 PM` | Reoffer | Price and the exact hour. |
| `sourcing velocity` / `the mep role` | Cold email | Two words, lowercase, reads internal. |

**The pattern across all of them:** a number, a named thing, or a real question. Never an adjective
doing the persuading.
