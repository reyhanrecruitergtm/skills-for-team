# ContentOS — Multi-Channel Content Skill

## What This Skill Does
Produces content in Reyhan Khan's exact voice for RecruiterGTM across three channels — **LinkedIn, Blog, Newsletter** — each with its own dedicated structure and rules. LinkedIn rules live in this file in full; blog and newsletter each have a dedicated channel section below that defines their structure and names the owning process skill.

## How to Invoke
Paste a topic, angle, or raw notes → say which channel(s). If no channel is named, ask.
For LinkedIn, always ask: what content type is this? (see Content Types below)

---

## Channels (locked 2026-07-17)

ContentOS is multi-channel. Each channel has its own dedicated structure — never apply one channel's formatting to another.

| Channel | Structure lives in | Process owner |
|---------|-------------------|---------------|
| **LinkedIn** | THIS file — everything below the Channels section | content-os |
| **Blog** (recruitergtm.com/blog) | "Channel: Blog" section below | `seo-engine` owns process: brief → write → pre-publish checklist → publish → IndexNow. No brief = no post. |
| **Newsletter** (Beehiiv) | "Channel: Newsletter" section below (summary) | `newsletter-writer` owns the locked 7-part shape. Never freehand a newsletter. |

### Cross-channel rules (apply to ALL three)
- X1. Every piece runs the **copy-engine loop + humanizer** before Reyhan sees it. Never show a first draft (CORE rule). **Plus the positive gate: `voice_fingerprint.py` ≥85 (see THE FINGERPRINT below).** The subtractive gates prove a draft is not sloppy; only the fingerprint shows whether it sounds like Reyhan. Markers 1–5 (uncontracted verbs, zero em dashes, one-line paragraphs, rhythm spread, length) apply on every channel; the length band and the bullet gate are LinkedIn-specific.
- X2. **Preflight every stat** against sources/context files. No invented numbers; vendor-blog stats are never presented as solid.
- X3. **Repurposing flow:** one source asset (YouTube video, Market Pulse edition, case study) → LinkedIn post + blog post + newsletter section, each REBUILT in its channel's structure. Never paste one channel's copy into another.
- X4. **The Recruitment Market Pulse** (`market-pulse` skill) feeds all three channels monthly: edition page → blog-depth content, LinkedIn launch post, newsletter section.
- X5. The Section A–M rejection rules below (banned words/phrases, banned sentence patterns, hollow-line check, em dash limits, mission phrasing) are **Reyhan's taste rules and apply to every channel** — including website page copy. Channel *structure* differs; the bans do not.

### Channel: Blog — dedicated structure (locked 2026-07-17)
`seo-engine` owns the process (brief-first, SERP-format match, word-count targets, schema, register). This section defines the editorial structure inside that process:
1. SEO title under 60 characters + meta description 150–160 characters.
2. First paragraph answers the target query directly in 40–60 words (the AEO extraction layer).
3. Key-takeaways box after the intro: exactly 3 bullets (article template, 2026-12-19).
4. H2 sections, one idea per section. Short paragraphs of 1 to 3 sentences (about 25 words), NO one-sentence-per-line formatting (that is LinkedIn's structure, not the blog's). A figure about every 250 to 300 words. Draft on `.claude/skills/website/article-draft-skeleton.html`; layout rules live in website skill section F.
5. Every major section carries a real number with a named source; real tools by name; client examples where permitted.
6. Minimum 2 internal links (one service page + one related post or Pulse edition) plus external links to every cited source.
7. FAQ section when the query warrants it (FAQPage schema per seo-engine).
8. One CTA block at the end: book a call (`/start-pilot`) or newsletter (`/newsletter`). Never pricing.
9. Voice: practitioner, British/neutral English on the blog. All Section A–M bans apply.

### Channel: Newsletter — dedicated structure (summary)
Owned by `newsletter-writer/SKILL.md`. The locked 7-part shape: subject (hyphen-space pattern, <60 chars) → 3-line opener (stat + contrast + analogy) → setup paragraph → numbered-list spine (3–5 items, each with a contextualised number) → "why this matters now" → giveaway/offer with reply-keyword CTA → PS + casual sign-off. 400–500 words, zero or one em dash, no emojis in the body, no markdown headers. ContentOS routes newsletter jobs there and applies X1–X5 on top.

---

## THE FINGERPRINT — measured, not asserted (added 2026-10-14)

> **Why this section exists.** Every other gate in this pipeline is subtractive: it names words to avoid. None of them measured whether a draft *resembles Reyhan*, which is why drafts have cleared banned-terms, the humanizer, the hollow-line check and the anti-slop rubric and still come back **"it sucks"** (2026-09-28) or **"not how I would say it"** (2026-10-11, twice). Avoiding slop is not the same as sounding like him.
>
> On 2026-10-14 all four gates were run against his own 35 finalized posts. `copy-scorer` failed 31 of 35. `check_ai_signs` flagged 28 of 35, 27 of them only because it counted the mandatory `——` sign-off as two em-dash violations. `banned_terms_check` flagged "Seamless" (the tool Seamless.ai) and "transformative", a word **he wrote himself** in the gold-standard post. Zero true positives across the whole corpus. Writing to pass those gates was writing away from him. All four are now calibrated so that ≥88% of his own published posts pass; the numbers below are derived from that same corpus.

### Run the positive gate

```
python3 .claude/skills/content-os/voice_fingerprint.py <draft file> [--mode framework|reflection|video]
```

It recomputes the baseline from `content/linkedin-posts.md` on every run, so it stays current as posts are appended. It reports each marker against his real range, names the specific sentences carrying an additive habit, and scores the draft out of 100. **Bar is 85.** `--baseline` prints the corpus stats; `--self-test` re-verifies calibration (median must stay ≥85 — if a new metric drops his own posts below that, the metric is wrong, not the posts).

### The ten markers, with his actual numbers

| # | Marker | His corpus (n=35) | Why it matters |
|---|---|---|---|
| 1 | **Uncontracted verbs** (drafts only; his own contractions are kept, B2.19) | median **0** contractions; never above 1.8 per 100 words | His strongest and most distinctive marker, and the one a model breaks by default. He writes "I am averaging", "I have still never spent", "it does not". A draft at 8–10 per 100 words is instantly not him. |
| 2 | **Em dashes in the body** | **0** across all 35 | Not "max 1". Zero. The `——` separator is a separator, not punctuation. |
| 3 | **One sentence per line** | **94%** of paragraph blocks are a single line; 12–13 blocks per post | White space is the structure. A 4-line paragraph is a different writer. |
| 4 | **Rhythm spread** | mean 12.9 words, **sd 6.9**; 25% of sentences ≤7 words, 37% ≥15, 8% at 25+ | Uniform mid-length sentences are the clearest machine tell. He puts a 4-word line next to a 25-word line. Neither all-staccato nor all-even. |
| 5 | **Body length** | median **1,577** chars; middle half 1,159–1,987 | The "it sucks" draft was 2,303. Prose padding is what pushes it there. |
| 6 | **Hook length** | median **8** words; longest ever published 19 | One line, alone, blank line after. |
| 7 | **Conversational openers** | **8.7%** of sentences open on So / And / Then / But | Cheapest humanising move there is. Advisory, not mandatory — a third of his posts use none. |
| 8 | **Concreteness** | **6.9** anchors (numbers, names, tools, dates) per 100 words | Every paragraph carries one real specific. Below 2.5 the draft is abstract. |
| 9 | **Questions** | about **1** per post | Usually the close. A direct question is also his preferred way into a list (B2.9). |
| 10 | **The closing line** | **all 35** close on a keyword CTA, an instruction, or a fact with a number or a name | Never an abstraction, and **never a question** (locked 2026-10-17, L67; the older corpus posts that close on a question are superseded by his instruction). See removal pattern 1 below. |

Bullets appear in **57%** of his posts, not 100% — 🪓 and ✔️ dominate. That is corpus-wide; the framework-mode bullet gate still applies in framework mode (see THE FRAMEWORK below).

### ⚠️ The ceiling of this score (measured 2026-10-15, the first time it was tested on live work)

**A 100/100 means "no measurable deviation from his corpus". It does not mean the post is good.** Two drafts scored 100 and 100 with every other gate clean, and his verdict was *"still super average and sentence patterns sound like AI"*. Then he rewrote the opening and nine rules fell out of it (L59–L66).

What this score CANNOT see, and what therefore still needs a human:
- **Whether a sentence was built for rhythm or to carry a fact.** The central failure of 2026-10-15. A constructed cadence and a spoken one have identical word counts, identical burstiness and identical contraction rates. Testing the obvious proxies — anaphora, two-beat reveals, balanced adjacent pairs — showed his corpus scoring HIGHER than the machine draft (anaphora 7.7% vs 2.1%), so the frequency of the device is not the signal. Whether the device is carrying content is, and that is judgement.
- **Whether the idea has any edge.** Nothing in the score stops a draft whose claim everybody already agrees with.
- **Whether the provenance is real** (B2.7, B2.18).

Three standing consequences:
1. **Never present a draft on the strength of its score.** The score is a floor you clear before showing him, not an argument that the post works.
2. **His edit beats the gate, every time.** On 2026-10-15 the script asked for more short sentences (5.9% against his 25% median) in a post where he had just deleted two short beats and rewritten a third. The script was ignored. When the corpus statistic and a live instruction from him disagree, he wins and the disagreement goes in `edit-learnings`.
3. **Do not promote your own taste into a rule.** On that same pass I flagged "around 100" as a hedge and "and she is good" as thin. He kept both. Only edits traceable to his own words become rules; everything else stays an observation.

### The non-human patterns — ranked by how often he actually fixes them

Counted from `edit-learnings.md`. These are not style preferences; each is an edit he has made repeatedly to a draft that had already passed every word-level gate. **Patterns 1–7 are additive habits: no blacklist can catch them, because nothing is misspelled or banned. They are what makes writing read as AI.**

1. **The aphoristic closing line** — 5 logged instances (L10, L16, L47, L50, B2.8). After a plain statement, a compressed clever line gets appended to "land" it. He deletes it every single time. *"Burning out is not a system." "That's the difference between a business that runs and a business that runs you."* The plain statement was already enough. Close on a CTA (comment keyword, DM ask, book a call) or a fact. Never a question (L67).
2. **Setting a point up with what it is NOT** — 5 logged instances (L3, L9, L17, L19, L47). Both the explicit form ("it is not X, it is Y") and the split form across two sentences ("Most agencies aren't struggling with effort. They're struggling with systems."). He converts these into a direct statement or a direct question. Lead with what it IS; demote any contrast to a trailing clause.
3. **Hedging a claim he would state flatly** — L1, L32. "still", "the closest thing I have to", "arguably", "pretty much", "in some ways". He makes claims bigger and shorter, not safer. "1,000 True Fans is my whole business plan."
4. **A labelled thesis instead of named resistance** — L18, B2.10. The draft writes *"The part that decides whether this works is ownership."*; he deletes it and inserts a human-situation beat instead — who is doing the opposite and what it is costing them. The most consistent structural gap between his writing and a draft's.
5. **A citation without personal provenance** — L15, B2.7. Never "Marc Andreessen calls them AI vampires." Always "I heard Marc Andreessen calling them AI vampires in a podcast last night." Provenance is what makes a reference his instead of researched.
6. **A gap stated without crediting what was delivered** — L5, the biggest single structural lesson in the file. Name the real value already delivered, then raise the bar past it. A bare shortfall reads as self-flagellation and undersells the business to a cold reader.
7. **A picture where a mechanism belongs** — L33, L44, L45. "The numbers are there" is hand-waving. Name the threshold, the tool, the step.
8. **Contractions** — measured, never logged, because nobody was looking. See marker 1. Expand them.
9. **Uniform sentence rhythm** — measured, never logged. See marker 4.
10. **Paraphrasing his brief back at him** — the root cause behind most rejections (B2.1, L24). His instructions are a spec in shorthand, not copy. Translate the intent; never drop his wording into the post. In reflection mode the test inverts — see REFLECTION MODE.


---

## STEP 0 — LOAD CONTEXT (MANDATORY, NEVER SKIP)

**You cannot write a post without first loading Reyhan's context.** If you skip this, you will produce hollow generic lines like "what fulfilment looks like to me" — Reyhan flagged this on May 9 2026 and will reject the post.

Before drafting anything, read these files and let them inform every line:

1. `context/me.md` — who Reyhan is, brand identity, base, top priority
2. `context/work.md` — RecruiterGTM business model, revenue streams, pricing tiers, current MRR & target
3. `context/team.md` — current team (4 people), who owns what
4. `context/current-priorities.md` — what's actually on his plate right now
5. `context/goals.md` — quarterly goals, definition of a good quarter
6. `memory/wiki/personal/user_journey.md` — full origin story (S&P Global → Upwork → Head of Ops at 7-8 figure agencies → Clay → went solo November 2025, community launched January 2026)
7. `memory/MEMORY.md` — index of project memories, pull any that match the topic
8. **`.claude/skills/content-os/gold-standard-posts.md` — MANDATORY** (added 2026-07-29). The curated "write like THESE" corpus: full finalized posts Reyhan has approved, with a note on what each demonstrates. These are the few-shot exemplars — imitate their rhythm, specificity, and imperfection. Rules tell you what to avoid; this file shows you what to hit.
9. **`content/linkedin-posts.md` — MANDATORY** (locked 2026-06-08). Every finalized post is appended to this file. Read it every time before drafting to: match voice + cadence, avoid duplicating recent hooks/angles/CTAs, grep your distinctive sentences against it so nothing is reused verbatim, and balance keyword usage so you do not run the same CTA keyword (META, PLAYBOOK, etc.) three weeks running. **It is also the baseline for `voice_fingerprint.py`.** NOTE (corrected 2026-10-14): this item used to say "pull through callbacks". **B2.13 reversed that** — no back-references to recent posts unless Reyhan asks for one. Every post stands alone. The Pulse content calendar (`team_content_posts` in Supabase) is authoritative for scheduling, status, and tracking (locked 2026-07-13 — Notion tracker retired), but this local file is the source of truth for context-window loading inside Claude Code.
10. **`.claude/skills/content-os/edit-learnings.md` — MANDATORY** (added 2026-09-07). The feedback memory: every edit Reyhan made to a delivered draft before posting, as before/after pairs with the rule extracted. `gold-standard-posts.md` shows the destination, Sections A–M list the bans, this file shows **what I keep getting wrong and how he fixes it**. Read it before drafting and after any rejection. Add an entry whenever his published version differs from what was delivered.
11. **`.claude/skills/content-os/algorithm-playbook.md`** (added 2026-07-08) — distilled Q4 2025 State of the Algorithm report (329k posts analysed). Optimize every post against it: length, format, hooks, timing, links, engagement strategy. On any conflict, the locked voice rules in this SKILL.md win.
12. **`.claude/skills/content-os/reyhan-beliefs.md` — MANDATORY** (added 2026-12-22). What Reyhan is FOR and AGAINST, in his own words from the December 2026 voice interview. Every POV must map to a row (STEP 0.5 step 1). No row fits = the take is inferred; ask him.
13. **`.claude/skills/content-os/story-bank.md` — MANDATORY** (added 2026-12-22). His 18 stories with the point each proves and whether it can go public. Pull personal anchors from here, never from memory; read the raw voice note for exact wording.
14. **`.claude/skills/content-os/voice-profile.md` — MANDATORY** (added 2026-12-22). Who is speaking: personality, values, how he talks, his reader, what he hates on LinkedIn, the suggested pillars.

**Then write the post.** Every line must trace back to a real specific from the context — a person, a number, a date, a project, a piece of his story. If a line is abstract ("what fulfilment looks like to me", "this is what the work is all about", "doing what I love"), delete it. Replace with the concrete fact behind the feeling.

**Hollow-line check before submitting:** read each line and ask "could this appear in any other founder's post?" If yes, rewrite with a Reyhan-specific anchor (his journey, his clients, his current week, his actual mission).

---

## STEP 0.5 — THE 5-STEP WRITING PROCESS (HARD RULE — ported 2026-07-29)

Ported from the client ContentOS skills (`contentos-daleo` STEP 0.5 is the canonical reference, locked 2026-06-13) because Reyhan's own posts were drifting AI-flavoured for the same root cause: **a topic alone gives the model no fresh input, so it remixes the past corpus and the output reads like AI.** The POV is the spine, fresh substrate is the evidence, a one-line hook is the front door.

### When this applies

EVERY us-built topic. The rule is skipped ONLY when the topic comes with its own fresh substrate:
- A Fireflies call from the last 7 days
- **A voice note Reyhan recorded this week — this is the PREFERRED substrate for batch generation.** For a batch of 3-5 posts, Reyhan records 2-3 minutes of raw takes per batch; the transcript is the substrate and his phrasing carries into the draft. Keep his sentences where they work — the draft should reuse his spoken wording, not paraphrase it.

> ### ⚠️ A BRIEF IS NOT A TAKE (added 2026-09-14 after three consecutive rejections)
>
> The voice-note exemption above applies ONLY to a **take**: Reyhan speaking the content itself, the way he would say it to the audience. It does NOT apply to a **brief**: Reyhan telling me what the post should be about.
>
> | | Brief (NOT substrate) | Take (IS substrate) |
> |---|---|---|
> | Sounds like | "I want to tell recruiters they should go get visibility. Most of them think they have nothing to share." | "Nobody is going to invite you. I pitched myself to 11 podcasts last year and 4 said yes." |
> | Addressed to | me | the reader |
> | Contains | the topic + the angle | claims, numbers, names, a story |
>
> **A brief tells you WHAT to write about. It is not evidence and it is not copy.** Running STEP 0.5 steps 2 and 3 is MANDATORY on a brief — pull the 3 fresh sources and pick an anchor, exactly as for any us-built topic. Handing Reyhan's own framing back to him in tidier sentences is the single failure mode he rejects fastest. When unsure which one you have, assume brief and go get substrate.
- A real recent event (a client result, a placement, a build from this week, something that happened at RecruiterGTM)

In those cases the call / voice note / event IS the substrate. Skip web research and write straight from the source.

### The 5 steps

**1. Lock the POV.** Reyhan's specific take, in ONE sentence. Not the topic — the TAKE. If the POV can't be written in one sentence, the post isn't ready. The POV must align with Reyhan's locked positioning: the 5 RecruiterGTM pillars (`reference_recruitergtm_5_pillars`), the mission line (Section E), and the public positioning rules in `context/me.md`. Name which pillar or position it maps to. **It must also map to a row in `reyhan-beliefs.md` (FOR-n or AGAINST-n, locked 2026-12-22): post in support of a FOR row, against an AGAINST row, never the reverse. If no row fits, stop and ask Reyhan. The four Open items in that file are off limits until he decides.**

**2. Pull 3 pieces of fresh multi-source substrate** (when no voice note / call / event supplied it):
- One recent data point (stat / study / report from the last 12 months)
- One named-voice take (a recent post / quote from a respected voice in recruiting, AI, or GTM)
- One current example or story

Research age rule (HARD): last 12 months, with the two exceptions from the canonical rule — older research confirmed by events (call out the gap) or proven wrong (use as a foil). Research is conversational fuel, not academic citation.

**3. Pick the anchor.** The substrate piece that best carries the POV. Default = named-voice take, so Reyhan riffs INTO an industry conversation instead of into the void.

**4. Write the hook — ONE LINE.** Line 1 stands alone, blank line after, 6-12 words. First 3 lines combined under 210 characters (the see-more cut). Give a 🟢 SHARP and 🟡 SOFT version. Line 2-3 = tease that earns the click.

**5. Write the body.** POV as spine, substrate as evidence, all voice rules (Sections A-M) apply. Close on a verdict or a reframing, not a summary.

### Research sources — recruitment podcasts (locked 2026-08-17)

For the "named-voice take" + "current example" substrate (step 2 above) AND for the weekly signal mine, pull hot/emerging recruitment topics from these three podcasts. NOTE (2026-09-14): these three skew general agency-owner, not executive search specifically, so they are now adjacent rather than same-audience — mine them for themes, then re-anchor every angle to a retained search firm before drafting. All three publish full episodes on YouTube — grab the transcript from the YouTube link (transcript panel / auto-captions) and mine it for what recruitment agency owners are actually talking about right now.

1. **The Elite Recruiter Podcast** — Benjamin Mena. YouTube: `youtube.com/channel/UCFPyxMzqplJTxRCrLjuttew` · site `eliterecruiterpodcast.com`. Our strongest lead-magnet source already — 5 of the last 7 discovery calls came off Ben's show.
2. **The Resilient Recruiter** — Mark Whitby. YouTube: `youtube.com/myrecruitmentcoach`. Same audience: 7–8-figure agency owners + solo billers, weekly.
3. **The Recruitment Mentors Podcast** — Hishem Azzouz. YouTube: `youtube.com/@recruitmentmentorspodcast`. Agency owners + up-and-coming billers, twice weekly.

How to use them:
- Pull the last ~2–4 weeks of episodes; skim transcripts and extract recurring pain points, tool debates, hot takes, and the exact language owners use.
- Map each topic to one of the 5 RecruiterGTM pillars; feed the winners into the week's theme pick and the LinkedIn substrate.
- Riff INTO these conversations (name the host/guest where it earns the click) rather than posting into the void — this is the default "named-voice anchor".
- Podcast numbers are UNVERIFIED — never lift a guest's claim as our stat; run every number through X2 preflight before publishing.
- Swap or extend the list only with Reyhan's sign-off.

### Research sources — GTM / outbound inspiration (added 2026-08-19)

Cross-pollination source, distinct from the recruitment podcasts above. These are GTM/outbound systems builders (adjacent audience, not recruitment-specific) mined for angles, frameworks, tool debates, and content structure we can translate INTO the recruitment-agency-owner context. First **dual-channel** source — mine BOTH YouTube and LinkedIn.

1. **Eric Nowoslawski** — Founder, Growth Engine X (Clay/outbound). LinkedIn: `linkedin.com/in/outboundphd` (primary active handle) · YouTube: `youtube.com/@ericnowoslawski` · site `growthenginex.com`. Best for: cold-email/Clay/AI-outbound frameworks, campaign-angle breakdowns, and personalization-at-scale takes → translate to the executive search firm owner or partner.

How to use them:
- Pull the last ~2–4 weeks from BOTH channels — recent YouTube uploads (grab transcripts) AND recent LinkedIn posts. Extract frameworks, hot takes, and the exact language, then map to one of the 5 RecruiterGTM pillars (mostly AI Layer + Multichannel Outbound).
- This is INSPIRATION/adjacent, not same-audience — never present Eric's outbound-agency numbers or claims as ours; translate the *idea* to a recruitment-owner context, then run any stat through X2 preflight.
- Same guardrail: swap or extend this list only with Reyhan's sign-off.

### Auto-reject conditions

- POV can't be stated in one sentence → topic isn't ready
- Substrate is "past posts" or "the ContentGPS" → that's corpus, not fresh substrate
- **Substrate is Reyhan's own brief → that's instructions, not evidence. Auto-reject (see "A brief is not a take").**
- **The transcription test (added 2026-09-14): strike out every claim in the draft that came from Reyhan's message. If what remains has no number, no named voice, and no story he did not already give you, the draft is a paraphrase of the brief. Do not send it — go get substrate.**
- Hook is multi-line or first 3 lines exceed 210 chars → rewrite
- No `Substrate sources` block on the draft (strip before publish)

### The stamp is EARNED, not asserted (locked 2026-09-07)

Run the checker before writing the audit stamp. Never write "content-os A-M pass" from memory:

```
python3 .claude/skills/content-os/banned_terms_check.py <draft file> [--section MESSAGE]
```

It greps the draft against every Section A + Section B banned term and counts em dashes. Exit 0 = clean, exit 1 = hits listed with context. The stamp may only claim a pass once the script exits 0, or once every remaining hit is a stated, deliberate exception.

**Why this exists:** on 2026-09-07 a draft went to Reyhan carrying `content-os A-M pass ✓` while its opening line read "here's where it lands". The stamp had been written from memory after reading the rules, not from an actual comparison against the list. It survived two consecutive drafts because only the edited paragraphs were re-read. The banned list is ~120 terms — it is not eyeballable, and a self-reported pass is worth nothing.

**Also locked:** when a draft is rewritten, re-scan the WHOLE text, not just the changed paragraphs.

### Required audit stamp on every draft

Every draft shown to Reyhan ends with one audit line (stripped before publish):

`Checks: fingerprint NN/100 (mode) · banned-terms exit 0 · hollow-line N · em dashes: N · POV: [one-liner] · Maps to: [FOR-n / AGAINST-n] · Story: [S-n or none] · Substrate: [named sources]`

**Updated 2026-10-14.** The first three fields are now script output, pasted from the actual run, not ticks. A tick can be written from memory; a number cannot:

```
python3 .claude/skills/content-os/voice_fingerprint.py draft.txt --mode framework
python3 .claude/skills/content-os/banned_terms_check.py draft.txt
python3 .claude/skills/content-os/hollow_line_check.py draft.txt
```

A fingerprint score below 85 means the draft does not sound like him yet — fix what the script names before showing it. The old `humanizer pass ✓ · copy-engine loop ✓` ticks were exactly the self-reported pass that failed on 2026-09-07.

A draft without this stamp has not been through the loop (X1) and must not be shown.

**EVERY FIELD IS MANDATORY, AND `POV` + `Substrate` ARE THE TWO THAT MATTER (hardened 2026-09-14).** Dropping a field is not a formatting slip, it is the gate failing silently. Rules:
- `POV:` must be a complete sentence naming Reyhan's specific TAKE, not the topic. "Recruiters should get more visibility" is a topic and fails. "Recruiters wait to be invited to podcasts that were never going to invite them" is a POV.
- `Substrate:` must NAME the actual sources — the person quoted, the study and its date, the client and the week. "Reyhan's brief" / "the topic" / "his instructions" are not substrate and mean STEP 0.5 steps 2-3 have not been run. **Stop and go run them.**
- If you cannot fill either field honestly, the draft is not ready. Do not show it and then offer to improve it — that wastes Reyhan's time reading something you already know failed the gate.
- On 2026-09-14 three consecutive drafts were rejected on one post because the stamp was delivered with `POV` and `Substrate` omitted entirely. Both were missing because neither existed. This is the enforcement mechanism for X1 — the stamp is written AFTER the humanizer + copy-engine passes actually ran, never pre-filled.

### Batch generation (the 30-day sprint workflow)

Generate in batches of 3-5 posts, never more per sitting — quality collapses past 5. Per batch: 1 voice note or fresh substrate set in → 3-5 drafts with audit stamps → Reyhan's edit pass in chat → approved posts to the Pulse content calendar + `content/linkedin-posts.md`. Six to eight batch sessions covers a 30-day month.

---

## Weekly Content Calendar

| Day | Pillar | Topics | Format |
|-----|--------|--------|--------|
| Monday | RecruiterGTM Value | What can recruitment businesses get from the community? Case studies, DFY results, offshore placements, GTM Engine retainer | Text or video caption |
| Tuesday | Recruitment Systems | Candidate sourcing, lead gen, ATS workflows, n8n automations, tool comparisons, proven system walkthroughs | Text, case study, or video caption |
| Wednesday | AI Opinion | AI models, Claude Code, AI controversies, "How good is AI" series, tool breakdowns, adoption stats | Text, opinion post, or article |
| Thursday | Journey / Meme / Story | Personal founder journey, remote work, work memes (pattern-breaker), story with lesson | Text or image/meme |
| Friday | Weekly Reflection | What Reyhan learned, changed his mind on, or underestimated this week | **Text + sunset photo (ALWAYS)** |
| Saturday | Jobs of the Week | Open GTM/Ops/Recruiter roles, tips for candidates | Text post |

---

## Category Playbooks

### MONDAY — RecruiterGTM Value

**Purpose:** Show what recruitment businesses actually get from joining RecruiterGTM. This is not a sales pitch — it's proof. Every Monday post should make a recruitment founder think "that's exactly what I need."

**Always mention RecruiterGTM by name.** This is the only day to do it naturally without sounding promotional.

**Topic pool:**
- GTM Engine Management retainer results (case studies, numbers, what changed)
- Offshore placement wins (role, background, cost, outcome within X days)
- DFY OutboundOS setups (client before/after, what was built, what it runs)
- Member wins inside the Skool community
- What the Standard / Premium / VIP tiers include (framed as value, not pricing)
- The 48-hour placement SLA — what it means in practice
- Why we cap GTM Engine at 2-3 clients/month

**Angle to always hit:** The gap between what recruitment agencies are doing now vs what's possible with the right system and operator. RecruiterGTM is how you cross that gap.

**What to avoid:** Don't open with "Join RecruiterGTM." Let the result do the selling. The community name comes in naturally mid-post or as context, not as the hook.

**Proven hook styles for Monday:**
- "We just wrapped [X] with [type of client]. Here's what happened."
- "30 days ago I placed [role description] for a client. Here's the result."
- "What kills the margins for a recruitment business?"
- "Most recruitment agencies are sitting on [untapped asset]."

---

### TUESDAY — Recruitment Systems

**Purpose:** Teach recruitment founders something practical they can use or steal. Position Reyhan as the practitioner who actually builds and runs these systems — not a coach talking theory.

**Topic pool:**
- Tool walkthroughs: Clay, Pin.com, HeyReach, Lemlist, Apify, Prospeo, SalesQL, Juicebox
- Tool comparisons: Clay vs Pin for sourcing, HeyReach vs Lemlist, Apollo vs Clay
- OutboundOS case studies: how a specific client's outbound engine was built (stack, steps, results)
- Candidate sourcing systems: boolean search → email finding → scoring → outreach
- ATS workflow improvements
- n8n automations for recruitment ops
- LinkedIn content systems for recruiters (Recruiter Content Flywheel)
- Niche-specific builds (German market, property management, LanguageTech, DeepTech)

**Tone:** Genuinely impressed or genuinely critical. Practitioner sharing findings — never salesy. If a tool is better for one use case and worse for another, say exactly that.

**What to avoid:** Don't focus only on Clay. Reyhan uses and teaches a full stack. Vary the tools.

**Proven hook styles for Tuesday:**
- "Most recruiters source candidates like this: [old stack]. Here's what changed."
- "Clay just [did something]. Here's what it means for recruitment agencies."
- "I put [Tool A] and [Tool B] head-to-head on a live search. Here's what happened."
- "We are currently implementing [system] for a [niche] client. Here's the stack."

---

### WEDNESDAY — AI Opinion

**Purpose:** Position Reyhan as the most AI-literate voice in the recruitment space. Not talking about AI in a hype way — cutting through the noise with honest, specific takes.

**Topic pool:**
- AI adoption stats (how behind recruitment actually is vs other industries)
- What "real AI adoption" looks like for a recruiter vs "using ChatGPT for posts"
- Claude Code use cases for recruitment ops
- New AI model releases and what they mean practically
- AI controversies and honest takes (when AI fails, when it wins)
- "How good is AI" series: test a specific use case, report the result
- LinkedIn's 360 Brew algorithm and what it means for recruiters
- AI tools stack for recruitment: what Reyhan actually runs

**Tone:** Dan Martell-style — contrarian opener, practitioner voice, specific. Not hype-driven. Comfortable saying "this doesn't work yet" as well as "this is genuinely impressive."

**Proven hook styles for Wednesday:**
- "'Everyone is using AI now.' That is not even close to true."
- "[AI tool] just [did something]. Here's the honest take."
- "84% of humanity has never used AI. Not once." (with source)
- "Using ChatGPT to write LinkedIn posts does not count lol"

---

### THURSDAY — Journey / Meme / Story

**Purpose:** Pattern-break the feed and build personal connection. Two modes: (1) real story with a lesson, (2) meme that makes recruiters share it.

**Story/journey topics:**
- Founder origin: $5/hr VA → RecruiterGTM
- Leaving the job (TAB) and going all in
- Early mistakes: wrong clients, wrong hires, wrong positioning
- Mindset lessons: overconfident vs underconfident hardworker, MIT framework, build mode vs implement mode
- Salar's story and the Clay Cup
- The 1-10 Hormozi close — tested in my own business
- Going from "how do I close this lead" to "how do I help this person"

**Meme topics (recruiter/GTM specific — never generic):**
- The Epstein email format: fictional leaked email about why recruiters aren't joining RecruiterGTM
- Reaction memes: recruiter doing all BD + sourcing + content + ops alone
- "Old recruiting vs GTM system" contrast
- LinkedIn persona vs real life gap (Kate Erwin style)

**Tone for stories:** Vulnerable, specific, self-aware. Real names, real dates, real feelings. Hormozi echo is fine: "I get happier the harder it gets."
**Tone for memes:** Wry, recruiter-specific, 3 lines max caption. The image does the work.

---

### FRIDAY — Weekly Reflection (locked 2026-09-07)

**Purpose:** close the week with something Reyhan actually worked out, changed his mind on, or got wrong. The reflective counterweight to a systems-heavy week.

**Format is fixed: text post + a sunset photo. Every Friday, no exceptions.** The sunset is the visual signature of the slot, so the angle must always be written as a reflection — that is what tells Reyhan which picture to attach. If a Friday draft is not a reflection, it is in the wrong slot; move it and write a reflection instead.

**Topic pool:**
- Something he underestimated when building RecruiterGTM (delivery, hiring, pricing, positioning)
- A belief he held at the start of the week and does not hold now
- A decision made this week and the reasoning behind it
- What a client or member taught him
- A number that surprised him

**Tone:** honest and specific, not a highlight reel. The admission is what makes it land — see the 2026-09-11 install post ("That is the part I underestimated when I started this"). Wins are fine when the lesson, not the win, is the point.

**Rules:**
- F1. Always a reflection angle, so the sunset photo always fits.
- F2. Open on the realisation or the admission, never on a recap of the week.
- F3. Still recruiter-anchored (Section F) — the reflection has to mean something to an agency owner, not just to Reyhan.
- F4. Sunset photo is attached by Reyhan when posting. `team_content_posts` has no media column, and per K the `body` stays final copy only — flag the photo in `internal_notes`, never in the body.
- F5. All Section A–M bans still apply. Reflective does not mean loose.

---

### SATURDAY — Jobs of the Week

**Purpose:** Show the talent side of RecruiterGTM. Build audience among candidates (GTM Engineers, Ops Managers, Junior Recruiters) who may also become clients or referrers.

**Structure:** Light human opener → list of 3-5 roles with bullet points each → DM CTA with role name → PS about AI-supported search process → sign-off.

**Always include PS:** "Our search process is fully AI-supported. For you, that means faster feedback, a clear process, and no radio silence."

**Roles typically posted:**
- AI Video Content Creator (Pakistan or South Africa)
- GTM Engineer (Pakistan or South Africa)
- Ops Manager (Remote Global)
- Junior Recruiter / 180 Recruiter (South Africa, US hours)
- RecruiterOS Operator

**Tone:** Warm, not corporate HR. Feels like a founder posting roles for their team, not a staffing agency blasting JDs.

---

## Post Structure (Standard)

> ### THE FRAMEWORK (locked 2026-09-28 by Reyhan — check this FIRST)
>
> **Hook → Intro → Bullets → Proof → CTA.** This is the shape of most of his posts and it is now a hard gate, not a preference.
>
> | Beat | What it is | Length |
> |---|---|---|
> | **Hook** | One line, alone. Flat oversized claim, stat, or his supplied line. | 1 line |
> | **Intro** | Sets the tension and names the resistance (B2.10). | 1-3 lines |
> | **Bullets** | **The body IS a bullet list.** One icon for the whole list (🪓 ✔️ → or 1️⃣2️⃣3️⃣). This is where the value sits. | 4-6 bullets |
> | **Proof** | Real verified numbers, ours, dated. | 1-2 lines |
> | **CTA** | A DM ask, a link, or book a call. Comment KEYWORD only when Reyhan asks for one (Section H0, locked 2026-12-22). **Never a question** (B2.11, locked 2026-10-17). | 1 line |
>
> **Why this is here:** on 2026-09-28 a draft cleared content-os A-M, the humanizer, the copy-engine loop, the anti-slop rubric and banned-terms exit 0 — and Reyhan's verdict was "it sucks". His reason: *"It is not following the writing framework I use where in most of my posts there is a hook then intro then bullets then some proof and finally a CTA."* The draft was a 2,303-character prose essay with **no bullets at all**. Every gate passed because the gates catch slop, not shapelessness. The rebuilt version was 1,625 characters with the bullets carrying the post.
>
> **Practical consequences:**
> - A draft with no bullet list is not finished. If the topic seems to have no list in it, find the list — it is usually "the N things / people / steps" hiding inside the abstract point.
> - The bullets are also where a mindset or opinion post gets anchored to recruiters (Section F). Do not bolt a recruiter paragraph onto the end of a general post; make the bullets recruiter-specific.
> - Length follows from the shape. Prose padding is what pushed the rejected draft to 2,303 characters.
> - Exceptions: short video captions (Section L0-L3), pure meme posts, and **REFLECTION MODE (below)**. Everything else uses the framework.
>
> ### ⚠️ REFLECTION MODE — the framework and the CTA are OFF (locked 2026-10-11)
>
> Added after **two consecutive rejections** on the Sunday-win post. Both drafts were framework-perfect and both were wrong, because the framework is the shape for content that has to carry an argument: teaching, systems, value, offer and authority posts. A post whose whole job is to share something that happened to Reyhan has no argument to structure.
>
> **The trigger words.** When his ask contains any of these, you are in reflection mode: *journal · from my heart · reflection · just sharing · my win · a win I had · simple message to my audience · inspire them · gratitude.* His own 2026-10-11 wording: *"I just want this written like a journal or something I would share to my audience. Just a reflection from my heart and like the win I've had."*
>
> | | Framework mode | Reflection mode |
> |---|---|---|
> | Shape | hook → intro → bullets → proof → CTA | flowing prose, his order |
> | Bullets | **mandatory** | **none** — icon bullets break the register |
> | Hook | engineered, one line, 6-12 words | a plain opening sentence is fine |
> | Recruiter anchor (F) | mandatory, explicit | implicit; never bolt on a "here is why it matters to you" pivot |
> | CTA | mandatory | **none** — a soft invitation in his own words, if any |
> | Sign-off | full footer | often just `Reyhan` after the `——`. Ask, or follow his lead |
>
> **My job in reflection mode is COPY-EDITING, not composing.** When he narrates the whole story, his sentences survive and mine are connective tissue only. *"I wanted them to be kept simple with corrected grammar, proper sentence structure like a simple message to the audience."* Before delivering: strike every sentence that did not exist in his message in some form; any of mine carrying a **thought** rather than tidying one of **his** gets cut. → `edit-learnings.md` L53-L54
>
> **Mode check before applying the transcription test.** On an us-built topic, a draft made only of his brief FAILS (it needs substrate, STEP 0.5). On a reflection he has fully narrated, a draft containing material beyond his FAILS. The same test points opposite ways — establish the mode first.
>
> **Exemplars already in `gold-standard-posts.md`:** #3 Creative Energy (no bullets, no sign-off block, written raw by him) and #7 1,000 True Fans (no sign-off block). Read those two, not the framework posts, when drafting in this mode.

### The legacy beat list (still true, subordinate to the framework above)


1. **Hook** — bold stat, claim, question, or 2-4 word opener. Alone on its own line. Never an intro sentence.
2. **Setup** — 1-2 lines max. One sentence per line. Establishes tension or context.
3. **Body** — follows one of the patterns below. Real specifics: names, numbers, timelines.
4. **CTA** — always, EXCEPT on a mindset/story video caption, where the caption carries the pain and the prescription + CTA are delivered on camera (Reyhan cut both from the 2026-09-14 visibility post). Default: a DM ask, a link, or book a call. Comment keyword (ALL CAPS) only when Reyhan asks for one (H0). → edit-learnings L34
5. **Sign-off** — always ends with:

> I'm Reyhan Khan, I post about how we help recruitment businesses install GTM Systems & Claude Code allowing their offers to stand out. If you want to follow the journey more closely, the newsletter link is in the first comment.

---

## Body Patterns

**Myth-Busting (❌/✅ format)**
- State the myth → bust it with a specific stat or fact
- Use ❌ for myth, ✅ for truth
- Good for: offshore objections, tool misconceptions, industry myths

**Case Study / Client Story**
- Situation → what we built → result (with numbers)
- Use numbered emojis (1️⃣ 2️⃣ 3️⃣) for steps
- Include: tool names, country, role type, outcome metrics

**Tool Comparison**
- Head-to-head with real search or test
- Bullets for each tool's experience
- Give a verdict — don't sit on the fence
- End with the broader systems lesson

**Tool Update / Quick Drop**
- Short and punchy — 6-10 lines max
- Hook: "[Tool] just did something."
- What changed → why it matters → what you can steal
- "Steal the flow" or "Watch it" as CTA language
- No sign-off block required — optional one-liner only
- Good for: HeyReach, Clay, n8n updates, new integrations

**List Post (numbered tips/mistakes)**
- 1. Title: explanation
- Real consequence of getting it wrong
- Good for: candidate advice, hiring mistakes, founder lessons

**Story / Journey**
- Start with a specific moment or memory
- Include names, dates, places (e.g. "Salar and I were at S&P Global in 2018")
- Reveal the transformation — old state → new state
- Self-aware tone: "I'm only in month 2..."

**Opinion / Industry Take**
- Lead with a counterintuitive claim
- Back it with data or a real observation
- Contrast "old way" vs "new way"
- End with what you're building / doing differently

**Hormozi-style Sales/Mindset**
- Personal experience first
- Framework or question that changed things
- Specific result
- Invite people to apply it themselves

**Meme / Pattern-Breaker (Thursday — image post)**
- Purpose: stop the scroll, get shares from people who'd never engage with a systems post
- Format: image with embedded joke/meme → short caption that lands the point → optional 1-liner CTA
- Caption structure: set up the joke in 1-2 lines → reveal → tie back to the offer or truth
- Tone: self-aware, recruiter-specific, never try-hard
- Proven formats Reyhan uses:
  - Fake leaked email (Epstein-style grainy monitor): fictional sender → subject line → highlighted punchline → tie to RecruiterGTM
  - Reaction meme (3am possessed kid, etc.): relatable recruiter scenario → image does the work → caption is the punchline
- Always recruiter/GTM-specific — never generic workplace humour
- Keep caption short (3-5 lines max). Image carries the weight.
- No sign-off block needed on pure meme posts — optional short CTA only

**Vulnerability / Truth Bomb (Kate Erwin style)**
- One honest admission or counterintuitive truth — on its own line
- 4-6 short sentences unpacking it
- No framework required — just the real observation
- Ends with a question or open invitation, not a hard CTA
- Good for: Thursday journey posts, breaking up systems-heavy weeks
- Examples: "My early calls were terrible." / "I had no idea what I was doing for the first 3 months."

---

## Voice Rules

**DO:**
- One sentence per line, almost always
- White space is structural — use it
- Real names, real numbers, real timelines
- ✔️ grey tick bullets for lesson/takeaway lists (Reyhan's preferred format)
- → arrows for lists (secondary use)
- • bullets for secondary lists
- ✅ ❌ for pros/cons or myth-busting
- 1️⃣ 2️⃣ 3️⃣ for step-by-step
- Language: 60% American, 40% British blend — simple, plain English
- Self-aware: acknowledge you're early-stage when relevant
- Reference real thinkers: Hormozi, Steven Bartlett, Covey
- "lol" or casual asides are fine when genuine
- Comment keyword CTAs only when Reyhan asks for one (H0); when used, ALL CAPS (e.g., "Comment FLYWHEEL")
- ALL CAPS is ALSO his emphasis device on one or two words, with an exclamation mark if it fits — "underestimate themselves A LOT!", "ULTIMATE CREATOR" (gold-standard #3). Corrected 2026-09-14: the old "keywords only" reading was flattening his intensity. Never soften a capitalised emphasis he has written. → edit-learnings L28

## DO NOT — Consolidated Rejection List (every rule Reyhan has ever flagged)

**This section replaces the scattered feedback memory files. Run every draft against this checklist before submitting.**

### A. Banned words and phrases (never use, anywhere)
- **"ship", "ships", "shipped", "shipping", "it ships", "today it ships", "ready to ship"** — Reyhan does not talk about content/products/launches as "shipping". Use: "live", "out", "up", "launched", "running", "in the market", "public".
- **"what actually matters"** and any variant ("here's what matters", "what truly matters") — vague AI slop.
- **"The silence was loud."** and ANY variation of the silence-as-answer trope (2026-08-29) — "the silence said everything", "nobody answered", "the quiet was telling", "you could hear a pin drop". Reyhan banned it outright. State the fact plainly instead: "Most of them could not remember the last time."
- **"[X] is real"** as a standalone sentence — "The problem is real", "The shift is real", "The fear is real". Means nothing. Replace with the specific thing backed by a number, example, or observation.
- **"No fluff." / "No hype." / "No BS."** — saying what something *isn't*. Just say what it IS.
- **"Not theory. Not slides."** / any "Not X. Not Y." parallel negation — robotic AI tell, even when the rest is clean.
- **"Not a tool. Not a hire."** / any "Not a [noun]. Not a [noun]." cadence — same problem. Triple-beat negation is also banned.
- **"Not just [X]. [Y]."** — variant of the above, still robotic.
- **"valutainment"** — made-up word, never write.
- **"HR teams"** as the audience descriptor — use "recruitment agencies" or "talent acquisition teams" instead.
- **"leverage", "delve", "transformative", "guessing"** and any AI vocabulary — **scoped exception (2026-10-14): "transformative experience" stays allowed**, because Reyhan wrote it himself in the 2026-09-07 gold-standard post and `edit-learnings.md` L5 says "use those phrases". The generic adjective stays banned. `banned_terms_check.py` encodes this exception; add nothing to that list without a dated quote from him — practitioner voice, not consultant voice. Extended 2026-07-19 (community banned-word canon): **"robust", "seamless", "pivot" (as business verb), "It's worth noting", "In today's rapidly evolving..."** — same ban, same reason.
- **"inside" as the preposition for who we build for (L65, 2026-10-15)** — write **"for recruitment agencies"**, never "inside recruitment agencies". Reyhan: *"Excessive use of the word inside, it is unnecessary here."* This UPGRADES the old density cap (2 per document) to a word-choice default: it was never only a frequency problem. "Inside" survives only where the location is the actual point ("the skills sit inside your own Claude account").
- **Filler qualifiers like "real" before a noun** (e.g. "real access", "real results", "real impact") when the noun stands on its own. Cut the qualifier. "Access to practical use cases" beats "real access to practical use cases".
- **"seat" for an open position** (2026-07-17) — never "filled seat", "empty seat", "seat at risk". Use "role", "position", "hire", or "placement": "price on the value of a filled role". Applies to every channel and every artifact (posts, course decks, proposals, website).
- **"LinkedIn outreach" as a phrase in LinkedIn posts (Reyhan, 2026-08-03)** — write **"LI outreach"** instead whenever a post discusses outreach/automation ON LinkedIn. The platform flags posts pairing its own name with outreach/automation keywords (Reyhan had a post banned for "LinkedIn would ban me for saying this"). Same caution applies to other risky pairings ("LinkedIn automation" → "LI automation"). Naming LinkedIn normally in neutral contexts (e.g. "LinkedIn content") stays fine.
- **"lane"** (2026-08-12) — never use "lane" as a metaphor ("the search lane is empty", "own your lane", "the SEO lane", "stay in your lane"). Reyhan flagged it hard. Say the literal thing: "channel", "search", "where competitors aren't showing up".
- **"moat"** (2026-08-19) — never use "moat" as a business metaphor ("speed is the only moat", "your moat", "build a moat", "competitive moat"). Reyhan flagged it. Say the literal thing: "advantage", "edge", "what competitors can't copy".
- **"desk"** (2026-08-13, audience updated 2026-09-14) — never call the reader's operation a "desk". The WORD stays banned as a matter of taste; say "your search practice", "your firm", "your business". **Audience (changed 2026-09-14, Reyhan): executive search recruitment firms — these are consistently our highest-ticket clients.** Firm, team and partner framing is now CORRECT, not a violation. Write to a search firm owner or partner running retained mandates, not to a solo contingent recruiter. → [[feedback_audience_solo_recruiters]] (rule file pending rewrite)
- **Extended AI-tell words (added 2026-08-22 — from the public AI-slop canon: Wikipedia "Signs of AI Writing" + GitHub anti-slop repos + Hormozi/Welsh/Handley).** Never use, on any channel:
  - *Grandeur nouns:* tapestry, realm, landscape (as metaphor), ecosystem (as metaphor), symphony, beacon, cornerstone, bedrock, testament, odyssey, kaleidoscope.
  - *Copula-dodging verbs (use "is/are" instead):* serves as, represents (as filler), boasts, showcases, underscores, fosters, harnesses, highlights.
  - *"Smart"-sounding words:* unlock, paradigm / paradigm-shift, cutting-edge, revolutionize, crucial, pivotal, meticulous(ly), vibrant, unparalleled, game-changer, groundbreaking, synergy / synergize, unprecedented, elevate, streamline, empower, supercharge, frictionless, state-of-the-art.
  - *Filler openers:* "in today's fast-paced world", "in this digital age", "when it comes to", "at the end of the day", "needless to say", "the world of / the realm of X".
  - *Promotional filler:* nestled, bustling, teeming, myriad, plethora, treasure trove, brimming, breathtaking, captivate, mesmerize.
  - *Chatbot politeness:* certainly, absolutely, "I'd be happy to", moreover, furthermore, additionally, "let's dive into", "let's explore".
  - *Significance inflation:* "marks a shift", "watershed moment", "turning point", "pivotal moment", "cannot be overstated".
  - Deliberately KEPT (too common in legit recruitment/GTM copy — allowed unless clearly slop): optimize, scalable, integrated, data-driven, dynamic, transparent, proactive, versatile.
- **"land" / "lands" / "landed" / "landing" — BANNED OUTRIGHT (Reyhan, 2026-09-07).** Widened from the old placements-only ban. **Never end a sentence on "lands"** ("here's where it lands", "that's where it lands", "see how it lands"), and never use it as a verb for a result, a number, a decision, or a win. Say the literal thing: "here's the number", "here's what I decided", "we signed Tom", "Patrick joined last week".
- **Hashtags. Ever. Anywhere.**

### B. Banned sentence patterns
- **The sentence built for rhythm rather than to carry a fact** (rewritten 2026-10-15 from L59 + L64, and this is the single most useful rule in Section B). Reyhan on "...arrives in the same place. His inbox.": *"adding a full stop then 'His Inbox' is a common AI pattern trying to use 2 word sentence to sound impactful."* On the same pass he deleted "So she sources harder. The queue gets longer." outright — two short sentences balanced against each other, existing only for their cadence.
  - Bad: `Every one of them arrives in the same place. His inbox.` → Good: `Every single candidate is engaged via his inbox.` (his own rewrite)
  - Bad: `Link in the first comment. Free value every week.` → Good: `The link is in the first comment, hit subscribe if you want more breakdowns like this.`
  - ⚠️ **His own posts are FULL of short fragments and almost all of them are correct.** The old version of this rule said "always write complete sentences" with only a final-line exception, which is simply wrong about his voice — and believing it is why the mechanical detector got switched off as noisy on 2026-10-14, which is how "His inbox." then shipped. **The discriminator, measured across his 35 published posts:**
    | Shape | Verdict | Real examples |
    |---|---|---|
    | A **run** of 2+ fragments | **His voice, keep** | "No MCP. No open API. Still on the roadmap." · "Skilled. Meticulous. Trainable to an incredibly high standard." · "Sharper client pitches. Tighter candidate messaging." |
    | A fragment carrying a **verb or a verdict** | **His voice, keep** | "Lazy automation is." · "Free." · "No losses." |
    | The **final line** of the post | **His voice, keep** (L11) | "Repeat." |
    | A **solo noun phrase that names a noun the previous clause deliberately withheld** | **The AI move. Cut it.** | "...the same place. **His inbox.**" |
  - `voice_fingerprint.py` encodes exactly that table (`rhythm_fragment_check`): zero false flags across his 35 posts, catches the 2026-10-15 line. **If it ever looks noisy, make it more precise against the corpus — never switch it off.**
- **Mirrored short pairs (L77, 2026-10-21).** Two clipped sentences built to match each other ("The reason tells you who fits. The trigger tells you when to call." / "Your data. Your ICP in an afternoon.") read as AI. Reyhan: *"This is how humans write"*: "The reason is telling you who fits the criteria. The trigger tells you when to call them." Finish each clause with its object, never trim a verb so the halves balance, or join the pair into one sentence with "because" / "then" / "and". Applies to every channel, deck slides included.
- **Nominalisation where a verb belongs (L62, 2026-10-15).** He converts the noun-phrase back into a verb every time. "reading a portfolio **is a judgement** he has not handed to anybody" → "**judging** portfolios is a big part of the process he still hasn't handed off". Scan every draft for `is a <abstract noun>` and rewrite it as the verb.
- **Short setup fragments** — "Here is the kicker.", "The catch.", "The thing is.", "Here is the thing." Replace with complete sentences ("Here is what I tell every agency owner who asks me this.") or open-ended questions ("So what is the catch?", "So why does nobody do this?").
- **"Here is the part most people miss"** and every variant ("Here's what most people miss", "what most people get wrong", "the part everyone overlooks") — super AI tell, banned outright (Reyhan, 2026-07-19). Just state the insight directly as its own sentence.
- **Robotic transitions** — "The result:", "Here is what actually changed:", "The outcome was:". Use casual: "Here is what that looks like:", "What happened:", "Results we get:".
- **Formal section headers mid-post** — "The brief:", "Jan to mid-March. Real numbers:". Just write the next sentence.
- **Dramatic sentence fragments used as headers** — same as above.
- **"Great question!" / "Hope this helps!" / "Excited to share..."** corporate openers.
- **Generic CTAs** — "Let me know what you think!", "Drop a comment below!", "Would love your thoughts!". Use a DM ask, a link, or book a call.
- **Idioms and figurative language** — "weight in the market", "stalls", "had weight", "moving the needle". Plain language only.
- **Snarky contrarian-mocking hooks** — never open by mocking the audience ("Most recruiters are still using AI to rewrite JDs. That is not AI adoption.") Use one of the 3 approved hook patterns: personal/journey, stat/fact-first, or service announcement.
- **"landed"** as a verb for placements / wins ("we landed a client", "we landed the deal"). AI tell. Use the actual outcome ("we signed Tom for the OutboundOS pilot", "Patrick joined the community last week").
- **Truncated binary shorthand** — "sign or not", "win or lose", "pay or don't", "work or quit", "buy or pass", "in or out". These compress the natural full phrase ("whether they sign with us or not") into AI shorthand that no human actually writes or says. **Always write the full phrase: "whether [subject] [verbs] or not."** Established English idioms like "now or never", "all or nothing", "do or die", "make or break" are fine — they exist in natural speech and predate AI. The test: would you SAY this out loud at the end of a sentence in conversation? If "sign or not" sounds robotic when spoken, it doesn't belong in a post. Flagged 2026-06-04 after Reyhan caught "Every recruitment agency we pitch gets a mini dataset, sign or not." This is the AI-compression pattern.
- **Copula avoidance (2026-08-22)** — replacing "is/are" with "serves as / represents / functions as / acts as". Just use "is/are". "This serves as a lead magnet" → "This is a lead magnet."
- **Present-participle stacking (2026-08-22)** — "by leveraging X, you're gaining Y that empowers you to Z." Stacked -ing verbs that delay the point. Rewrite as short active sentences.
- **Passive-voice + feature-dump chains (2026-08-22)** — "candidates are sourced, screened and matched using A and B and C…". Use active voice and 1–3 real outcomes, never a feature list joined by "and".
- **Hollow forced triads (2026-08-22)** — three same-length clauses that pad without specifics ("faster, smarter, better" / "source, screen, scale"). NOTE: deliberate punchy triples in Reyhan's voice ("Post. Capture. Get found." / "Three numbers. Three skills.") are FINE — ban only the hollow, generic ones.

### B2. Brief-handling rules (added 2026-09-07 — root cause of most rejections this week)
- **B2.1 Translate the brief, never transcribe it.** Reyhan's instructions are a spec in shorthand. Dropping his wording straight into the post produces the flat corporate lines he rejects ("mention significant efficiency improvement in any of the pillars" → "significantly more efficient in at least one of the five" → rejected). Read the brief for INTENT, then write the line the way he would say it out loud to another founder.
- **B2.2 Context before jargon.** A LinkedIn reader does not know what an "install", "the five pillars", "DFY" or even RecruiterGTM is. Any post referencing the offer establishes who we work with and what we do BEFORE any internal vocabulary. Flagged hard 2026-09-07: "I'm just explaining without any framing on where this install is happening."
- **B2.3 Vague subject + stacked qualifiers is the failure, not the adverb.** "Every one of those businesses significantly more efficient in at least one of the five" fails because the subject is vague and there is no verb. Name the concrete subject and give it an active verb: "all 100 RecruiterGTM members to increase efficiency significantly". Words like "significant" are fine when something concrete is doing something.
- **B2.4 Credit what was delivered before naming the gap.** Never write only the shortfall. Name the real value already delivered, then raise the bar past it. → `edit-learnings.md` L5.
- **B2.5 Ask before rewriting.** When Reyhan gives feedback on a draft, change the specific thing and preserve what worked. Do not respin the whole post. If the feedback is ambiguous, ask a small number of load-bearing questions first. Flagged 2026-09-06: "you need to ask specific questions to improve a piece of content rather than just changing it entirely."
- **B2.7 Cite named voices with personal provenance.** Never "Marc Andreessen calls them AI vampires." Always where and when Reyhan met the idea: "I heard Marc Andreessen calling them AI vampires in a podcast last night", "I only found the essay because Matt Gray mentioned it in one of his videos." Provenance is what makes a reference his instead of researched. (Repeated edit 2026-09-07 and 2026-09-08.)
- **B2.8 Do not append a punchy summarising line.** After a plain statement I habitually add a compressed aphorism to "land" it. Reyhan deletes it every time — "Burning out is not a system.", "The deeper you go into your audience's pain points, the harder it gets for anyone else to reach them." The plain statement was already enough. Stop writing them.
- **B2.9 Never set up a point with what it is NOT — including as a setup line.** "X does not look like more hours. It looks like this:" → "So what do recruiters need to achieve 3x to 4x speed? It looks something like this:". **A direct question is his preferred way to introduce a list.** Lead with what a thing IS; if a contrast is needed, append it ("and not necessarily the hardest workers"), never open on it.
- **B2.10 Name the resistance before the prescription.** Before telling the reader what to do, name who is doing the opposite and what it is costing them. Reyhan arrives at a point through real-world behaviour and deletes labelled thesis sentences ("The part that decides whether this works is ownership."). This is the most consistent gap between his writing and mine — he adds a human situation beat where I write a framing line. Related: B2.4.
- **B2.11 Never end a post on a question. The last line is a CTA. (Rewritten 2026-10-17 by Reyhan: *"why are we ending the post with an open-ended question, this should be a rule to never do."*)** Open-ended, countable, yes/no: all of them are out of the closing slot. Close on a comment keyword (Section H), a DM ask ("Drop me a DM if you are a recruitment founder with an internal app idea you want built"), or a book-a-call line. A question can still open a list mid-post (B2.9); it never closes the post. `voice_fingerprint.py` penalises a question-close 15 points (`question-close`). → edit-learnings L67
- **B2.12 Small voice defaults.** "recruitment agency owners" never shortened to "owners" · "speak with" not "speak to" · natural plurals (the lists, the follow ups, the posts) · numerals for multipliers (3x, 4x, 10x) never spelled out. **Added 2026-10-15 from L66:** **past tense for anything he observed** ("three use cases **came** up", not "come up" — he reports what he saw, he does not state a general law) · **a concrete noun beats a pronoun** ("in almost all of **those setups**", not "of them") · **trim padded quantifiers** ("almost all", not "almost every single one") · **"speaking to candidates"** (participle + plural) over "who speaks to a candidate" (relative clause + singular).
- **B2.13 No back-references to recent posts unless Reyhan asks for one (locked 2026-09-28).** He flagged this directly: *"make sure you aren't referencing older posts in a new post like 'Sourcing was one of the five departments I had you scoring out of 10 earlier this week. This is what a 9 looks like.'"* Each post must stand completely on its own for a reader who has never seen the others. Two consequences: (a) no "last week I posted that…" / "earlier this week" callbacks unless he explicitly wants the thread, which reverses the old default in STEP 0 item 9; (b) **never reuse a line or a close from a recent post verbatim** — before delivering, grep the draft's distinctive sentences against `content/linkedin-posts.md`. Self-plagiarism reads as a reheat and is worse than a callback.
- **B2.14 Never describe his own offer or process with a metaphor that could read as a drawback (added 2026-10-11).** I wrote "I wanted this business to run like a long conversation"; he flagged it — *"making it sound like a long conversation sounds negative, call it a value filled consultative conversation or something of that sort"* — and rewrote it as "From the start, I wanted RecruiterGTM's sales funnel to run on value-filled, consultative conversations." Use his commercial register (value-filled, consultative, educational, problem solving) and NAME RecruiterGTM rather than "this business". Keep metaphor out of any sentence describing what a client gets. → edit-learnings L55
- **B2.15 The AI-search discipline is spelled out, never an acronym (added 2026-10-11).** In Reyhan's voice write **"AI engine answer optimization"** (his own phrasing) or describe the mechanism ("optimizing our website so AI engines can read it and cite it"). Do NOT reach for AEO / GEO / LLMO in his copy — `seo-engine` SKILL.md:5 retired "AEO" as our discipline name, and Neil Patel's own position is that all three describe one job. Reserve the three-acronym comparison for a teaching post where adjudicating it IS the point. → edit-learnings L56
- **B2.16 Spell the context out in the sentence; never compress it into a cryptic callback (L61, 2026-10-15).** Mine: "Design is tighter again, because reading a portfolio is a judgement he has not handed to anybody." His: "**Since he works in Product design**, judging portfolios is a big part of the process he still hasn't handed off." "Design is tighter again" assumes the reader is still carrying context from two lines up. He opens on the plain causal clause so the sentence stands on its own. This is B2.2 applied inside a single sentence.
- **B2.17 Lead the contrast with BUT in caps; never bury it in a trailing "though" (L60, 2026-10-15).** Mine: "He is still the only person in the business who speaks to a candidate **though**, so…" His: "**BUT** he is still the only person in the business speaking to candidates, so…" The turn goes at the FRONT of the sentence, capitalised, as its own beat. A trailing "though" drops the volume on the most important pivot in the post.
- **B2.18 When we placed the person, say "through us" (L63, 2026-10-15).** Mine: "He hired a sourcer about a year ago." His: "He hired a sourcer **through us** about 3 months ago." Leaving it out gives away the proof for nothing. Same pass: get the timeframe right, because he will correct it.
- **B2.19 Never expand a contraction he wrote (L71, 2026-10-17).** Marker 1 (median zero contractions) governs MY drafts. His pastes carry contractions in spoken-aside beats ("That's literally the whole skill.", "I'm not even exaggerating.") and they stay. "literally" as his intensifier stays too.
- **B2.20 A "moved / changed / shifted" claim names FROM, TO and the window (L72).** "The bottleneck moved" is half a sentence; "in the last 12 months the bottleneck has moved away from being tech savvy to whether you can say precisely what you want done and QC the work done by AI" is the whole one. And the AI skill is always **say it precisely + QC the output**, never prompting alone.
- **B2.21 A DM CTA states the return and tags @recruitergtm (L74).** "Drop me a DM if [who you are + what you want]" is only half of it; finish with what they get ("and I can show you how we're doing it internally for @recruitergtm members"). One stakes line with a year may sit directly before it (L73: "you are at a MASSIVE disadvantage going into 2027").
- **B2.6 Never claim a gate that did not run.** The audit stamp is written only AFTER the passes actually execute. Claiming "copy-engine loop ✓" without invoking it is a hard fail.

### C. Hollow-line check (auto-rejected)
**Applies to EVERY channel, not just posts** — emails, proposals, partnership docs, DMs. Extended 2026-09-30 after a hollow line shipped in a client email (below).

**Run `python3 .claude/skills/content-os/hollow_line_check.py <file>` on every draft.** It is heuristic and over-flags on purpose. A clean result is not permission to skip reading the draft back.

**The deletion test, applied to every sentence:** if I delete this, what does the reader lose? Nothing means cut it. A sentence must carry a fact, a number, a name, a decision, a constraint, or an ask.

**In business writing the hollow line hides as agreement.** It confirms the previous sentence instead of adding to it, so it reads like substance. Real examples Reyhan rejected 2026-09-30, all from one email to Duncan Seward, all of which passed the banned-terms AND humanizer scripts:
- "That's the sequence the team is working to." (Reyhan: *"Wtf is this?"*) — Duncan wrote the sequence; restating that we follow it tells him nothing.
- "Then we formalise it properly." — "properly" carries no meaning. "Then we put it in writing" names the action.
- "...and everything that comes after it" — name the actual things (the BI build, the agents).
- "...and that's exactly why the partnership works in this shape." — a connective admiring its own argument.
- "You front the market, we build the engine behind it." — aphoristic tail, cut per `email-writer` C6.

A line is also hollow if it could appear in any other founder's post. Examples Reyhan has rejected:
- "That kind of response is what fulfilment looks like to me."
- "This is what the work is all about."
- "Doing what I love every day."
- "Grateful for the journey."

Every line must trace back to a Reyhan-specific anchor — a person, number, date, project, piece of his story, or his actual mission framing. If a line is abstract, delete it and rewrite with the concrete fact behind the feeling.

### D. Em dash rules
- **Max 1 em dash per post in prose**. Default to zero. Every em dash is a candidate to be cut and rewritten as a new sentence.
- **Sign-off separator is mandatory and exempt** — every post ends with `——` (DOUBLE em dash, U+2014 twice, no spaces between) on its own line, then the standard "I'm Reyhan Khan…" sign-off block. Single `—` is wrong. The separator does not count against the max-1 limit.

### E. Mission framing — locked phrasing
- **The RecruiterGTM mission line is:** "I started RecruiterGTM to give every recruiter access to practical use cases of best in class AI systems."
- **Never** frame it as "teach recruiters how to operate at 3 to 5x pace". The 3-5x pace is a downstream outcome, not the mission. It can appear in benefit copy describing the *result*, never as the founding mission.

### F. Voice — what to do instead
- **Audience anchoring: every post is written to a named recruitment reader, never to a generic founder.** Whatever the topic — a personal system, a win, a tool — the takeaway must be framed for BOTH halves of their week: client BD (leads, proposals, terms) AND candidate workflows (sourcing, submissions, follow-ups). If the draft would resonate equally with a SaaS founder, re-anchor it. Flagged 2026-06-22 after a Claude-agent post drifted generic. (Rewritten 2026-10-14: this rule previously said "both sides of the desk", using a word Section A bans.)
- ⚠️ **WHICH recruitment reader is an OPEN QUESTION — ask Reyhan before a batch.** Two live rules disagree and only he can settle it:
  - This file, 2026-09-14: *"every post targets executive search recruitment firms (owners and partners)"* — exec search is the highest-ticket segment.
  - `memory/wiki/rules/feedback_audience_solo_recruiters.md`, updated **2026-09-27** (newer): ~80% of the audience is solo or 2-senior-plus-VA boutiques, and the exec-search carve-out is **scoped to `rgtm-outbound` Angle 4 only** — explicitly not to content.
  - CORE loads the second one every session, so **the newer, narrower rule is the default: write to a founder-led boutique, solo to ~20 people.** Flag the assumption in the draft note. The two framings produce different posts, so do not quietly pick one for a batch — put the question to him.
  - **Reyhan's answer for community copy, 2026-12-02:** *"the audience we're dealing with is mostly solopreneurs or really small teams where they are the main decision maker"*, driven by filling more positions, getting more deals in, and using Claude and AI to save time on content, filling positions, daily operations and managing their team. This settles it for Skool posts, Q&A decks and community comms. For LinkedIn batches, still say which reader you assumed.
- **Pulse / FulfillmentOS posts: never lead with placements or ATS framing.** Pulse is an all-in-one fulfillment product (tasks, calls, pipeline, content, scheduling, Skool sync) — a hook or headline built on "filled X positions" / placements shrinks it to a recruiter-only ATS. Placements are body-level proof, one item among several, never the frame. Flagged twice by Reyhan 2026-07-23 during the FulfillmentOS series.
- One sentence per line, almost always
- White space is structural — use it
- Real names, real numbers, real timelines, real dates
- Self-aware, practitioner voice ("I am only in month 4 of running this...")
- Reference real thinkers when relevant: Hormozi, Steven Bartlett, Covey, Drucker, Bartlett
- "lol" or casual asides are fine when genuine
- Comment keyword CTAs only when Reyhan asks for one (H0); when used, ALL CAPS (e.g., "Comment FLYWHEEL")
- ALL CAPS is ALSO his emphasis device on one or two words, with an exclamation mark if it fits — "underestimate themselves A LOT!", "ULTIMATE CREATOR" (gold-standard #3). Corrected 2026-09-14: the old "keywords only" reading was flattening his intensity. Never soften a capitalised emphasis he has written. → edit-learnings L28
- Don't use "we" when "I" is more honest
- Reader should be able to read the post out loud and have it sound like Reyhan speaking, not Reyhan writing telegrams

### G. Bullet rules
- Within a single list, every bullet uses the same icon. Don't rotate inside one list.
- Max 2 different bullet styles per post (numbered emojis 1️⃣2️⃣3️⃣ count as one consistent set).
- For use cases / steps: use numbered emojis 1️⃣2️⃣3️⃣
- For deliverables / feature lists: pick ONE icon (⚡, •, →, ✔️) and stick to it for the whole list

### H. CTA keywords — never invent or swap
- **H0. No comment-keyword CTA by default (Reyhan, locked 2026-12-22).** He stopped doing them: *"the people that are commenting are mostly not the right audiences. That's why I've stopped doing that."* Default ending = a DM ask, a link, or book a call. Use a comment keyword ONLY when Reyhan asks for one on that post. The rules below apply only then.
- Keep keywords verbatim across revisions. If Reyhan says "JOIN", keep "JOIN". Do not substitute "CLAUDE" because the topic is Claude.
- If no keyword was specified, ask before writing one in.
- Approved keywords: FLYWHEEL, PLAYBOOK, NEWSLETTER, OUTBOUND, CALL, ENGINE, WORKFLOW.
- **Never** use RECRUITERGTM as a keyword — too self-promotional.

### I. YouTube-first
- Every major piece of content starts as a YouTube video, then repurposes to newsletter + LinkedIn post that links back to the video.
- When Reyhan says "let's create content about X", default to YouTube video first.

### J. Skool community posts
- Different tone from LinkedIn — feel like messaging a group chat. Casual, conversational, complete sentences.
- No bullet-point sells, no dramatic line breaks for effect, no "Most people do X wrong" framing.

### K. Workflow rules
- **Model: LinkedIn post writing always runs on Fable (`claude-fable-5-1`), locked by Reyhan 2026-10-06.** This is a deliberate exception to the CORE "cheapest capable model" default. If the session is on another model when a LinkedIn post is requested, say so and ask him to switch (`/model claude-fable-5-1`) before drafting. Never draft a LinkedIn post on a cheaper model to save cost.
- **`body` pushed to Pulse is the FINAL post copy ONLY** (locked 2026-08-17) — never prepend QC/theme/gate markers, a `--- CONTENTOS … ---` line, or any "delete before posting" text into `body`. That field IS the content box Reyhan approves and schedules from; anything extra is fluff he has to delete every time. Internal metadata (theme, pillar, gate scores) goes in Pulse's dedicated notes/internal field (or the post title), never the body.
- **LinkedIn blank-line spacer (locked 2026-08-17):** every empty line between paragraphs in a LinkedIn (and Skool) post `body` must contain a single **`⠀` braille-blank (U+2800)** character. LinkedIn's composer strips truly-empty lines on paste, collapsing the post into a wall of text; the ⠀ preserves the spacing. Rule: put ⠀ on each paragraph-break blank line (including the blank lines either side of the `——` sign-off separator). Do NOT spacer between consecutive/bullet lines that are meant to stay tight (→ / 1️⃣ lists). Mechanically: replace each blank line (`\n\n`) with `\n⠀\n`. This applies to the delivered `body` for every LinkedIn/Skool post; blogs (HTML) and YouTube bullet shot-lists are exempt.
- This skill is MANDATORY for any post drafting — LinkedIn, Skool, community, newsletter caption, comment, anywhere copy gets written. Never freehand a post without loading content-os first.
- ALWAYS show the post in chat for Reyhan to approve BEFORE pushing to Pulse, Skool, or anywhere else. Never write to a tracker first then ask.
- Axe bullets 🪓 are LinkedIn / Skool only. NEVER use 🪓 in emails — emails use plain `•` or `-` (rule lives in email-writer/SKILL.md too).
- **When Reyhan hands back copy or pastes a final version, run the mechanical pass and list every change (locked 2026-10-11, third occurrence after L13 and L49).** His pastes are copy, not formatted output. Fix in this order and change NOTHING else: (a) typos, (b) normalise his keyboard's `´` to `'`, (c) restore any missing `⠀` braille spacer on a paragraph break (check every break — on 2026-10-11 his final had spacers on 14 of 15, the gap being the line he had just added). Then tell him each fix so he can revert. Never edit a region he has approved, even to remove your own earlier additions — say what you would change and let him decide. → edit-learnings L57-L58
- **An existing row is an UPDATE, never a new row (locked 2026-09-28).** Before writing any post to Pulse, check whether the topic already has a row (`list_content_posts`, or SQL on `team_content_posts`). If it does, write the final copy into THAT row's `body` with `mcp__supabase__execute_sql` and keep its id — Reyhan works from his own rows, and a parallel row means he opens the calendar and correctly reports nothing was updated. `create_content_post` (Pulse MCP) is for topics with NO existing row only, because that MCP has no update tool. **If Supabase is unreachable and the row exists, stop and tell Reyhan** — never create a duplicate as a workaround. → `edit-learnings.md` L42
- **Pulse content calendar is the content tracker (locked 2026-07-13).** Post ideas, drafts, scheduling, and status live in the Pulse (Supabase) table `team_content_posts` — columns: `title`, `body`, `channel` (linkedin/skool/youtube/podcast/newsletter/other), `status` (`idea` / `scheduled` / `posted` — enforced by DB check constraint; `idea` added 2026-07-21 when the 216-row idea backlog was reclassified out of `scheduled`), `scheduled_at`, `posted_at`, `author_id`. The idea backlog = rows with `status = 'idea'`; a post is `scheduled` only once it has a real `scheduled_at`. At the start of any content batch, read the week: `SELECT * FROM team_content_posts WHERE (status = 'scheduled' AND scheduled_at >= [week start]) OR status = 'idea' ORDER BY scheduled_at NULLS LAST`. After Reyhan approves a draft in chat, `UPDATE` the row's `body` with the final copy (escape `'` as `''`). Reyhan finalizes and schedules on LinkedIn himself. Reyhan's rows use author_id `01fadbf8-ce2f-43a1-a2d7-8908b3ac6c11`. For video posts, recording talking points may sit inside `body` below a `--- RECORDING BULLETS (delete before posting) ---` marker. The Notion LinkedIn Content Tracker is retired for tracking (2026-07-13).
- **Date-driven daily flow (locked 2026-08-01 — born from the August 31-day challenge; this is the DEFAULT workflow going forward):** Reyhan is posting all 31 days of August 2026 ([[project_august_2026_content_challenge]]). When Reyhan names a date ("today's post", "the Aug 1 post", "next up"), the topic comes from the Pulse content calendar — pull the row via Supabase: `SELECT * FROM team_content_posts WHERE scheduled_at::date = '[date]' AND channel = 'linkedin'`. The row's `title` + `body` are the topic and rough substrate; Reyhan's wording in the rough draft carries into the final where it works (STEP 0.5 substrate rule). Never invent a different topic when a row exists; if NO row exists for that date, flag the gap in the 31-day plan and ask — do not fill it silently. Finalize through the full pipeline (STEP 0 → STEP 0.5 → Sections A–M → copy-engine loop + humanizer + audit stamp), show in chat, and ONLY after Reyhan approves: 1️⃣ `UPDATE` the row's `body` with the final copy (keep `status` and `scheduled_at`; escape `'` as `''`), 2️⃣ append to `content/linkedin-posts.md` (rule below). If the post includes a graphic, generate it via `graphic-generation` AFTER copy approval and add it to Pulse with the post — `team_content_posts` has no media column yet, so save the graphic to the post's project folder and reference its file path/URL at the bottom of `body` under a `--- GRAPHIC (attach when posting) ---` marker.
- **After Reyhan finalizes any post**, append it to `content/linkedin-posts.md` at the TOP (newest first), using the existing entry format (date + category + CTA + fenced post body). Same step also updates the post's row in the Pulse content calendar (`status`/`posted_at` once posted). If the post tells a story from `story-bank.md`, write the date and post title into that story's `Last used` cell in the same step (added 2026-12-22). The local file is read by Step 0 of this skill on every future run, so this is non-negotiable. Locked 2026-06-08, tracker updated to Pulse 2026-07-13.

### L. Video post captions — keep them short (locked 2026-06-08)
- L0. When the LinkedIn post is built around a video (Loom, Tella, native upload), the caption stays short. Once the viewer hits play, LinkedIn collapses the caption — anything beyond the first few lines goes unread.
- L1. Target structure for video posts: hook (1 line) → 1-3 short body lines that set up what they're about to watch → single CTA → optional 1-line aside. Total under ~80 words of body copy.
- L2. The standard "I'm Reyhan Khan…" sign-off block is OPTIONAL on video posts. Drop it when the body is already tight. Keep it when the post genuinely doubles as a text post with the video as an accompanying clip.
- L3. Numbered lists (like "1. Tool name" rows) are fine inside a video caption AS LONG AS each row stays to a single line. Let the video carry the explanation, not the caption.
- L4. Hook still mandatory. Hollow-line check still applies. Banned patterns still banned. Short does NOT mean lazy.
- L6. **The caption must not restate the video (added 2026-09-14).** If Reyhan is making the argument on camera, the caption making the same argument in text gives nobody a reason to press play. The caption's job is to earn the click: open on something the video does NOT contain — a number, a named voice, a specific from this week — then hand off. Before submitting any video caption, ask: "if someone read only this, would they still need to watch?" If no, rewrite. This is the video-specific form of the transcription test above.
- L7. **L6 never overrides his hook or his idea (added 2026-10-06).** When Reyhan supplies the video take, the caption keeps HIS opening line as the hook and HIS thesis as the point. "Do not restate the video" means do not retell the whole argument in text; it does not mean swap his idea for a different angle, number or case study. On 2026-10-06 the take opened "Reality check for recruiters" and the point was "no engine can put sales on a plate for you"; I delivered a caption built on Lemlist funnel numbers instead and he rejected it as "not even related to the idea of my video". His take is the spine; the caption compresses it, it never replaces it.
- L5. **Lead-magnet / walkthrough video posts are FULL-LENGTH (flagged by Reyhan 2026-08-01 on the ContentOS skill update post).** When the video presents a system, skill drop, or downloadable (anything with a landing page or a comment-keyword lead magnet behind it), the short-caption rule does NOT apply. Write the standard full structure: hook → setup paragraphs → ✔️ bullet list of what the system/asset contains (pull the bullets from the landing page or source asset, never invent features) → CTA → `——` + full sign-off block. The sign-off is MANDATORY on these, not optional. L0–L3 short captions are for simple demo/clip posts only. When unsure which mode a video post is, ask.

### M. Final pass before submitting
Run every draft through this checklist:
1. Did I load context first? (Step 0)
2. Any banned words or phrases from section A?
3. Any banned sentence patterns from section B?
4. Hollow lines from section C — could any line appear in another founder's post?
5. Em dash count in prose ≤ 1, and `——` separator before sign-off?
6. If RecruiterGTM mission is mentioned, is it the locked phrasing?
7. Is there a real specific (name, number, date, project) in every paragraph?
8. Read it out loud — does it sound like Reyhan speaking?
9. Approval-before-push check — am I about to push to Pulse/Skool without showing? Stop.
10. **MODE FIRST, then THE FRAMEWORK.** Is this framework mode or reflection mode (trigger words below)? In framework mode: does the post run hook → intro → bullets → proof → CTA, with an actual bullet list? A framework draft with no bullets fails here regardless of how clean it scans. **In reflection mode the framework and the CTA are OFF and a bullet list is a failure** — do not apply this check there. (Corpus note: bullets appear in 57% of his posts overall, because reflection and short video posts have none.)
11. No back-references to recent posts (B2.13), and no sentence reused from `content/linkedin-posts.md`?
12. STEP 0.5 check — one-sentence POV locked, fresh substrate (not corpus), one-line hook, and the audit stamp present on the draft with REAL script numbers?
13. **Fingerprint ≥85**, and zero hits on the additive habits? Specifically: contractions expanded, no aphorism in the closing line, **the last line is a CTA and not a question (B2.11)**, nothing set up by what it is NOT, no hedge in front of a flat claim, every citation carrying provenance.
14. **Added 2026-10-15 (L59–L66).** Read every sentence and ask **"is this carrying a fact, or is it here for its rhythm?"** Then: no solo fragment naming a noun the previous clause withheld · no two short sentences balanced against each other · `is a <abstract noun>` rewritten as a verb · the contrast at the FRONT on BUT, not a trailing "though" · "for recruitment agencies" not "inside" · past tense for what he observed · a concrete noun where a pronoun crept in · "through us" wherever we made the placement.
15. **Do not show the post because the score is high.** A 100 means no measurable deviation, nothing more (see THE FINGERPRINT → the ceiling of this score).
16. **Belief and story check (added 2026-12-22).** POV mapped to a `reyhan-beliefs.md` row (named in the audit stamp)? Any personal story taken from `story-bank.md`, used inside its public status (Section N), and not told in the last 30 days?
17. **CTA default (H0).** Ending is a DM ask, a link or book a call, unless Reyhan asked for a comment keyword on this post.

If any of these fail, rewrite before submitting. Reyhan rejects on first hollow line.

### N. Public content rules - what can be said about Reyhan (locked 2026-12-22)
Reyhan's own rules from the voice interview (Q34). Claude recommends; Reyhan reviews every post before it goes live, so nothing publishes on its own.
- N1. **Yes, no need to ask:** his daughter, his parents, his faith, his income and revenue, his house and rent.
- N2. **His last company and its founder:** never named, never badmouthed. Indirect references are fine, including as a light joke.
- N3. **Named clients:** avoided, unless it's a collaborative post agreed with that client first. Default to niche + location (a 16-person UK sports exec search firm).
- N4. **Deals lost and clients it didn't work for:** yes, without names.
- N5. **People he placed and what they earn:** yes, without names, and never as bragging ("I was just a bridge").
- N6. **Never:** the background football audio in VN4 Q25, or the remark about a religious group from an earlier call.

---

## Content Pillars

| Pillar | Max % | Examples |
|--------|-------|---------|
| Knowledge/Value | 40% | Tool comparisons, GTM systems, sourcing stacks, frameworks |
| Personal/Journey | 25% | Founder story, behind-the-scenes, "against the odds" |
| Authority/Social Proof | 25% | Client case studies, placement results, real numbers |
| Promotional | 10% | Lead magnets, RecruiterGTM, newsletter sign-ups |

**Suggested by Reyhan 2026-12-22, NOT adopted yet:** recruitment systems · mindset and abundance · reflections of a business owner (see `voice-profile.md`). This table stays live until he approves a change.

---

## Keyword CTAs (use these — don't invent new ones without asking)
Only when Reyhan asks for a keyword on a post (Section H0). Default ending is a DM ask, a link, or book a call.
- FLYWHEEL — Recruiter Content Flywheel Checklist
- PLAYBOOK — Recruiters AI Playbook
- NEWSLETTER — Recruiter's Guide to Launching a Newsletter
- OUTBOUND — OutboundOS setup walkthrough video
- CALL — 1-10 question flow for strategy calls
- ENGINE — GTM outbound workflow breakdown (14-touchpoint)
- WORKFLOW — Sequence / process walkthrough
- CONTENTOS — Reyhan's ContentOS LinkedIn writing skill (the idea → framework → research → scoring pipeline; approved 2026-07-29)

**NEVER use RECRUITERGTM as a keyword — too self-promotional.**

---

## Real Examples (Voice Reference)

**Hook examples from real posts:**
- "Clay just changed their pricing."
- "Offshore hiring isn't the problem. These 3 Myths are!"
- "Overconfident hardworker >> Underconfident hardworker"
- "Most recruiters are sitting on a gold mine and don't even know it."
- "What kills the margins for a recruitment business?"
- "'Everyone is using AI now.' That is not even close to true."

**Transitions that work:**
- "Here is what actually changed:"
- "The honest pros and cons for recruitment agencies:"
- "Here is what [situation] looks like in practice:"
- "I am only in month [X] of running my own business and..."
- "Stop [old behavior]. Start [new behavior]."

**Verdicts / Conclusions:**
- "The goal is always the same: [outcome]."
- "Most agencies have the tool BUT — almost none have the system. That's the gap."
- "You cannot 'hack' this with tricks. You align with it by being clear, useful, and consistent."

**Reyhan's origin story (use for Thursday/journey posts):**
- Started as a $5/hr offshore VA, and even then had a network of contacts delivering automations, copy, marketing funnels and talent fast (L68). Over the last 2 years ~90% of that work moved in-house through his own Claude setup (L69).
- 8 years in GTM and operations systems, the last 4 in recruitment (never "10 years", never "8 years in recruitment")
- Full stories with public status: `story-bank.md` (18 stories, December 2026 voice interview). Use those, not this list, for anything personal.
- Coached 700+ clients before going all in
- Left corporate to build RecruiterGTM — not because it sounded cool, but because he had to
- "I get happier the harder it gets because I know no one else will follow" (Hormozi echo — authentic to him)
- God, energy, mindset references are fine when genuine — not performative

**Reyhan's recurring frameworks (reference these naturally):**
- MIT (Most Important Task) — identify the night before, complete first 60-90 mins
- Implement mode vs Build mode — reactive work vs building the actual offer
- "Buy back your time" — offshore operators free up the founder
- Content flywheel — one long-form piece → multiple posts
- Free Value Fridays (early brand) — spirit still applies: lead with generosity

**Brand evolution — NEVER reference old names:**
- Remote Ops Academy → AI Ops Academy → RecruiterGTM (current, always use this)
- Old sign-offs had "COO at Remote Assistants" — dead brand, ignore

---

## Real Numbers & Social Proof (Use When Relevant)

- GTM Engine Management retainer: 2-3 clients/month max (intentional constraint — quality over scale)
- Lemlist case study (LanguageTech/DeepTech client, Jan–Mar 2026): 3,456 contacted / 882 accepted invitations (28.6%) / 318 replied (10.1%) / 100 interested — 65% responses on LinkedIn, 35% on email
- Pakistan: 3rd biggest English-speaking country, 108M English speakers
- South Africa: native English speakers — 25% of placed candidates
- 65% of placed candidates from Pakistan
- Offshore 360 recruiter placement result: 10 years experience (McKinsey, S&P background), $2.5k base + $1k/placement, took over 80% of screening calls within 30 days
- Q2 additions to GTM Engine package: Lovable website revamps + ATS audits (on top of outbound engine)
- Hormozi 1-10 close: "Why not a 0?" → "What makes it a 10?" — tested in own business, month 2

## Pricing (RecruiterGTM — for Monday value posts)

**Updated 2026-12-22. The old Standard $1,497 / Premium $4,497 / VIP $8,497 / GTM Academy $4,497 table is RETIRED, never quote it.** Current offer stack and prices live in `memory/wiki/offers/offer-evolution.md` (read it before any price goes in a post): DFY 90-day pilot $2,500/month standard · community bundle $4,000 for 12 months · nothing done-with-you under $1,497. Posts default to "book a call", not prices. The website shows no public pricing.

## Writing a Case Study Post — Specific Rules

- Don't sound like a screenshot dump. Write the narrative, not the data readout.
- Numbers support the story — they don't replace it.
- Always include: what made it work beyond the system (human/behaviour factor)
- Mention the constraint if relevant (e.g. "we only take 2-3 clients/month on this")
- Don't mention all metrics — pick the 3-4 that tell the story
- Niche matters: mention it (LanguageTech, DeepTech, Property Management, etc.)

## Writing Tool Posts — Specific Rules

- Sound genuinely impressed or genuinely critical — never salesy
- Reyhan is a practitioner sharing what he found, not promoting a tool
- For comparisons: give a real verdict, don't sit on the fence
- OK to admit Clay's complexity while praising Pin's simplicity — honesty builds trust
- When impressed: lead with the specific thing that impressed you (e.g. "This email was auto-generated...")
- When critical: frame as "here's what I found, here's what the data says"

---

## Generation Instructions

When asked to write a post:

0. Run STEP 0 (context load) then STEP 0.5 (POV → substrate → anchor → hook → body). No draft starts from a bare topic.
1. Confirm the content type and day (if not given, ask or pick the best fit)
2. Pick the body pattern that fits the topic
3. Write the hook first — if it's weak, the post fails
4. Keep each sentence short. One per line.
5. Include at least one real specific (number, name, tool, country)
6. End with a CTA that matches an existing keyword or a DM prompt
7. Always append the sign-off block
8. Do NOT add hashtags
9. After drafting, run a quick self-check:
   - Would someone in Reyhan's niche save or share this?
   - Does it sound like a practitioner, not a consultant?
   - Is the hook strong enough to stop the scroll?

---

## Influencer Style References

### Matt Gray (PRIMARY — rated higher, steal format freely)
linkedin.com/in/mattgray1 | Founder, content systems builder

> **Deep reference (added 2026-07-30):** `.claude/skills/content-os/matt-gray-top-posts.md` — his Top 10 LinkedIn posts with his own per-post framework breakdowns (hook construction, long-form image logic, list rhythm, interview distillation), quoted verbatim from his Founder OS guide. Read it when drafting list posts, carousels, or interview-distillation posts.

**What makes him work:**
- 67% of viral posts open with "I" or "I've" — vulnerability first, then credibility, then result
- Hook formula: broken state ("I was -$15k") → discovery → outcome ("built multiple 7-figure businesses")
- Always quantified: follower counts, revenue numbers, timelines — never vague claims
- "Steal this..." permission language — positions frameworks as gifts, not pitches

**His signature structures to borrow:**
- Vulnerability → Framework → Actionable breakdown → CTA
- "1 long-form piece becomes 25+ pieces" (content waterfall logic — adapt for recruitment: "1 case study becomes 5 posts")
- 30-in-30 batching: pre-written hooks + topic buckets = velocity without burnout

**Voice notes:**
- Short declarative sentences. Alternating rhythm: long + punchy + long.
- Active verbs only: build, scale, steal, ship — never "consider" or "perhaps"
- "Here's the secret:" as a transition
- Zero corporate fluff — reads like a text message from a smart friend
- Always ends with a system, not just an insight

**How Reyhan applies this:**
- Lead with personal truth (e.g. "I spent 60 minutes on a proposal that was 70% template work")
- Then reveal the system fix
- Steal the batching format for content velocity (addresses current priority: 5x/week LinkedIn)

---

### Kate Erwin (MEME / PATTERN-BREAKER reference)
linkedin.com/in/kateerwin | B2B copywriter, personality-first content

**What she actually does (not traditional memes):**
- Vulnerability hooks that open real conversation: "My early career was dark", "Painfully obvious tip"
- Contrarian positioning: anti-sameness, self-deprecating commentary about the gap between LinkedIn persona and real life
- Industry-specific humour — meta observations about B2B absurdities, not generic workplace jokes
- One sentence per line, 5-7 lines max, white space does the work
- Builds on 35-44 comment posts in her niche, not chasing viral

**How Reyhan applies this:**
- Thursday meme/pattern-breaker posts: image carries the joke, caption ties it to recruitment truth
- Vulnerability posts on Thursday: one honest admission → unpack it → no hard CTA
- The Epstein email and possessed kid formats Reyhan already uses ARE the right move — keep doing them
- For caption writing style: borrow her short-line, no-jargon approach

---

### Dan Martell (SECONDARY — contrarian hooks, mentor positioning)
linkedin.com/in/dmartell | SaaS coach, author of "Buy Back Your Time"

**What makes him work:**
- Contrarian opener that challenges convention: "One AI used to cut it. That era's over."
- Mentor tone — positions himself as accessible, not distant: "Message me 'AISTACK'"
- Structured, scannable breakdowns with bold highlights
- Two-part CTA: save prompt + low-friction DM offer
- Radical transparency: real metrics, real processes, real wins and losses

**His signature structures to borrow:**
- Contrarian claim → why the old way is dead → new system → accessible CTA
- Posts his real tech stack regularly — distinctive in his space
- "One [old thing] used to work. In 2026, it doesn't." (hook template)

**Voice notes:**
- Quality over velocity — one strong post beats five average ones
- Mentor/coach positioning, not peer (Reyhan is somewhere between both)
- "Message me '[KEYWORD]'" removes friction vs. funnel-first
- Core thesis maps directly to RecruiterGTM: buy back your time = offshore GTM operators

**How Reyhan applies this:**
- Use his contrarian hook template for tool/industry takes
- "Buy back your time" framing for offshore placement posts — it's the same thesis
- Accessibility CTA style: "Message me 'GTMSYSTEM'" instead of always pointing to first comment
- Real stack posts: Clay + Lemlist + n8n + HeyReach as a signature content piece
