# Newsletter Writer Skill

## What This Skill Does
Writes the RecruiterGTM beehiiv newsletter in Reyhan's exact voice and structure. Based on real sends (April 9 "Claude Cowork for Recruiters", March 10 "OutboundOS - The Lead Gen Engine for Recruiters").

## How to Invoke
Paste the topic + any source material (LinkedIn post, landing page, offer, demo video) + desired CTA → `/newsletter-writer`

## When to Use This Skill
- Any beehiiv newsletter send from `recruitergtm@mail.beehiiv.com`
- Weekly Wednesday newsletter slot
- Offer-driven broadcasts (DFY drops, community openings, product releases)
- Never freehand a newsletter. Always run through this skill.

---

## The Reyhan Newsletter Format

### Shape
Every newsletter follows the same 7-part shape. Keep the same order every time.

1. **Subject line** — INVOKE `/subject-lines` (mode A1 newsletter) to generate and score these; never freehand one. Short, benefit-led or curiosity-led. Hyphen with spaces separates the topic from the hook. Examples:
   - "Claude Cowork for Recruiters - Where to Start?"
   - "OutboundOS - The Lead Gen Engine for Recruiters"

2. **Opener stat + contrast line + analogy** — three lines, one per line. Stat grounds the claim. Contrast sets up the problem. Analogy makes it stick.
   - "43% of recruitment agencies are using AI in 2026."
   - "Most of them are using it to rewrite job descriptions and summarise CVs."
   - "That is like buying a Formula 1 car and using it to drive to Tesco."

3. **Setup paragraph** — 2-4 sentences. What we did, where, how many people saw it, why this email exists. Keep it matter-of-fact, not salesy.

4. **Numbered list (3-5 items)** — this is the spine. Each item:
   - `1. Title - short benefit line` (bold the whole line)
   - One short paragraph underneath (3-5 sentences max)
   - One concrete proof point with a number (candidates sourced, posts written, time saved)
   - Optional sub-bullets for sub-items using the `Thing: description` pattern

5. **"Why this matters now"** — one short paragraph. Usually another market stat (X% of talent leaders / agencies / founders) and a consequence line. Half fear of missing out, half data. Never doomer, never hype.

6. **The offer / giveaway** — one paragraph. Make it feel generous, not pitchy. Use "So what am I giving away here?" / "Here is what I am doing" / "So here is what you get" as the hinge line. CTA is either:
   - **Reply keyword CTA**: "Reply to this email with 'KEYWORD' and I will send you the link." (preferred — builds list warmth, lets Reyhan respond personally)
   - **Link CTA**: single bold link at the end

7. **PS + sign-off** — PS adds authority proof (e.g. "We are building this for 47 recruitment agencies inside RecruiterGTM"). Sign-off is casual and short: "Keep crushing!" / "Hope we get a sunny week" / "Speak soon". Then `Reyhan` on its own line.

---

## Voice Rules (Hard)

### Tone
- Smart practitioner talking to peers, not a consultant pitching down.
- British / neutral English. Use "summarise" not "summarize", "optimise" not "optimize", "agencies" and "founders" not "businesses."
- Dry humour early. The F1 / Tesco line, the "Terms and Conditions pop-up" line, the "Ferrari in your garage" line. Every newsletter should have one.

### Sentence rhythm
- First 3 lines of the body: one sentence per line. Punchy.
- Inside numbered list items: flowing short paragraphs, not bullet spam.
- Break walls of text with white space. Never a paragraph longer than 5 lines.

### Numbers
- Always contextualise a number. "600 lawyers in 8 minutes for a legal recruiter, around 75 profiles a minute." Never a naked "600 candidates."
- Reference real tools by name — Apollo, Clay, Apify, n8n, Exa, Lemlist, Skool, Claude Code. It signals you actually use them.

### What to avoid
- Em dashes. Zero or max one per newsletter. Use "." or " - " (hyphen with spaces) instead.
- Headings like `### Section`. This format uses bold-line numbers and one-line section cues, not markdown headers.
- Corporate speak: "leverage," "synergies," "unlock potential," "ecosystem" (unless quoting someone).
- AI slop: "what actually matters," "[X] is real" as a standalone, "the future of [industry]."
- Generic CTAs like "Let me know your thoughts." Always an action verb + keyword or link.
- Promising "booked calls." Always say "value-based conversations" or "conversations with decision makers."
- Emojis in the body. The content template doesn't use them. (Numbered emojis like 1️⃣ are fine in LinkedIn posts but NOT in the newsletter.)

### What to keep
- Specifics over abstractions. Named clients (when permitted), named tools, named stats.
- The PS — always present, always authority proof or community count.
- Casual sign-off. Never "Best regards."

---

## Length Target
- **400–500 words total body** (excluding subject and sign-off).
- If it's over 550, cut a use case or trim the setup paragraph.

---

## Cadence and Send Window
- **Target day:** Wednesday, 1 PM EST (same as April 9 Newsletter 3).
- **Cadence:** Weekly.
- **List source:** beehiiv, sent from `recruitergtm@mail.beehiiv.com`.

---

## Output Template

```
Subject: [Topic] - [Hook]

[Stat line.]
[Contrast line.]
[Analogy line.]

[Setup paragraph — 2-4 sentences about the context.]

[Transition line — e.g. "Here is what we covered" / "4 use cases stuck" / "Here are the three pillars."]

1. [Title] - [benefit line]
[Explanation paragraph with one concrete number or proof point.]

2. [Title] - [benefit line]
[Explanation paragraph with one concrete number or proof point.]

3. [Title] - [benefit line]
[Explanation paragraph with one concrete number or proof point.]

4. [Title] - [benefit line]
[Explanation paragraph with one concrete number or proof point.]

Why this matters now
[One paragraph with a market stat and a consequence.]

So here is what I am giving away
[Offer paragraph. Generous framing. Concrete value.]

Reply to this email with "[KEYWORD]" and I will [what happens next].

Ps: [Authority proof or community count.]

[Casual sign-off],
Reyhan
```

---

## Pre-Send Checklist
Before handing the draft off:
- [ ] Subject is under 60 characters and uses the hyphen-space pattern
- [ ] Opener is 3 lines (stat + contrast + analogy)
- [ ] Numbered list has 3-5 items, each with a specific number
- [ ] Every number has context (client, niche, per-minute rate, total count)
- [ ] Zero or one em dash total
- [ ] No markdown headers in the body (## / ###)
- [ ] No emojis in the body
- [ ] CTA is reply-keyword or single bold link — never both
- [ ] PS is present
- [ ] Sign-off is casual
- [ ] Word count 400-500
- [ ] Mentions a real tool by name at least once
- [ ] Mentions RecruiterGTM member count or a named client as proof

---

## Voice DNA from the Lucky 100th rewrite (2026-09-28)

Reyhan rewrote a 6th-round draft himself. The full draft-to-final diff is known, which makes this
the highest-signal voice data in the archive. Apply these to every offer send.

- **V1. "We" for what the company did, "I" for what Reyhan did.** Draft over-used "I". His final:
  *we* are giving, *we've* deployed, *we're* giving our flagship package, *we* announce the winner.
  "I" survives only where it is personally his: "**I** started this community", "a roadmap call with **me**".
- **V2. Proof runs INLINE in the opening paragraph, not as a stacked list.** The draft had four
  numbers on four lines. He merged them into one flowing sentence: "Since launching in January this
  year, we've successfully deployed 85 Claude Ops Managers, 50+ OutboundOS Engines and 8 custom
  built mini-SaaS products." Save the stacked list for deliverables, not credentials.
- **V3. The big number is a standalone body headline, not a subject line.** He pulled $6,890 out of
  the subject and made it its own line: `$6,890 of work, for absolutely FREE`. **Emphasis is ALL
  CAPS, never bold** (consistent with email-writer H6).
- **V4. Cut the problem/empathy paragraph from a deliverable description.** The draft opened pillar 2
  on the reader's pain ("BD is the first thing that slips when you get busy"). He deleted it and went
  straight to what they get. In an offer send the reader has already bought into the problem;
  the pillar's job is scope. Keep situation-first framing for cold outreach, not for a prize list.
- **V5. Verification IS a selling point — expressed as what is guaranteed, never as our method.**
  He rejected "checked by its website domain instead of a name search" (our internal SOP) but wrote
  "**ranked into tiers and triple verified for industry description, location and decision makers**".
  Describe the quality the buyer receives, not the technique we use to get there.
- **V6. Every perk carries a number.** "discounts on offshore hires" → "**50%** placement discount".
  "member pricing on the mastermind" → "**20%** event discount on the next Lisbon Mastermind".
  Never a vague perk in a value stack.
- **V7. Name things formally at the CTA.** "the AI-Native Recruiter Bundle Giveaway", "the Skool
  Community", "our flagship done-for-you package". The ask is where the proper noun goes.
- **V8. The PS is NOT mandatory.** The pre-send checklist says "PS always present"; he cut it here
  and the send is stronger for it. An offer send that already closes on a referral hook does not
  need a PS re-stating scarcity. Treat the PS as default-on, not locked.
- **V9. He cuts self-deprecating friction lines.** Deleted: "I am running these calls myself and the
  pool is small", "you will have lost fifteen minutes", the stated call length. Do not pre-apologise
  for the ask or price the reader's time.
- **V10. Headings are plain questions.** "Why am I giving this away?" → "**So why are we giving this
  for free?**" and "How to enter" → "**How to Enter?**". Conversational, question-marked.
- **V11. Count the room they are joining, not the room today.** "95 agency owners" → "a share of
  **99** other agency owners" (the winner is the 100th).
- **V12. Both sides of the marketplace.** "When a hiring manager asks ChatGPT" → "When a hiring
  manager **or candidate** asks ChatGPT".
- **V13. He cut the case-study/filming paragraph entirely.** He asked for it in an earlier round,
  then removed it from the send. Ask before reinstating a "we document the build" trade in copy.

**Subject line:** he chose `The Lucky 100th` (15 chars, named-thing angle) over the higher-scoring
`$6,890 of build work, free`. See `subject-lines` rule G.

---

## Voice DNA from the Free Systems Audit send (2026-12-06)

Seven rounds of Reyhan's own corrections on the "5 free Systems Audits" draft. Apply to every send.

- **W1. Never frame Reyhan as a signal-based outreach guru.** He rejected an opener built on "who to
  email / when a company is about to hire / what makes the hiring manager reply". Outbound and signals
  are ONE layer. The frame is the whole AI-powered system across fulfilment, BD and daily operations,
  with the founder as the human in the loop.
- **W2. "Layers" must be named with operator specifics, or he calls it lame.** "Claude does the heavy
  lifting, you decide what goes out" was rejected as not sounding like he knows his craft. Name the
  real layers: domains, inboxes and IP addresses (deliverability); the fact a delivered email still
  owes you no reply and email is the most saturated channel; cracking LinkedIn safely; safe MCP
  connections; the client's own data layer; custom internal products for niche problems; pushing
  systems and AI into every part of the business.
- **W3. Talk TO the reader, in second person, not about a system.** A tidy "It starts with X. Then Y.
  Then Z." list of layers was rejected as "doesn't sound like I am talking to them". Write it the way
  he says it out loud: "Take email as one example. You need...", "That's not how this works",
  "it just doesn't work like that".
- **W4. He is direct about competitors, and wants it kept direct.** Sanctioned lines: most competitors
  are pretending to productise this into one box; they sell a one-size-fits-all system to a
  relationship industry; "I'm certain none of them" does all 6. Do not soften into "some vendors".
- **W5. The second-brain position.** Dumping old notes and a bit of bio into Claude is NOT a second
  brain. A second brain understands the business and acts as the founder's right-hand AI assistant.
  Use this contrast whenever the Claude Ops Manager is described.
- **W6. Competitor contrast = a buyer's checklist.** Reuse the "Six Reasons Agencies Build With Us"
  from the latest proposals, reworded as "whoever you work with, make sure they do these 6 things"
  (✔️ list), then "We do all 6, and that's why all 12 done-for-you slots are booked".
- **W7. A free offer needs its own "Why am I doing this for free?" section.** His reasons: the only
  ask is feedback; new exec-search problems make us better at our craft; he does not always need to
  charge for diagnosing and proposing. Pair with "I won't sell you anything on the call" and a
  roadmap they can act on themselves or with whichever vendor they use.
- **W8. Capacity is stated as gratitude plus a consequence**, never as hype scarcity: slots booked,
  "which I'm very thankful for", so no new clients this month, so the free consultative offer instead
  of a discount.
- **W9. He accepts a long send when every part is his own point.** This one ran ~950 words against
  the 400-500 target. Flag the length once, then stop; do not cut content he dictated.
- **W10. Check seasonal references against the send date** (Black Friday had passed: "have spent the
  last few weeks running Black Friday and holiday deals", not "are running").
- **W11. Do not leave a promised topic uncovered.** If the offer line promises BD, sourcing, AI and
  offshore hiring, each must appear somewhere in the numbered sections.

---

## Reference Archive

**Locked rule (2026-07-21): every sent newsletter gets archived in full, same day.** The beehiiv MCP (official, `https://mcp.beehiiv.com/mcp`, connected 2026-08-31) can create/edit DRAFTS but cannot publish or send (that stays in the beehiiv app), and it does NOT store our finalized-copy archive — so the archive only exists if we write it. **Final step of a finalized send: push the copy into beehiiv as a DRAFT via the `mcp__beehiiv__*` tools** (confirm the exact create-draft tool on first use), then Reyhan reviews + sends in-app. Never publish/send from Claude.

**Locked rule (2026-08-31, segment renamed 2026-10-26): every newsletter send EXCLUDES the "Community + Clients" segment in beehiiv (formerly "Newsletter Exclude"). The SAME segment is the INCLUDE audience of the Saturday community roundup (`community-roundup` skill) — one segment, two uses, never a second segment on the same field.** Neither current retainer/pilot **clients** NOR active **community (Skool) members** should receive Reyhan's newsletter — it targets non-paying leads/prospects only. Mechanism: excluded subscribers carry `newsletter_status = excluded` (custom field / tag) in beehiiv; a saved segment "Community + Clients" matches it; on the Audience step of every send, toggle "Include and exclude segments" and EXCLUDE "Community + Clients" (beehiiv allows up to 5 include/exclude segments). Source of truth = Pulse `list_retainers` + `list_community_members` (+ Attio closed-won), merged by `projects/newsletter-ops/build_exclusion_list.py` → `projects/newsletter-ops/beehiiv-newsletter-exclusion-list.csv` (87 unique emails as of 2026-08-31). **Re-run the builder and re-import whenever a new client OR member onboards.** Consequence to remember: mastermind attendees are members too, so a mastermind recap send reaches prospects, not attendees (attendees get it via LinkedIn + the community) — this is intended. When Reyhan confirms a send went out (or a draft is finalized for sending), save the FULL body + metadata (sent date, subject, topic, CTA, sign-off, notable mechanics) as `memory/wiki/references/reference_newsletter_<slug>.md`, add it to the list below, index it in `memory/wiki/index.md`, and log it in `memory/wiki/log.md`. If a newsletter was written in a session but never archived, that is a bug — the archive is the ground truth this skill drafts from.

Past newsletters stored in `memory/wiki/references/`:
- `reference_newsletter_march_10_2026.md` — "OutboundOS - The Lead Gen Engine for Recruiters"
- `reference_newsletter_april_9_2026.md` — "Claude Cowork for Recruiters - Where to Start?"
- `reference_newsletter_claude_ops_dfy.md` — "Claude Code Ops Manager. Done for you. Free." (the $1,497 offer-stack send: ✔️ inclusion list, $5k anchor, deadline mechanics)
- `reference_newsletter_mastermind_2026.md` — "My 2026 Manifestation" (Lisbon Mastermind: category-contrast opener, DFY deliverables, scarcity PS)
- `reference_newsletter_mastermind_wrapup_2026.md` — "We Made It Happen - The First Mastermind" (post-event recap: manifestation-callback opener reused verbatim from the Aug 29 LinkedIn wrap-up, April-poll origin, 2 real deliverables only — Claude Ops Manager as a "second brain" + ContentOS for authority — 12-hour sprint, "systems were only half of it" human beat, no price, first-dibs reply CTA)
- `reference_newsletter_lucky_100th.md` — "The Lucky 100th" (2026-09-28 giveaway send; the ONLY entry with a full known draft-to-final diff — read it before any offer send)
- `reference_newsletter_reoffer_july_2026.md` — "20th July - ReOffer" (last-chance $1,497 send: list-only structure, two-layer inclusion stack, DIY/DWY/DFY separation as the honest deadline reason, April-send callback PS)

**Finalized newsletters live in the "Newsletter Emails" Google Doc** (Drive id `1XledtJe73dzKoiDzD0tsxYyb5UhxxKJL1vhFi5QsEuk`), newest section at the bottom. ALWAYS read its latest section before drafting or repurposing any newsletter — then archive per the locked rule above.

Always read at least one of these before drafting, to anchor the voice.

### Rule correction from the real sends (2026-07-19)
The "no emojis in the body" rule is WRONG against the archive: the Claude Ops DFY send uses 1️⃣2️⃣ numbered emojis and a ✔️ inclusion list. Corrected rule: **no decorative emojis, but 1️⃣2️⃣3️⃣ for numbered feature lists and ✔️ for inclusion stacks are house style in offer-driven sends.** The real sends are ground truth over this file when they conflict.
