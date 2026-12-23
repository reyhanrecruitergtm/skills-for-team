# Brief — Waterfall Enrichment for Candidate Sourcing

**Client:** recruitergtm · **Pillar:** SourcingOS (`/sourcing-guide`) · **Status:** brief ready
**Slug:** `waterfall-enrichment-candidate-sourcing` · **Date:** 2026-10-01
**Paired video:** "The Sourcing Waterfall That Cuts Longlists to Minutes" (script built 2026-10-01)

---

## Terminology map (B0.5 — every term tested, including the zeroes)

Live Ahrefs, US, 2026-10-01. 1,082 units spent across this brief and the website brief.

| Term | US vol | Global | KD | Parent topic | Verdict |
|---|---:|---:|---:|---|---|
| **waterfall enrichment** | **300** | **700** | **12** | — | **WINNER** |
| contact enrichment | 300 | 400 | 14 | b2b data enrichment tools | secondary, in-body |
| candidate sourcing tools | 200 | 500 | 26 | ai sourcing tools | rejected — commercial listicle intent, different post shape |
| how to source candidates | 200 | 350 | 2 | how to source candidates | secondary, in-body H2 |
| candidate enrichment | 150 | 150 | 0 | — | secondary, in-body |
| candidate sourcing process | 80 | 100 | 0 | sourcing candidates | secondary, in-body |
| data enrichment | 1,700 | 5,700 | 19 | data enrichment | rejected — wrong ICP (RevOps/sales), 5.7x our volume but not our reader |
| lead enrichment | 1,500 | 2,100 | 6 | lead enrichment | rejected — same reason; tempting on volume, sales-side searcher |
| enrichment waterfall | 0 | 0 | — | — | zero |
| email waterfall | 10 | 20 | — | — | zero |
| candidate sourcing waterfall | 0 | 0 | — | — | zero (our own phrase, no demand yet) |
| data enrichment waterfall | 0 | 0 | — | — | zero |
| sourcing waterfall | 0 | 0 | — | — | zero |

**Why the winner won:** "waterfall enrichment" is the only term with real demand that names our exact
method. The two bigger terms (data enrichment 1,700, lead enrichment 1,500) carry 5-10x the volume but
their searchers are B2B sales and RevOps, not recruitment agency owners — per B0.3 that volume is worth
less than it looks, and per the 2026-09-30 precedent we take the right-ICP term over the bigger one.
Cluster total on the winner plus winnable secondaries: ~1,030 US.

**Conversational variants (B7):**
1. "How do I build a waterfall enrichment setup for candidate sourcing?"
2. "What is waterfall enrichment and why use more than one data provider?"
3. "Why do my candidate emails only come back as work addresses?"

**List-intent (B8):** NO. "waterfall enrichment" is a concept/how-to query, not "best X tools". Page 1
confirms: no listicles, all explainers and vendor pages. Format = step-by-step guide, not a listicle.

---

## SERP scan (live, 2026-10-01, US, top 6)

| Pos | URL | DR | Backlinks | Format |
|---|---|---:|---:|---|
| 2 | knowledge.apollo.io/.../Waterfall-Enrichment-Overview | 84 | 71 | Vendor KB tutorial |
| 3 | clay.com/waterfall-enrichment | 80 | 1,922 | Vendor service page |
| 4 | pipeline.zoominfo.com/operations/waterfall-enrichment | 85 | 37 | Vendor explainer |
| 5 | bettercontact.rocks/blog/waterfall-enrichment/ | 47 | 233 | "Ultimate Guide for 2026" article |
| 6 | waterfall.io | 23 | 592 | Vendor homepage |

**Dominant format:** vendor explainer / guide. One true content competitor (BetterContact).
**Word-count target:** ~2,000 (BetterContact's guide is the only article-shaped result; our existing
posts run 1,830-2,250 and C13 completeness needs the room).

### Content gap — this is the whole play
**Every single result on page 1 is about B2B SALES lead enrichment. Not one covers candidate sourcing.**
Clay, Apollo, ZoomInfo and BetterContact all teach the technique for finding buyers. Nobody teaches it
for finding candidates, where the requirements genuinely differ:
- the **personal** email matters more than the work email (you are asking someone to leave the employer
  whose inbox you would be writing to)
- a **qualification layer** sits in the middle of the waterfall (reading profile body text), which a
  sales waterfall has no equivalent of
- the **ATS is layer 0**, and no vendor page tells you to search your own database first

We are also the only source with first-hand candidate-side numbers. That is the citation magnet.

**Honest risk to state:** page 1 is DR 80-85 vendor property. We will not outrank Clay for the head term
on day one. The winnable prize is the recruitment-qualified slice, the long tail, and AI-engine citation
for "waterfall enrichment for candidate sourcing", where there is currently no competing source at all.

---

## The packet (1.7)

**The one citable stat (first-hand, ours):** on a single UK project-controls test role, a five-source
waterfall returned **46 of 50 candidates contactable, with 33 personal emails (32 SMTP-verified)**, and
surfaced **102 qualified candidates the agency's own 18,195-record database had never seen**.

Supporting first-hand numbers, all from the same run, all method-stated:
- title-led search returned ~60% wrong-profession people; keyword-led returned a 44% genuine hit rate
- 14% of the agency's three-city market was visible to them; 63% had never been seen by anyone
- rows appended after QC were rejected at 44% vs 6% for rows that went through the full pipeline
- unconstrained AI openers contained a factual error 64% of the time
- Apify harvestapi profile scrape costs $0.004 per profile ($4 per 1,000)

**Additional verified numbers used in the post** (added 2026-10-01 after Gate 1 asked for provenance —
all three were real, the brief's list was simply incomplete):
- **6 candidates who had already replied positively and were never followed up.** Source: the client
  proposal built from this run, "6 more already replied positively and were never followed up".
- **11 of 17 profiles logged as current programme work were describing a previous employer.** Source:
  `.claude/skills/sourcing-os/SKILL.md` rule D5, recorded from this same QSRA run.
- **The previous engine contacted 5,056 people and surfaced none of the qualified candidates.** Source:
  the client proposal built from this run, "The last engine contacted 5,056 people".
- **Overlap between independent discovery nets should be around 5%.** Source:
  `.claude/skills/sourcing-os/SKILL.md` rule C2 — "Overlap between nets should be LOW (~5%). High overlap
  means the nets are not independent and coverage is thinner than the count suggests."
- **606 scraped / 89% LinkedIn matched / 604 verified emails / under 8 minutes.** Source:
  `memory/wiki/clients/nadeem-sheikh.md` and `memory/wiki/offers/sourcingos.md` (the Weil Gotshal demo,
  our standing SourcingOS proof asset). **Phrasing note:** the raw record reads "606 lawyers · 539
  LinkedIn matched · 604 verified emails", which looks arithmetically wrong if read as a chain. It is
  not a chain. 539/606 is the 89% LinkedIn *match rate*; the 604 emails were found against the full 606.
  The post must state the two layers as independent, or the numbers read as an error. Gate 1 caught
  exactly this on the first draft.

**LinkedIn angles:** (a) one source finds a third of your market; (b) the work-inbox mistake.
**YouTube:** YES — embed the paired video + VideoObject schema (post-sop 4.3, 6.2).

---

## Structure

- H1: Waterfall Enrichment for Candidate Sourcing (primary keyword, once)
- 40-60 word answer paragraph
- H2s as questions, each opening with a 40-60 word answer:
  1. What is waterfall enrichment?
  2. Why does one data source only find about a third of your candidates?
  3. What makes a candidate waterfall different from a sales waterfall?
  4. How do you build a candidate sourcing waterfall? (the 6 steps — the core)
  5. What does a waterfall enrichment setup cost?
  6. What stops the list being wrong? (the evidence rule + two review gates)
  7. What did this return on a real role? (the proof, anonymised)
- Comparison table: the 5 layers, what each returns, verdict label per layer
- Table: build/skip per layer for the 3-layer starter
- FAQ: 5 questions
- CTA: book a call (footer CTA wording passed in)

**Internal links:** pillar `/sourcing-guide` + spokes `/blog/sourcing-automation-playbook`,
`/blog/best-ai-tools-for-recruitment-agencies`.
**Affiliate URLs required (G6):** Apify, Prospeo, Apollo, SalesQL. Exa has no affiliate — do not fake one.

## Facts preflight
- Approved stats only: 650+ agencies audited · 20+ SourcingOS deployments · 4yrs recruitment systems /
  8yrs GTM. Do NOT quote Skool member count (source of truth is Skool, not a context file).
- Client anonymised throughout. No company name, no founder name, no reference to previous vendors.
- No revenue promises. Outcomes = conversations, time, coverage.
- Tool prices: ONLY the verified $0.004/profile Apify figure. Prospeo's free allowance is recorded
  inconsistently in our own files (~50k vs 15k credits/mo) — describe as "generous free tier", give no
  number. No confirmed price for Apollo or SalesQL. Never invent one.

## Open flag — affiliate code
The SalesQL affiliate URL on file is `https://salesql.com/?via=obl`. Every other code we hold is
`?via=recruitergtm` or `?via=reyhan`, so `obl` looks like a legacy code from an earlier brand. Worth
Reyhan confirming it still attributes to us before this post goes live, since a dead code means the
link works and the commission does not. Raised by Gate 1, 2026-10-01. Not changed unilaterally.
