# SEO Engine Skill

Plan, write, publish, and optimise SEO content for RecruiterGTM and retainer clients (currently April Ben-Sabat / IC&A). Multi-tenant.

**Core mission:** get our content cited by AI engines (ChatGPT, Perplexity, Claude, Google AI Overviews / AI Mode) — that is the PRIMARY target — while also ranking in classic Google. One discipline, not two. We don't use the term "AEO"; AI-engine citation is just what modern SEO is. When a formatting or structure decision trades off between classic SERP convention and AI-extraction friendliness, AI extraction wins.

**This skill is a living system.** It gets constantly improved via the Continuous Improvement Loop (bottom of this file) — new research, GSC/citation data, and algorithm/AI-search changes feed back into the Locked Rules. Never treat the current rules as final.

---

## How to Invoke

- `/seo-engine brief [client] [keyword]` → generate a content brief from SERP research
- `/seo-engine write [brief-file]` → write the post from a completed brief
- `/seo-engine gsc-wins [client]` → list "almost-ranking" queries (positions 8-20) to upgrade
- `/seo-engine refresh [client] [slug]` → quarterly refresh of an existing post
- `/seo-engine publish [client] [slug]` → run pre-publish checklist + deploy + IndexNow ping
- `/seo-engine register [client]` → show current state of the content register
- `/seo-engine improve` → run the Continuous Improvement Loop: research sweep + performance review → proposed rule changes
- `/seo-engine metrics [client]` → monthly hybrid metrics run: automated Ahrefs AI-citation counts + screenshot-assisted ChatGPT/AI Overviews checks + GSC/GA4 → scorecard
- **Department running → the `seo-council` skill** (`/seo-council status|weekly|monthly|deploy|decide`): 5 member agents + 2 QC gates run organic search for RecruiterGTM, output to Slack #recruitergtm-seo + Pulse. It supersedes `/seo-engine metrics` for RecruiterGTM. This skill keeps the HOW (briefs, writing, gates, rules).

**Always read `clients/[client-id].md` FIRST** before any work. Voice, pillars, CMS, deploy method, ICP all live in the client config.

**The per-post checklist is `post-sop.md`** — 7 phases, brief → write → review → technical → publish → packet distribution → track/refresh. Every post follows it top to bottom; it is the operational expansion of the Locked Rules below.

**The glossary is `glossary.md`** — plain-English definitions of every SEO term used in this Playbook (DR, KD, TP, CTR, CPC, backlinks, indexing, schema, AI citation, etc.), each with a RecruiterGTM-specific use case, plus the RecruiterGTM Backlink Guide (how we build links at DR 0.1). Read it first if the terminology is new; keep it current as new terms enter the workflow.

**The competitor + backlink research is `competitor-and-backlink-research.md`** — live-Ahrefs analysis of RecruiterGTM's competitors (business vs search fronts), the winnable keyword landscape, and the backlink-potential map across Reyhan's real relationships (Clay/Instantly/HeyReach DR 71-79, Benjamin Mena/Mark Whitby DR 27-30) + the LinkedIn factor. Read before any competitor-positioning, keyword-priority, or link-building decision. Refresh quarterly.

**The RecruiterGTM Keywords Bank is `keywords-bank.md`** — the master target list for the informational engine (recruitergtm.com), every term a live-Ahrefs winnable (KD ≤ ~10) ICP-relevant keyword, organised by the 4 pillars, tiered by priority, mapped to existing-vs-new pages, with a recommended first-10-post build order. The Monday plan draws from here. Commercial "best ATS/CRM/tool" terms are reserved for the (not-yet-built) Pulse Recruit bank.

**The SEO model to copy is `seo-model-and-inspiration.md`** — who already wins recruitment-niche organic search (Recruiterflow DR 76 / 28k visits, Happlicant, Pin, Leonar, Manatal, etc.) and the replicable product-led template (best-for / alternatives / vs / pricing / free-tool pages that rank with ~no backlinks). Defines the three-engine model and the multi-site architecture: informational authority on recruitergtm.com + the tool-SEO template on Pulse Recruit, interlinked. Read before building any commercial/comparison page or the Keywords Bank.

---

## Locked Rules

**A0. Every library page must rank (Reyhan, 2026-12-16).** Every page on /resources has a target keyword, a Rank Tracker entry and at least 2 contextual internal links from other posts. The `seo-council` skill enforces this weekly. A page with no winnable term is flagged to Reyhan (re-angle / merge / gated), never left untargeted.

### A. Process

A1. Never write a post without a completed brief in `templates/briefs/[client]-[slug].md` first. No brief = no post.
A2. Never publish without running the pre-publish checklist (Section: Workflow → Step 3).
A3. Every post is logged in `content-register.md` the moment a brief is started — not after publish.
A4. Posts older than 90 days get reviewed for stat refresh + position check.
A5. Read the client config (`clients/[client-id].md`) before every task. Each client has different voice, CMS, deploy.
A6. Refresh beats net-new: before greenlighting a new post, check whether an existing page covers the topic and upgrade it instead (updating old content averages +106% organic traffic; ~90% of marketers find it more effective than new posts — NP 2026). Every refresh must add original perspective, never a re-hash.

### B. Keyword & SERP

**B0. TERMINOLOGY EXPANSION COMES FIRST — before any keyword is chosen (Reyhan, 2026-09-16). LOCKED.**
Never start from the phrase that happens to be in your head. Start from the *process or concept*, list every
way the industry refers to it, then let the data pick the target. Caught on the fulfilment-process post: the
briefed term "recruitment fulfilment process" had NO qualified SERP (both spellings return warehouse
order-fulfilment hiring pages) while the same concept as **"full cycle recruiting" carries 1,200 US / 1,600
global at KD 1** — a 20x better target for identical content, missed entirely because nobody expanded the
vocabulary first.

  - **B0.1 Build the terminology map before touching Ahrefs.** For the concept, write out every label a
    practitioner might use, across all of these axes:
    | Axis | Example for "delivering a role end to end" |
    |---|---|
    | Plain description | recruitment process, hiring workflow |
    | Industry jargon | 360 recruitment, full desk recruiting, full cycle recruiting |
    | Agency-side term | job order fulfilment, sourcing to placement, req to placement |
    | Lifecycle framing | recruitment lifecycle, end-to-end recruitment, order to fill |
    | Ops / documentation framing | recruitment SOP, process mapping, process documentation |
    | Regional variant | UK "360 recruitment" vs US "full cycle recruiting" |
    | Spelling variant | fulfilment / fulfillment, organise / organize |
    | Adjacent discipline | recruitment operations, talent delivery |
    Aim for **20-30 candidate terms minimum.** Cheap to generate, and the miss is expensive.

  - **B0.2 Run the whole list through `keywords-explorer-overview` in one or two batched calls**
    (`select: keyword,volume,global_volume,difficulty,cpc,parent_topic`). Batch it — per-keyword calls waste
    units. Then expand the top 2-3 survivors with `keywords-explorer-matching-terms` to surface the
    question-intent cluster ("what is X", "X meaning", "X definition"), which is where AI-search citations
    are won.

  - **B0.3 Pick on the cluster, not the single term.** Score each candidate on: total cluster volume ·
    KD · how exactly it names OUR content · whether the searcher is our ICP. A term with 1,600 global at
    KD 1 beats one with 100 at KD 12 every time, but a high-volume term whose searchers are in-house TA
    rather than agency owners is worth less than its volume suggests — say so in the brief rather than
    silently optimising for the wrong reader.

  - **B0.4 `parent_topic` is a consolidation signal.** When several candidates share a `parent_topic`,
    Google already treats them as one topic — target the parent and cover the variants in-body, do not
    write separate posts.

  - **B0.5 The brief records the terminology map, not just the winner.** List every term tested with its
    volume and KD, including the zeroes, and one line on why the winner won. That table is what stops the
    next person re-running the same research, and what proves the choice was made on data.

  - **B0.6 A term that fails the CORE copy rules is not usable even if it wins on volume.** Example:
    "full desk recruiting" (150/mo, KD 0) cannot be a target because CORE bans "desk" in our copy. Note it
    in the map as tested-and-rejected, with the reason.

B1. Brief MUST include: target query, search volume, KD, intent, top 3 SERP competitors, dominant format, content gap, word-count target.
B2. Match the dominant SERP format. If page 1 is listicles, write a listicle. If page 1 is comparison tables, lead with a table.
B3. Word count ≥ median of top 5 SERP results (within 10%). Going significantly shorter loses; going 3x longer wastes effort.
B4. Never target KD > 40 on a domain under DR 25. Pick winnable battles. Use long-tail until DA catches up.
B5. Search intent first. A "best X" query is commercial, not informational — the post structure is different.
B6. Never judge a keyword on volume alone (94.7% of keywords get ≤10 searches/month — NP 2026). Weigh intent + our topical authority + whether an AI Overview already owns the SERP.
B7. Every brief lists 2-3 conversational/question phrasings of the target query ("How do I…", full-sentence prompts). AI search runs on natural language, not compressed keyword strings.
B8. Check explicit list-intent before committing to listicle format: queries that explicitly ask for a set of options ("best X", "top X", "X tools") get 5.3x more listicle results in the SERP than queries that don't — flag list-intent in the brief as its own signal, not inferred only from what page 1 currently looks like. (KI 2026 — growth-memo.com/p/has-google-demoted-listicles)

### C. AI Search Citation (part of SEO — never call it "AEO")

C1. First paragraph = 40-60 word direct answer to the query. This is what AI engines extract.
C2. Every H2 leads with a 40-60 word answer before expanding.
C3. One citable stat per 150-200 words with source link/attribution.
C4. FAQ section (3-5 Qs) + FAQPage schema on every post.
C5. Tables over paragraphs for comparisons. AI parses tables cleanly.
C6. No fluff intros. Never write "In this article we will explore..." — AI skips it, humans bounce.
C7. Semantic chunking: bullets, numbered lists, short paragraphs. AI engines extract these.
C8. Frame H2s as conversational questions where natural ("How do recruiters automate sourcing?") — matches how people prompt AI engines (NP 2026).
C9. Original data is the citation magnet: every post carries at least one first-hand number, client result, or tested verdict competitors would have to cite us for. AI engines cite source material, not summaries.
C10. Comparison posts give explicit verdicts ("Best for solo agencies", "Best budget option") with stated evaluation criteria — the format LLMs lift into answers.
C11. Brand entity consistency: describe the client with the same one-liner and terminology everywhere (site, LinkedIn, guest posts, directories). LLMs learn entities from cross-platform consistency.
C12. Self-contained passages: every section must survive the "lift test" — pulled out alone, it still carries the entity, the context, and the claim. Single subject per paragraph; split multi-topic paragraphs. (MK 2026 — retrieval happens at passage level, not page level.)
C13. Single-URL completeness: a post answers "what is it / who's it for / how to choose / what it costs" in ONE URL — top-cited URLs do all four. (KI 2026)
C14. Freshness is a citation factor, not a nicety: content updated within 30 days earns ~3.2x more AI citations; visible dateModified required. (KI 2026)
C15. Review & recommendation-signal engineering: actively shape third-party review/testimonial language (G2, Capterra, Skool, Trustpilot, LinkedIn recommendations) so it reads as a SPECIFIC recommendation ("best for solo recruitment agencies") not generic praise — LLMs weight recommendation-phrased reviews as citation/ranking signals, not just on-page tweaks. Give reviewers a light prompt: use case + who it's for + outcome. Off-page recommendation language is a citation lever the page itself can't provide. Generic positive sentiment alone does NOT reliably move citations — some data shows a negative correlation between brand sentiment and citation rate — so the lever is recommendation-phrased SPECIFICITY, not review volume or star rating. (Reddit AEO-agency thread 2026-08-14 — Marina/Edge Studio; comment 3 earned-media signals; sentiment finding: NP 2026 — neilpatel.com/blog/ai-visibility-myths-data/)
C16. Citation-source targeting (makes C9/AS operational): each metrics cycle, pull the SPECIFIC third-party domains/pages AI actually cites for our category's key prompts (Ahrefs Brand Radar cited-domains/pages + manual prompt checks) into a Citation Source Target list. Score each candidate on Solis's 6-dimension framework — Citation Influence, Brand Association Potential, Marketing Alignment, Business Value, Strategic Durability, Expected Effort — and work the top-scored targets first, not just the raw cited-domains list (use her worksheet as the scoring template). Then deliberately earn presence there (guest post, listing, directory, mention, review). Distribution stops being generic "post to LinkedIn" and becomes "get into the exact sources the models pull from for our category." (Reddit thread 2026-08-14 — Marina point 2; AS 84-93% external; scoring framework AS 2026 — aleydasolis.com/en/ai-search/third-party-citation-optimization-ai-search/)
C17. Entity / knowledge-graph building (beyond C11 consistency): Organization schema carries `sameAs` to every owned profile, and we pursue structured-knowledge presence (Wikidata, Crunchbase, relevant industry directories) so engines resolve the brand as a KNOWN entity, not just a string. Entity resolution is what lets an LLM attribute a claim to us. (Reddit thread 2026-08-14 — comment 2 entity & semantic SEO)
C18. Self-inclusion in a listicle is not a citation risk when the comparison is real: pages that listed themselves as one option among genuine competitors saw 90.4% YoY traffic growth vs 67.3% for the category benchmark, with ~9x the median gain (186% vs 20%) — n=83 reviewed pages vs 600 controls. What Google/AI engines penalize is a spam-shaped listicle (thin, single-vendor, no real comparison), not honest self-inclusion with substance. Refines the Lens 3 self-promotion warning below. (KI 2026 — growth-memo.com/p/what-makes-a-good-listicle)
C19. Publisher placements beat vendor/brand placements for listicle-format citations: independent publisher/media pages win head-to-head SERP matchups against brand/vendor listicles 54% of the time and carry ~3.5x the median organic traffic (1,977 vs 568) — when working the Citation Source Target list (C16) for listicle-style coverage, a media/publisher placement outranks a vendor-blog placement of the same content. (KI 2026 — growth-memo.com/p/has-google-demoted-listicles)
C20. Technical citation gate — AI crawlers abandon unreliable pages: pages returning 499/timeout responses at a failure rate above ~75% get roughly 18x fewer AI citation events (ChatGPT, Perplexity) than stable pages. Fix with edge caching so AI crawlers get a fast cached response instead of hitting a slow origin. Folded into Wave Review Gate 0 below as a site-level check. (MK/iPullRank — ipullrank.com/page-speed-impacts, published ~Aug 2026; surfaced via search snippets this cycle — ipullrank.com itself is still blocked at this session's network egress, so verify directly against source when access allows.)
C21. Commercial-intent citation economics: on commercial-intent prompts, 82% of AI citations go to third-party pages and only 3% to owned-domain pages — but owned citations, when won, deliver the single strongest visibility lift of any factor measured. Work commercial/BOFU queries (Lens 5) by prioritizing third-party Citation Source Targets (C16) first; don't expect on-page optimization alone to win commercial-intent citations. (NP 2026 — neilpatel.com/blog/ai-visibility-myths-data/, 9M-prompt / 400+-enterprise-brand study)
C22. Engine-specific weighting: the 4 major engines reward different things — Perplexity leans on live retrieval + citations, Claude rewards depth/long-form reasoning, ChatGPT serves the broadest general use cases, Gemini favors native Google-ecosystem signals (schema, GBP, YouTube). Weight per-engine effort in the Metrics Workflow (Step 2b) and distribution choices by each engine's actual reward shape instead of treating all 4 identically. (NP 2026 — neilpatel.com/blog/geo-by-engine/)

### D. Structure

D1. H1 contains primary keyword. Exactly one H1 per page.
D2. Internal links: 1 pillar page + 2 spoke posts minimum.
D3. CTA at end of every post — book a call, join community, or lead magnet.
D4. JSON-LD: BlogPosting + FAQPage on every blog post. Service / Course schema for service pages.
D5. Metadata: title (≤60 chars), description (≤155 chars), canonical URL, OpenGraph tags.
D6. (2026-12-22) **Every RecruiterGTM post is drafted on `.claude/skills/website/article-draft-skeleton.html` and published in the article template (website skill section F).** Paragraphs 1 to 3 sentences, 40 to 60 word short answer, exactly three takeaways, a figure about every 250 to 300 words built from the post's own facts (never an invented number), real screenshots over diagrams when proof exists, one CTA. On publish: `app/blog/<slug>/content.tsx` with `ArticleLayout` + Kit components, an entry in `src/data/library.ts`, a new line in `app/sitemap.ts` (it is hand-kept, and edited pages get today's `lastModified`). The old `blog-post-template.html` is retired (archived 2026-12-22).
D7. (2026-12-22) **Tools in posts:** never recommend or feature Clay; data and enrichment = RecruiterGTM Data (members only, our own product, state its limits, never bare "unlimited") or Prospeo; Apollo is retired. Per CORE.

### E. Voice

E1. Practitioner voice, not consultant. Write like the brand owner has done the work.
E2. Real numbers, real timelines. **Members and clients are described by niche, plus location if needed, never by name** (Reyhan, 2026-12-21, when a member's name came off the ICP post: "keep the rule of just naming niche and location if needed"). Exception: someone with a case study Reyhan has published (e.g. Patrick Schildmann).
E3. British / neutral English.
E4. No AI vocabulary: leverage, delve, crucial, pivotal, landscape, navigate, robust, seamless, ecosystem.
E5. Max 1 em dash per post (per `feedback_em_dashes.md`).
E6. Industry-specific. Every sentence must be specific to the client's niche — if it could apply to "any business," rewrite it.
E7. Match client voice file in `clients/[client-id].md`. RecruiterGTM ≠ April voice.
E8. (2026-12-22) **RecruiterGTM posts use Reyhan's voice interview files where they fit:** `.claude/skills/content-os/reyhan-beliefs.md` (the angle never argues against a FOR row or for an AGAINST row), `story-bank.md` (personal stories only from here, inside their Public status and content-os Section N) and `voice-profile.md` (who he is, his reader). Blog structure (D6) still rules.

### F. Publishing

F1. Update sitemap on publish (or client CMS equivalent).
F2. Run IndexNow ping immediately after deploy.
F3. Manually request indexing in GSC for high-priority pages.
F4. Update `content-register.md` with publish date + initial GSC position (re-check at 14, 30, 60, 90 days).
F5. Measure AI visibility, not just rank: at the 30/60/90-day checks, also spot-check whether the brand/post gets cited in ChatGPT + Perplexity for the target query, and watch branded search volume trend in GSC. Citation in AI answers now matters more than position #1 (NP 2026: AI Overviews hit 30-47% of US desktop searches and cut top-position CTR ~58%).

### F2. When a brief contradicts a Locked Rule, the rule wins and the BRIEF gets corrected (2026-10-06)

Two conflicts surfaced on `executive-search-process-automation`, and both were in the brief, not the page:

- **The brief specified "FAQ ×6" against C4's locked 3-5 cap.** A brief is written by me; the Locked Rules are
  Reyhan's. So the page was cut to 5 and the BRIEF was corrected at source with the reasoning, rather than
  shipping a rule breach or asking him to amend a rule mid-build. Before writing, diff the brief's structure
  requirements against sections B-G and resolve any conflict in the brief first.
- **The brief set a word-count ceiling it had itself argued against.** It said the target was set "by
  single-URL completeness (C13), not by matching competitors" because no usable SERP median existed, and
  then named a fixed 2,400-3,000 range anyway. When there is no median, do not invent a ceiling: state the
  spine and let length follow, and have the editorial gate confirm section by section that nothing is padded
  before raising it. Revised to ~3,900 with an explicit "this is not a new floor for other pages" guardrail.

### F3. A rule you cannot meet honestly is a DISCLOSED exception, never a quiet pass (2026-10-06)

C3 wants one citable stat per 150-200 words. On a 3,900-word page that is ~20-26 placements, and the page had
five genuinely first-hand clusters. The only two routes to a clean pass were inventing numbers or importing
unverified vendor-blog stats, both banned outright by content-os X2 and CORE's preflight rule, which outrank
C3. So the page shipped at ~1 stat per 790 words with the shortfall and the reason written into
`content-register.md`, and the SEO gate was asked to confirm the part of C3 that actually protects us: that no
external stat is asserted anywhere without attribution.

**The pattern to copy:** name the real measured number, name the rule it misses, name the higher rule that
blocks the fix, and record it where the next person will read it. Never pad to hit a density target, and never
report a shortfall as a pass.

### G. Anti-patterns

G1. Never publish under 600 words.
G2. Never keyword-stuff. Primary keyword 3-5 times max, naturally placed.
G3. Never skip the FAQ section — it's the single biggest lever for AI-engine citations.
G4. Never copy competitor content. Original data, original framing.
G5. Pillar guides never appear in the site header nav (RecruiterGTM rule).
G6. Never recommend a tool without using the affiliate URL (per `feedback_always_use_affiliate_links.md`).

---

## Multi-Tenant Architecture

This skill runs for multiple clients. Each has a config file at `clients/[client-id].md` containing:

- Domain + CMS + deploy method
- Voice notes (with sample posts)
- Niche / ICP / buyer persona
- Pillar pages (hub & spoke topics)
- GSC + GA access status
- Target keywords (validated, not assumed)
- Brand guidelines (logo, colours, CTA links)

**Current clients:**

| Client | Config | Cadence | Stack |
|--------|--------|---------|-------|
| recruitergtm | [clients/recruitergtm.md](clients/recruitergtm.md) | As needed | Next.js 16 + Vercel CLI |
| april-ben-sabat | [clients/april-ben-sabat.md](clients/april-ben-sabat.md) | 5 posts/month | TBD (intake pending) |

---

## Workflow

### Step 0 — Terminology map (before the brief, per rule B0)

Never open Ahrefs with one phrase. Write out 20-30 ways the industry names this concept (plain description,
jargon, agency-side term, lifecycle framing, ops framing, regional and spelling variants, adjacent
discipline), batch them through `keywords-explorer-overview`, expand the top survivors with
`keywords-explorer-matching-terms`, and pick on total cluster volume + KD + ICP match. The full terminology
table goes into the brief. See B0.1-B0.6 for the method and the worked example.

### Step 1 — Brief (every post starts here)

Use the template at `templates/content-brief.md`. Save the completed brief to `templates/briefs/[client]-[slug].md` BEFORE writing. The brief is non-negotiable — it's where ranking is decided.

Brief must include:
- **The terminology map from Step 0** — every term tested, with volume + KD, including the zeroes, and one line on why the winner won (B0.5)
- Target query + 3-5 secondary keywords
- Search volume + KD (from Ahrefs/SEMrush/keyword tool)
- Intent (informational / commercial / transactional)
- Top 3 SERP competitors (URL + word count + format + angle)
- Content gap we're filling (what nobody on page 1 covers)
- Word-count target (SERP median ±10%)
- Format (listicle / guide / comparison / case study / contrarian)
- Pillar page link + 2 spoke internal links
- Primary CTA
- 3-5 stats with sources

### Step 2 — Write

Follow Locked Rules (Voice, Structure, AI Search Citation). Match brief format. Hit word-count target.

### Step 3 — Pre-publish Checklist

Before deploy, verify every box:

- [ ] H1 contains primary keyword (exactly once)
- [ ] Article format (D6): drafted on the skeleton, 3 takeaways, paragraphs 1-3 sentences, a figure every 250-300 words from the post's own facts
- [ ] Answer paragraph 40-60 words at top
- [ ] Every H2 leads with 40-60 word answer
- [ ] FAQ section: 3-5 Qs + FAQPage schema
- [ ] Internal links: 1 pillar + 2 spokes minimum
- [ ] Word count ≥ SERP median (within 10%)
- [ ] Stats: 1 per 150-200 words + sources cited
- [ ] JSON-LD: BlogPosting + FAQPage validated (use https://validator.schema.org)
- [ ] Metadata: title ≤60ch, desc ≤155ch, canonical, OG image
- [ ] CTA present (exactly one) + affiliate URLs for any tool mentioned; no Clay, no Apollo (D7); members by niche, never by name (E2)
- [ ] On publish: in `src/data/library.ts` + its own line in `app/sitemap.ts`
- [ ] Voice check: no AI vocabulary, ≤1 em dash, practitioner tone

### Step 4 — Publish

Run the publish command from the client config. RecruiterGTM:
```bash
cd [project dir] && vercel deploy --prod
```
Other clients: see their config file.

### Step 5 — IndexNow Ping

After deploy (RecruiterGTM):
```bash
curl -X POST "https://api.indexnow.org/indexnow" \
  -H "Content-Type: application/json" \
  -d '{
    "host": "recruitergtm.com",
    "key": "23383546a937c61170b825616560e5e8",
    "keyLocation": "https://recruitergtm.com/23383546a937c61170b825616560e5e8.txt",
    "urlList": ["https://recruitergtm.com/blog/NEW-SLUG-HERE"]
  }'
```
For April + future clients: provision IndexNow key during onboarding, store in client config.

### Step 6 — Update Register

Append the post to `content-register.md` with: client, slug, target keyword, publish date, word count, pillar link. Re-check GSC position at 14, 30, 60, 90 days.

---

## GSC Wins Workflow

The single highest-ROI move on any site with existing content: find queries ranking position 8-20 and upgrade those pages.

Process:
1. Pull GSC Performance report (last 28 days, all queries).
2. Filter: position 8-20, impressions ≥ 100, CTR < 2%.
3. For each query, check the ranking URL on our site.
4. Open the page. Audit against current SERP top 3.
5. Identify the gap: word count, missing H2, weak intro, no FAQ, stale stats, format mismatch.
6. Upgrade the page (don't write a new one). Re-deploy. IndexNow ping.
7. Re-check position in 14 and 28 days.

Run this monthly on any client with 10+ ranking pages.

---

## Weekly Operating Rhythm (locked 2026-08-07)

The recurring week-by-week system for running SEO. Channel: Slack `#recruitergtm-seo`. Writer: Noroze. Review + publish: Claude. Approvals: Reyhan. All days UK time.

| Day | Who | What |
|-----|-----|------|
| **Monday — Plan** | Claude | Pick the week's posts (backlog + refresh queue + April cadence once live). Produce a BRIEF per post (SERP scan, keyword validation, packet definition: the one citable stat + LinkedIn angle + YouTube yes/no). Post briefs in the channel by EOD. |
| **Tue-Wed — Write** | Noroze | Write from the brief only (no brief = no post), following `post-sop.md` phases 1-2. Self-check against the phase checklists. Drop one Google Doc link per post in the channel by Wednesday EOD. |
| **Thursday — Review** | Claude → Noroze | Same-day review against the Wave Review Framework. Verdict + numbered fix list posted in-thread. Noroze applies fixes same day. Any number not on the verified stats list (in `context/me.md`) gets flagged to Reyhan in the thread — never published unverified. |
| **Friday — Publish + distribute** | Claude → Noroze/Reyhan | Claude builds approved posts on the site (schema, links, metadata), deploys, IndexNow pings, updates the register, and produces the distribution kit (LinkedIn article/post + YouTube description, corrected + ready to paste). Noroze schedules LinkedIn for Tuesday 8am UK; video goes into the YouTube pipeline. Reyhan: manual GSC index request (2 min). |
| **Monthly (1st)** | Automated + Reyhan | `seo-engine-improve` routine (rule updates from the expert panel) + `/seo-engine metrics` run (Ahrefs AI citations automated; Reyhan's ChatGPT/AI Overviews screenshot pass). Output: scorecard + "upgrade next" list → becomes next Monday's refresh items. |

**Standing rules of the rhythm:**
- W1. Default volume: 2 new RecruiterGTM posts/week (Reyhan, 2026-12-18: 1 from the Monday ContentOS run + 1 from the Wednesday Q&A) + refresh items; April at 5/month once her intake lands. Every published post re-enters the Monday plan at its 30-day touch date (C14).
- W2. A post's status is one of: Brief → Writing → In Review → Fixes → Published → Distributed. It is not "done" until Distributed (packet live off-domain, per Phase 6).
- W3. Noroze never invents a number. The verified stats list lives in `context/me.md` (Key Stats). Anything else → ask Reyhan in the thread first.
- W4. Reyhan's only recurring jobs: verify flagged numbers, GSC index requests, film videos, post to his LinkedIn. Everything else runs without him.
- W5. If Pulse gets a blog pipeline (Daniyal build), statuses mirror W2 and the monthly "upgrade next" list lands as Pulse tasks with due dates.
- W6. All drafts live in the shared Drive folder **"Website Content + SEO"** (https://drive.google.com/drive/folders/1Ur22oZudc8vw3syRhzJ3PP-12XVqy7VU · local: `My Drive/RecruiterGTM/Content/Website Content + SEO/`) — one folder per topic packet (`[client]/YYYY-MM <topic-slug>/`) containing separate docs named `Blog — <title>`, `LI Article — <title>`, `YT — <title>`. Briefs in `[client]/_briefs/`. See the README in that folder. Claude pulls drafts from here; Noroze puts everything here — no personal drives. When Daniyal's Pulse organic-content tracker is live (topic entry with Blog/LI/YT statuses per topic), tracking moves to Pulse and each Drive folder maps to one Pulse topic; Drive stays the document store.

---

## Metrics Workflow (`/seo-engine metrics [client]`)

Monthly per-client scorecard. Hybrid by design: engines with an API are automated; ChatGPT and Google AI Overviews are checked by Reyhan with a screenshot protocol (no clean API exists — Reyhan approved this split 2026-08-04). Run on the 1st of each month, same day as the improvement sweep.

### Step 1 — Build the query list
Pull every published post's target query from `content-register.md` + the pillar page keywords. Cap at ~15 queries per client per run (Reyhan's manual time). **Purchase-intent audit (required):** the list MUST include explicit BOFU buying prompts, not only informational queries — e.g. "best recruitment GTM system", "X vs Y for agencies", "is [category] worth it for a small recruitment agency". These are the prompts that sit in closed-won paths; their month-over-month movement IS the visibility-score we report. (Reddit thread 2026-08-14 — Marina point 3.)

### Step 2 — RETIRED 2026-10-21: Perplexity citations
Perplexity is out of the tech stack (Reyhan, 2026-10-21). Do not run `metrics/check_citations.py`. Step 2b (Ahrefs) is the automated citation measure for every engine, Perplexity included.

### Step 2b — Automated: AI citation counts across ALL engines (Ahrefs Brand Radar) — added 2026-08-13
The fastest, no-screenshot way to measure AI-engine citations. Ahrefs' `mcp__ahrefs__site-explorer-ai-responses-count` returns citation counts + distinct cited pages **per engine (ChatGPT, Perplexity, Gemini, Copilot, Grok, Google AI Overviews)** for any domain — ours AND competitors'.

Run per client + top 2-3 competitors each metrics cycle:
`select: chatgpt,perplexity,gemini,copilot,grok,google_ai_overviews`, `mode: subdomains`, current date. Record the per-engine citation + page counts in the scorecard; this is the domain-level AI-citation scoreboard, automated. Use the manual screenshot pass (Step 3) ONLY for the query-level qualitative detail Ahrefs can't give (which competitor is cited *instead* for a specific target query, exact answer wording).

**Baseline (2026-08-12):** RecruiterGTM ≈ 0 citations (ChatGPT 0 / Perplexity 0 / Gemini 0 / AIO 0 / Copilot 2 across 1 page). Automindz (closest content competitor) ≈ 8 total, all near-zero. Reference target: hikmahaiagency.com — a tiny AEO-first agency (DR 3.5, 0 Google traffic) — sits at ~98 citations from ~11 well-structured pages. Lesson: **citation-optimized page structure beats volume.** Grow RecruiterGTM's number every cycle; this is now the headline success metric (per F5).

### Step 2c — Brand-description capture + answer-intent map (added 2026-08-14)
Citation yes/no is not enough — good agencies track HOW the brand is described and where the category conversation actually lives. Two artifacts, maintained each cycle:
1. **Brand-description log:** for the top prompts (esp. the purchase-intent ones), record not just cited y/n but the exact words each engine uses to describe us, and any mischaracterisation (wrong service, wrong ICP, stale claim). A wrong description is a content/entity fix (C11/C17), not a citation loss to shrug off.
2. **Answer-intent map:** a living table of the category's key prompts × each engine's current answer × who's cited instead. This is the map that tells us which prompts to target next and which Citation Source Targets (C16) to earn presence on. Store at `metrics/[client]/answer-intent-map.md`; update, don't rewrite.
(Reddit thread 2026-08-14 — Marina point 1.)

### Step 3 — Manual-assist: ChatGPT + Google AI Overviews
1. Print the numbered query list and tell Reyhan: "Run each of these in ChatGPT (web search on) and in Google. Screenshot each answer (screenshots land in `~/Desktop/Screenshots`), or copy-paste the answer text back here. Say done when finished."
2. WAIT for Reyhan. Never fabricate or infer a result for these engines.
3. When he says done, Read the newest screenshots from `~/Desktop/Screenshots` (or parse pasted text), and record per query: brand/domain cited yes/no, which competitor was cited instead.
4. Any query he skips is logged as `not checked` — never as a no.

### Step 4 — GSC + GA4
- If Google service-account credentials exist in `.env` (`GOOGLE_APPLICATION_CREDENTIALS`): pull positions/impressions/CTR + branded-search trend (GSC), the Search Generative AI performance report (AI Overviews / AI Mode / Discover-AI impressions by page, country, date, device — globally available in GSC as of 2026-08-31, no longer UK-pilot-only) and the AI-referral segment — sessions from chatgpt.com, perplexity.ai, claude.ai, gemini referrers (GA4).
- Until then: ask Reyhan for the headline GA numbers or mark the section `pending API setup`. (GSC 2026 — developers.google.com/search/blog/2026/06/gen-ai-performance-reports)

### Step 5 — Scorecard + register update
Write `metrics/[client]/YYYY-MM.md`: table of query × engine (Perplexity / ChatGPT / AI Overviews / classic rank) with month-over-month movement, the AI-referral + branded-search numbers, and a ranked "upgrade next" list (posts not cited anywhere = first candidates for the refresh workflow). Update `content-register.md` positions. Post the headline summary in chat (or Slack DM if run headless).

### Locked rules for this workflow
- M1. Never fabricate a citation result. Unchecked = `not checked`.
- M2. Screenshot protocol only for ChatGPT + AI Overviews; everything with an API stays automated.
- M3. A post uncited in ALL engines for 2 consecutive months auto-joins the refresh queue (Rule A6).
- M4. Track competitor domains that get cited for our queries — they reveal the format/content gap to close.

---

## Wave Review Framework (`/seo-engine review [drafts]`)

Panel-derived review for draft posts, built 2026-08-05 from the tracked experts' published methodologies (sources in Improvement Log). Review every post through Gate 0 + 5 lenses; each lens is attributed to the coach whose research defines it.

### Gate 0 — Retrieval (Lily Ray + Jose Velez) — site-level, once per wave
- robots.txt allows GPTBot, ChatGPT-User, PerplexityBot, Claude-Web
- Critical content server-rendered; nothing load-bearing hidden in images/PDFs/forms
- Response reliability: key pages don't time out / return 499 for AI crawlers — high failure rates cut AI citations ~18x (C20)
- Fail here = nothing else matters; AI can't cite what it can't read.

### Lens 1 — Extraction (Velez + Patel): the first-50-words test
- Direct standalone answer in the first 40-60 words (the extraction window)
- Every H2 phrased as the question users ask; first sentence under it answers it
- FAQ section + FAQPage schema

### Lens 2 — Passage engineering (Mike King): the lift test
- Run C12 on every section: lifted alone, does it carry entity + context + claim?
- Single-subject paragraphs; clean heading hierarchy
- Query fan-out coverage: does the post handle the related, comparative, and reformulated variants of the target query (an AI engine runs all of them, not just the head term)

### Lens 3 — Citation-magnet format (Kevin Indig + Patel)
- Listicle/comparison format wherever the SERP allows — 59.5% of all AI-cited URLs are listicles (KI)
- Comparison tables carry explicit verdict labels ("Best for solo agencies") with stated criteria
- C13 single-URL completeness check
- Refresh date logged at review time; post enters the 30-day touch cycle (C14). Self-inclusion is fine if the comparison is real and substantive (C18) — what still gets targeted is a spam-shaped, single-vendor listicle with no genuine comparison (LR Dec 2025 warning still holds for that pattern).

### Lens 4 — Trust & evidence (Aleyda Solis + Lily Ray)
- Every stat has a NAMED source; our own data states its methodology
- Author byline + one-line credibility statement (E-E-A-T said plainly, not implied)
- Entity consistency with the rest of the site (C11); entity resolvable off-site via sameAs / knowledge-graph presence (C17)
- At least one first-hand number/result competitors would have to cite us for (C9)
- Recommendation-signal check (C15): is there recommendation-phrased third-party proof for this topic ("best for solo recruitment agencies"), not just decorative testimonials? If none exists, the wave's distribution note names where to earn it (C16)

### Lens 5 — Commercial path (Jose Velez): the closed-won test
- Which buying-journey stage does this post serve? BOFU pages that appear in closed-won paths get citation priority in Velez's system — every wave needs some, never all-TOFU
- Decision-support completeness (AS): who it's best for, trade-offs, alternatives, cost, proof
- CTA + 1 pillar + 2 spoke links

### Wave-level output (not per post)
- Verdict per post: **Publish** / **Fix-then-publish** (numbered list back to writer) / **Re-aim** (brief was wrong)
- Distribution note per post: 84-93% of AI citation weight comes from THIRD-PARTY sites (AS) — so the review lists where each post's core insight should also live (LinkedIn, guest posts, newsletter). On-page perfection alone does not win citations.
- House layer still wraps everything: facts preflight, voice rules (section E), affiliate links, anti-patterns (section G).

---

## Content Brief Template

Lives at [templates/content-brief.md](templates/content-brief.md). Copy and fill before writing.

---

## Schema Templates

### BlogPosting (every post)
```typescript
const jsonLd = {
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  headline: "[Title]",
  description: "[Description]",
  author: { "@type": "Person", name: "[Author]", url: "[Author URL]" },
  publisher: { "@type": "Organization", name: "[Brand]" },
  datePublished: "[YYYY-MM-DD]",
  dateModified: "[YYYY-MM-DD]",
  url: "[Full URL]"
};
```

### FAQPage (every post with FAQ)
```typescript
const faqSchema = {
  "@context": "https://schema.org",
  "@type": "FAQPage",
  mainEntity: [
    {
      "@type": "Question",
      name: "[Question]",
      acceptedAnswer: { "@type": "Answer", text: "[Answer ≤200 words]" }
    }
  ]
};
```

### Organization (site-wide, in layout)
Already deployed to recruitergtm.com. Provision per-client on onboarding.

---

## RecruiterGTM — Pillar Pages (Hub & Spoke)

Built around the 4-pillar framework. Educational guides, NOT service pages. Do NOT appear in header nav.

| Pillar | URL | Target Keyword | Schema |
|--------|-----|---------------|--------|
| OutboundOS | `/outbound-guide` | outbound recruitment strategy | BlogPosting + FAQPage |
| SourcingOS (ATS + Database pillar) | `/sourcing-guide` | candidate sourcing (secondary: talent sourcing). "candidate sourcing automation" belongs to `/blog/sourcing-automation-playbook` (2026-10-20, per the website content audit) | BlogPosting + FAQPage |
| AI Layer (flagship) | `/ai-in-recruitment` | ai in recruitment (was `/ai-native-recruitment-agency`, 301 since 2026-10-20) | Article + FAQPage |
| ContentOS | `/content-guide` | LinkedIn for recruiters | BlogPosting + FAQPage |
| OperatorOS | `/operations-guide` | recruitment agency management system | BlogPosting + FAQPage |

Each pillar has CTA buttons at bottom (Book a Call + See [Service]). Pillar guides target 2,000+ words — cornerstone content at that depth performs ~1.86x better (NP 2026); spokes follow the normal SERP-median rule (B3).

---

## RecruiterGTM — Infrastructure (as of 2026-04-16)

- Blog index at `/blog`, posts at `/blog/[slug]`
- OG image at `/public/og-image.png` (1200x630)
- Organization JSON-LD in `app/layout.tsx`
- All 18 pages have: canonical URL, page-specific OG, JSON-LD
- GSC: Verified domain property. Sitemap submitted.
- IndexNow key deployed: `/public/23383546a937c61170b825616560e5e8.txt`
- Bing Webmaster Tools: pending import from GSC
- robots.txt: all crawlers allowed (GPTBot, ClaudeBot, PerplexityBot, Google-Extended)

---

## RecruiterGTM — Blog Backlog (1 LIVE, 9 REMAINING)

**Published:**
| # | Title | URL | Pillar |
|---|-------|-----|--------|
| 1 | How Patrick Hit 2M LinkedIn Impressions in 90 Days | `/blog/how-patrick-hit-2m-linkedin-impressions-90-days` | ContentOS |

**Backlog (priority order):**
| # | Title | Target Keyword | Type | Pillar |
|---|-------|---------------|------|--------|
| 2 | 5 Recruitment Automation Mistakes Costing You $500k/Year | recruitment automation | Problem-solution | /outbound-guide |
| 3 | The Sourcing Automation Playbook: 30-50 Candidate Conversations/Month | sourcing automation | Playbook | /sourcing-guide |
| 4 | How to Scale a Recruitment Agency to $100k MRR Without Hiring 5 More People | scale recruitment agency | Guide | /operations-guide |
| 5 | Instantly vs HeyReach vs Lemlist: Which Outbound Stack for Your Agency (Clay removed 2026-12-22, no Clay promotion) | recruitment outbound tools | Comparison | /outbound-guide |
| 6 | Why Volume Sourcing Is Dead: The Qualified Enrichment Framework | AI sourcing recruiters | Contrarian | /sourcing-guide |
| 7 | Building a Remote Recruitment Team: 48-Hour GTM Engineer Placement | remote recruitment team | Case study | /operations-guide |
| 8 | Recruitment CRM for Agencies: 7 Setup Mistakes That Waste 10 Hours/Week | recruitment CRM agencies | Listicle | /operations-guide |
| 9 | The Recruitment Content Flywheel: Generate Inbound Clients Via LinkedIn | recruitment lead generation | Framework | /content-guide |
| 10 | AI Twins for Recruiters: Why Your LinkedIn Bot Isn't Working | AI for recruiters | Contrarian | /outbound-guide |

Each of these needs a brief before writing. Old keyword clusters in earlier versions of this skill are NOT validated SERP data — re-research each before brief.

---

## Continuous Improvement Loop

This skill must get better every month. Run `/seo-engine improve` monthly (or whenever Reyhan shares new SEO/AI-search material). The loop:

### 1. Research sweep (external)
Check each tracked source for what's NEW since the last Improvement Log entry:

**Tracked experts (the monthly watch list):**
| Who | Where | Angle |
|-----|-------|-------|
| Neil Patel / NP Digital | neilpatel.com/blog + LinkedIn | Broad data studies, AI-search traffic numbers |
| Jose Velez — Reach AI | linkedin.com/in/zevelez + reach.ai | GEO for B2B SaaS — #1 AI-citation case studies, BOFU-for-AI strategy. Reyhan's friend; posts sporadically but practitioner-grade |
| Kevin Indig — Growth Memo | growth-memo.com | Most rigorous AI retrieval/citation research (1.2M-result sample sizes), weekly |
| Mike King — iPullRank | ipullrank.com | Passage-level optimisation / relevance engineering — how AI reads passages, not pages |
| Aleyda Solis — SEOFOMO | seofomo.com + aleydasolis.com/en | Weekly curated pulse of the whole space + SaaS/ecommerce AI-search frameworks |

**Alternates** (swap in if a tracked source goes quiet): Lily Ray (algorythmic.co — brand signals in LLMs), Bernard Huang (clearscope.io/blog — tool-maker view of AI content readability).

**Also always check:** Google Search Central (algorithm updates, AI Overviews/AI Mode changes, schema support), and anything Reyhan pastes in (podcast notes, courses, threads).

### 2. Performance review (internal)
- Pull the content register: which posts got AI citations / rankings, which didn't
- Diff winners vs losers against the Locked Rules — which rules are earning their place, which are unproven
- GSC: branded search trend + position-8-20 movement since last loop

### 3. Update the skill
- Propose rule changes to Reyhan as a short diff: ADD / CHANGE / RETIRE per rule, each with the evidence
- On approval, edit the Locked Rules in one pass and append an Improvement Log entry (date, what changed, why, source)
- Rules contradicted by our own performance data get retired even if a guru still preaches them — our data outranks external advice

**Cadence:** monthly minimum — automated via the `seo-engine-improve` cloud routine (1st of each month, ~8 AM UK; results DM'd to Reyhan on Slack). Trigger a manual run immediately on: a Google core update, a major AI-search product change (new AI Mode features, ChatGPT search changes), or a post unexpectedly winning/losing citations.

---

## Improvement Log

### 2026-12-01 — Monthly sweep: no rule changes — egress block persists, nothing verifiable in-window

Research sweep since the 2026-11-01 entry. All 6 tracked domains (neilpatel.com, growth-memo.com,
ipullrank.com, aleydasolis.com, seofomo.com, reach.ai/linkedin.com) plus developers.google.com still return
`ENOTFOUND` on direct WebFetch from this session — unchanged from last cycle. Every finding below is
WebSearch-snippet-only; nothing could be opened and read at the source.

**ADDED:** none. **CHANGED:** none. **RETIRED:** none.

**Sources checked with nothing rule-worthy confirmed in-window / access-blocked:**
- Neil Patel / NP Digital — neilpatel.com still blocked. No dated November 2026 post surfaced — only an
  undated "AI/GEO optimization" category page and third-party vendor summaries attributing general claims to
  Patel without a source article to verify.
- Kevin Indig / Growth Memo — growth-memo.com still blocked (5th+ consecutive month). No November 2026 issue
  found; most recent dated primary content located via search is from May/July 2026. Last cycle's unconfirmed
  "Consensus Gap" lead (growth-memo.com/p/the-consensus-gap, claimed 3.7M-citation analysis) still could not be
  reconfirmed this cycle — no search result surfaces the piece directly. Still logged as unconfirmed, not added.
- Mike King / iPullRank — ipullrank.com still blocked. Two Nov 6/13 2026 conference decks ("SEOs Don't
  Actually Do Marketing and It Shows," SpeakerDeck + Tech SEO Connect) reference an iPullRank piece "AI Search
  Is Not a Distraction, It's a Branding Channel" (citing Marie Haynes + Indig Oct 2026 studies) and a claim that
  AI-search referral traffic stays under 1% of total site traffic. Directionally restates existing C19/C21/
  Lens-5 framing (AI search as a branding/awareness channel, not yet a volume traffic driver) rather than
  introducing a new specific numbered tactic — and the deck transcript is garbled/auto-extracted with the
  source article itself unreachable to verify. Not added; worth a direct pull once ipullrank.com is reachable.
- Aleyda Solis — aleydasolis.com + seofomo.com still blocked. Two Nov 6/13 2026 "Technical SEO in the AI
  Search Era in 2026" talks found on SpeakerDeck, but the extracted content is title/intro slides only — no
  tactical substance surfaced to diff against rules.
- Jose Velez / Reach AI — linkedin.com/reach.ai still blocked. Zero findable material this cycle — searches
  for his name/profile returned only unrelated LinkedIn profiles sharing the surname "Velez." Now 5+ straight
  months with nothing confirmable from this source via search.
- Google Search Central — developers.google.com still blocked. No November 2026 blog post found; only the
  existing, undated "AI features and your website" guidance (schema not required for AI Overviews/AI Mode)
  surfaced, which doesn't change any baseline already reflected in the skill.

**Needs Reyhan's decision:**
1. This is now the 5th+ consecutive month all 6 tracked domains (plus Google Search Central) are unreachable
   by direct fetch from this session. WebSearch snippets keep surfacing conference-deck titles and vendor
   summaries but almost never extractable tactical substance (garbled transcripts, title-only slides) — the
   routine is close to structurally unable to do its job this way. Recommend allowlisting neilpatel.com,
   growth-memo.com, ipullrank.com, aleydasolis.com, seofomo.com, reach.ai/linkedin.com, and
   developers.google.com for this session's network policy, or shifting this routine to Reyhan forwarding
   source material directly as it appears.
2. Jose Velez specifically has produced zero findable material for 5 straight sweeps — he posts directly to
   LinkedIn, which this tool can't search into meaningfully. If he's still worth tracking as a source, the only
   realistic path is Reyhan forwarding his posts when he sees them.
3. One unconfirmed lead carried over from last month, still worth a manual check once access is restored:
   Kevin Indig's "The Consensus Gap" (growth-memo.com/p/the-consensus-gap) — would sharpen C16/C21 if the
   figures and date check out as genuinely recent.

### 2026-11-01 — Monthly sweep: no rule changes — network egress block now covers all 6 tracked domains

Research sweep since the 2026-10-01 entry. **No rule-worthy findings confirmed in-window.** This cycle the network
egress block that has been creeping across tracked domains for 3 straight months went from 4/6 to effectively all 6:
neilpatel.com, growth-memo.com, ipullrank.com, aleydasolis.com, seofomo.com, reach.ai/linkedin.com, and — new this
cycle — developers.google.com (Google Search Central itself) all returned `ENOTFOUND` on direct WebFetch. Every
finding below is therefore WebSearch-snippet-only; nothing could be opened and read at the source.

**ADDED:** none. **CHANGED:** none. **RETIRED:** none.

**Sources checked with nothing rule-worthy confirmed in-window / access-blocked:**
- Neil Patel / NP Digital — neilpatel.com blocked at egress (new block; worked in prior sweeps). Search snippets surfaced an NP Digital Fintech AI Visibility Index (68,334 answers, published ~2026-09-14) and a "New AI Visibility Stack: 7 Layers" piece (~June 2026) — both predate this window and would have been catchable in the Sept 1 / Oct 1 sweeps, not new now. No October/November 2026 NP Digital post surfaced.
- Kevin Indig / Growth Memo — growth-memo.com still blocked at egress (4th consecutive month). A search result surfaced a page titled "The Consensus Gap - by Kevin Indig - Growth Memo" (growth-memo.com/p/the-consensus-gap) with a claimed 3.7M-citation analysis, but a second search pass could not reconfirm the figures or a publish date, and the source itself can't be opened to verify. Per the no-invented-stats rule, this is logged as unconfirmed, not added. No dated November 2026 issue found.
- Mike King / iPullRank — ipullrank.com still blocked at egress (4th consecutive month). Nothing dated October/November 2026 surfaced; results were all background on the "Relevance Engineering" framework (named 2025) and an upcoming book, no new numbered finding.
- Aleyda Solis — aleydasolis.com + seofomo.com both still blocked at egress (4th consecutive month). Two candidate pieces surfaced — "The 10 Key Characteristics of AI Search Winning Brands" (confirmed via WP API metadata as published 2026-04-01, too old) and "AI Search Is a 3rd-Party Citation Problem" with a per-vertical third-party-citation breakdown (SaaS 82.3% / finance 79.4% / ecommerce 69.6%, 15 brands/vertical, Google AI Mode + Gemini + ChatGPT) — but its date could only be inferred indirectly (~August 2026) from a third-party repost and an image-upload folder path, not confirmed on the source page itself. Both predate this window on the best available evidence; neither added. Worth a direct pull once the domain is reachable — the per-vertical split would sharpen C21 if the date checks out as recent.
- Jose Velez / Reach AI — linkedin.com/reach.ai still blocked at egress (4th consecutive month). Search surfaced general bio/traction info (Reach AI growth to $1.4M ARR, hiring) but no dated tactical post for this window.
- Google Search Central — developers.google.com blocked at egress for the first time this cycle. Search snippets referenced an October 2026 Search Console AI-feature-controls documentation update and the "Our approach to website controls for Search AI features" rollout, but both trace back to an August 31 2026 global rollout (predates window) with only a secondary source claiming an October 21 "last-updated" timestamp on the doc page — not strong enough to treat as a new, dated policy change without opening the page directly.
- Alternates: Lily Ray (algorythmic.co) — news-only (SEOktoberfest #1 ranking, announced 2026-09-28, predates window); no rule-worthy content. Bernard Huang (clearscope.io/blog) — no October/November 2026 post surfaced; most recent dated items (prompt tracking launch) are from July 2026.

**Needs Reyhan's decision:**
1. The egress block has now widened to all 6 tracked primary domains, including Google's own Search Central for the first time. Three straight months of "domain blocked, WebSearch-only" sweeps is no longer a minor gap — it means this routine cannot verify a single primary source firsthand, which is exactly the condition the no-invented-stats rule exists to guard against. Recommend getting neilpatel.com, growth-memo.com, ipullrank.com, aleydasolis.com, seofomo.com, reach.ai/linkedin.com, and developers.google.com allowlisted for this session's network policy, or switching this routine to Reyhan forwarding each source's posts directly as they appear.
2. Two unconfirmed-but-plausible leads worth a manual check when access is restored: Kevin Indig's "The Consensus Gap" (growth-memo.com/p/the-consensus-gap) and Aleyda Solis's SaaS/finance/ecommerce third-party-citation breakdown — both would sharpen existing rules (C16/C21) if their dates and numbers check out as genuinely recent.

### 2026-10-01 — Monthly sweep: NP commercial-citation economics + engine-specific weighting + iPullRank page-speed gate
Research sweep since the 2026-09-01 entry. Of the 6 tracked sources, Neil Patel/NP Digital had confirmed, dated, in-window material (2 posts); iPullRank surfaced one highly specific, well-evidenced finding via search snippets that predates the window (direct access still blocked — see below) and was judged worth adding anyway given it was never caught in 2 prior sweeps for the same reason. The other 4 sources returned nothing rule-worthy in-window (see below).

**ADDED:**
- C20 — technical citation gate: pages with 499/timeout failure rates above ~75% get ~18x fewer AI citations (ChatGPT, Perplexity); fix with edge caching. Folded into Wave Review Gate 0 as a site-level check. (MK/iPullRank — ipullrank.com/page-speed-impacts, published ~Aug 2026 — predates this window; flagged below under access issues.)
- C21 — commercial-intent citation economics: 82% of AI citations on commercial-intent prompts go to third parties, only 3% to owned pages, but owned citations deliver the single strongest visibility lift when won — prioritize third-party Citation Source Targets (C16) first on BOFU/commercial queries. (NP 2026 — neilpatel.com/blog/ai-visibility-myths-data/, 9M-prompt/400+-brand study, published 2026-09-30)
- C22 — engine-specific weighting: Perplexity rewards live retrieval/citations, Claude rewards depth/long-form reasoning, ChatGPT serves the broadest use cases, Gemini favors Google-ecosystem signals — weight per-engine effort accordingly in Metrics Step 2b and distribution choices instead of treating all 4 the same. (NP 2026 — neilpatel.com/blog/geo-by-engine/, published 2026-09-16)

**CHANGED:**
- C15 — tightened: generic positive sentiment/reviews do NOT reliably move AI citations (some data shows a negative sentiment-to-citation correlation); the lever is recommendation-PHRASED specificity, not sentiment or review volume. (NP 2026, same 9M-prompt study)
- Wave Review Gate 0 — added a response-reliability bullet (499s / AI-crawler timeouts) per new C20.

**RETIRED:** none.

**Sources checked with nothing rule-worthy / access-blocked (not silently skipped):**
- Jose Velez / Reach AI — linkedin.com and reach.ai both still blocked at this session's network egress (3rd consecutive month). No confirmed new material surfaced via search either. Needs either domain allowlisting or Reyhan forwarding his posts directly.
- Kevin Indig / Growth Memo — growth-memo.com is now also WebFetch-blocked at egress (new this cycle — it wasn't flagged as blocked last month). September output found via search (Growth Intelligence Brief #24, "AI Automation Work Router," "AI puts a lid on it," "Managing the AI mandate upward") is about AI-automation ROI and ecommerce brand-visibility trends in AI Mode — outside this skill's content/citation scope. Nothing rule-worthy in-window. Older Indig research on source-overlap/citation science (21K-citation study, March 2026) kept surfacing in search but predates even the first Improvement Log entry, so it was not treated as new.
- Mike King / iPullRank — ipullrank.com still blocked at egress (3rd consecutive month). Beyond the C20 finding above (which predates this window), two other iPullRank metrics pieces surfaced via search ("Beyond Rankings," "From Clicks to Citations") but were dated March–April 2026 — too old to count as new, not added.
- Aleyda Solis — aleydasolis.com still blocked at egress (3rd consecutive month). Her AI Search Optimization Checklist was updated 2026-09-26 to a 12-step structure (presence measurement → readiness diagnosis incl. extractability/entity/third-party citations/commercial data/localization → business-impact validation) — restates/reaffirms our existing C1-C19 coverage rather than introducing a new specific, numbered tactic, so no rule added.
- Google Search Central — checked the 2026-09-24 spam update (routine, no new policy types, doesn't affect us), the new web-multimodal Search Console performance report (image-based search — not yet relevant to our text-content engine), and a VideoObject schema doc update (creator property, interactionStatistic — we don't use video schema). No rule edit.
- Alternates checked briefly since Velez was thin: Lily Ray (algorythmic.co) — news-only this cycle (SEO World Champion title) plus in-progress "inauthentic mentions" research not yet published with specifics. Bernard Huang (clearscope.io/blog) — 2026-09-10 post on content strategy philosophy, no new specific tactic or number. Neither added anything.

**Needs Reyhan's decision:**
1. Tension between two tracked sources: NP's new finding that 64% of AI citations come from "ordinary" pages, not listicle/how-to/comparison content (2026-09-30, neilpatel.com/blog/ai-visibility-myths-data/) sits against the existing C19/Wave-Lens-3 stat from Kevin Indig that 59.5% of all AI-cited URLs ARE listicles. Both are specific, dated, and sourced. No rule change applied — the two may describe different query populations (Indig's sample likely skews toward comparison/list-intent queries where listicles dominate; NP's is citations across all intents) — but it's a large enough data point from a tracked source that it deserves your read before we lean harder either way on listicle format.
2. The network egress block now covers 4 of 6 tracked sources directly (ipullrank.com, growth-memo.com, aleydasolis.com, linkedin.com/reach.ai) — up from 3 last month (growth-memo.com is newly blocked). WebSearch snippets are a workable fallback but weaker: this cycle they surfaced a real but 2-month-stale iPullRank finding (C20) that we might otherwise have added back in August. Worth deciding whether to get these 4 domains allowlisted for the monthly routine, or have Reyhan forward anything notable from Velez/King/Indig/Solis as it appears.

### 2026-09-01 — Monthly sweep: Indig listicle data + Solis citation-scoring framework + GSC AI report goes global
Research sweep since the 2026-08-14 entry. Of the 6 tracked sources, 2 had confirmed, dated, specific new material; Google Search Central had one directly actionable item; 3 sources returned nothing confirmable in-window (see Access note).

**ADDED:**
- B8 — list-intent detection: queries explicitly asking for a set of options get 5.3x more listicle SERP results; brief must flag list-intent explicitly. (KI 2026)
- C18 — self-inclusion in a listicle is not a citation risk when the comparison is real: self-promoting listicle pages saw 90.4% YoY traffic growth vs 67.3% benchmark, ~9x the median gain (186% vs 20%), n=83 vs 600 controls. (KI 2026)
- C19 — publisher/media placements beat vendor/brand placements for listicle-format citations: 54% head-to-head win rate, ~3.5x median traffic (1,977 vs 568) — use this to prioritise within the C16 Citation Source Target list. (KI 2026)

**CHANGED:**
- C16 — citation-source targeting now scores each candidate target on Solis's 6-dimension framework (Citation Influence, Brand Association Potential, Marketing Alignment, Business Value, Strategic Durability, Expected Effort) instead of just working the raw cited-domains list. (AS 2026)
- Wave Review Lens 3 — softened the blanket "no self-promotion in listicles" line: genuine self-inclusion in a substantive comparison is fine (C18); the Lily Ray warning still applies specifically to spam-shaped, single-vendor listicles.
- Metrics Workflow Step 4 — added the Search Generative AI performance report (AI Overviews / AI Mode / Discover-AI impressions by page/country/date/device), which went fully global in Search Console on 2026-08-31 (was UK-pilot-only since June). This is now the automated source for AI-citation impression data, on top of the branded-search-trend proxy. (GSC 2026)

**RETIRED:** none.

**Sources checked with nothing rule-worthy / access-blocked (not silently skipped):**
- Neil Patel / NP Digital — no confirmed in-window post found via search; WebFetch to neilpatel.com/LinkedIn/X was blocked by this session's network egress policy, so a manual/allowlisted re-check is worth doing before assuming a clean month.
- Jose Velez / Reach AI — linkedin.com and reach.ai domains are blocked at the network egress level for this session (not a transient error). Inconclusive, not "nothing new" — needs either domain allowlisting or Reyhan pasting his recent posts directly.
- Mike King / iPullRank — ipullrank.com blocked at egress level; nothing confirmed via search snippets in-window. Also flagged: iPullRank launched 3 new Profound marketplace agents (Citation Gap Engine, Query Fan-Out Coverage Auditor, Explanatory Power Index Audit) just before the window (~Jul 31) — not a rule change, but worth a look next cycle.
- Google Search Central — also checked the Aug 2026 spam update (Aug 18–21, link/ranking spam refresh, no new policy types) and the EEA site-reputation-policy carve-out (Aug 28) — neither changes our practice (we don't do parasite SEO or link spam), so no rule edit.
- Aleyda Solis's SEOFOMO 2026 State of AI Search Optimization report (Aug 30) — industry-adoption stats (98% asked about AI visibility, 69% have budget, 92% tracking citations) support the existing F5 citation-over-rank framing; logged as evidence, no rule edit needed.

**Needs Reyhan's decision:** the network egress policy for this session blocks neilpatel.com, linkedin.com, reach.ai, and ipullrank.com directly (WebSearch snippets only) — 3 of 6 tracked sources can't be fully swept this way. Worth deciding whether to allowlist those domains for the monthly routine or have Reyhan forward anything notable from Velez/King/Patel as it appears.

### 2026-08-14 — Reddit AEO-agency thread → off-page + measurement layer
Reyhan shared a Reddit thread where practitioners (incl. Marina, an AEO strategist at Edge Studio) debated whether paying an agency for AEO is worth it. The consensus: on-page fundamentals (FAQ schema, question headings, entity/snippet work) are DIY-able and are what most "AEO" retainers wrongly resell as a checklist — which our skill already reflects (term "AEO" retired, C1-C14 cover the on-page layer). The genuine agency-grade work they named was all off-page + measurement, which our Playbook under-specified. ADDED: C15 (review/recommendation-signal engineering — reviews phrased as recommendations are citation signals), C16 (citation-source targeting — identify the exact third-party domains AI cites for our category and earn presence there, making the AS/C9 "external weight" rule operational), C17 (entity/knowledge-graph building — sameAs + Wikidata/Crunchbase so engines resolve us as a known entity). Metrics workflow: added Step 2c (brand-description log + living answer-intent map — track HOW we're described, not just cited y/n) and a required purchase-intent audit in Step 1 (BOFU buying prompts tracked month-over-month = the visibility score). Wave Lens 4 gained a recommendation-signal + off-site-entity check. Guardrail held: still no "AEO" branding, still one discipline. Commercial spin-off logged separately to the offers wiki: lead with a productised one-time "AI Visibility Audit" entry offer ahead of the retainer (Marina: an audit beats a $5k/mo retainer before you know your baseline). Source: WhatsApp/Reddit thread pasted by Reyhan 2026-08-14.

### 2026-08-05 — Panel methodology deep-dive → Wave Review Framework
Extracted the concrete evaluation criteria from all 6 tracked experts' 2025-2026 published work and built the Wave Review Framework (Gate 0 + 5 lenses) from them. ADDED rules C12 (self-contained passages, MK), C13 (single-URL completeness, KI), C14 (30-day freshness = 3.2x citations, KI). Key sources: Indig's State of AI Search Optimization 2026 (growth-memo.com — 59.5% of cited URLs are listicles, 30-day recency data), King's chunking + query fan-out guides (ipullrank.com), Solis's AI Search Optimization Checklist + third-party citation research (aleydasolis.com — 84-93% of citation weight is external), Patel's LLM seeding guide (neilpatel.com/blog/llm-seeding/), Velez's LinkedIn system posts, Ray's Substack reflection (crawlability blockers, listicle-manipulation warning).

### 2026-08-04 — Neil Patel 2026 sweep (first entry)

Added rules A6, B6-B7, C8-C11, F5 + pillar 2,000-word target. Reframed skill core: AI-engine citation primary, classic Google alongside; "AEO" term retired. Rules tagged "NP 2026" come from Neil Patel / NP Digital's 2026 content. Key sources if a rule needs re-verifying:

- https://neilpatel.com/blog/seo-dead/ — AI Overviews on 30-47% of US desktop searches, top-position CTR down ~58%; citation > ranking
- https://neilpatel.com/blog/llm-optimization-llmo/ — LLM-friendly formatting, schema as "cheat sheet", citation-magnet content types
- https://neilpatel.com/blog/keyword-research/ — volume unreliability, conversational/prompt research
- https://neilpatel.com/blog/updating-old-content-to-boost-ranking/ — refresh +106% organic traffic
- https://neilpatel.com/blog/aeo-vs-geo-vs-llmo/ — his stance: AEO/GEO/LLMO are one unified discipline (matches our no-"AEO" rule)

His client case (RefiJet, 2026): traditional SEO + AI-citation optimisation together drove +522% top-3 rankings YoY and +2,012% LLM traffic — evidence the combined approach in this skill is the right shape.
