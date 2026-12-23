---
name: seo-council
description: >
  The SEO Council: the agent department that runs organic search + AI-search visibility for
  recruitergtm.com on Ahrefs (Site Audit, Rank Tracker, Brand Radar, GSC, Web Analytics). Invoke for
  the weekly/monthly council run, for "what do I need to do on SEO", for approving or deploying what the
  council proposed, or for any question about organic growth, rankings, indexing, AI citations or links.
  Chairs 5 member agents (seo-technical, seo-performance, seo-strategy, seo-ai-visibility, seo-links)
  behind 2 QC gates (seo-qc-facts, seo-qc-priority). Output: Slack #recruitergtm-seo + Pulse tasks for
  Reyhan and Noroze. Writing posts stays with seo-engine / content-os.
---

# SEO Council - The Organic Growth Department

Built 2026-12-16/17 on Reyhan's instruction: "build a council of agents to run this department", then "have one council skill that manages this organic engine and prompts me of what's needed to be done, we will be setting councils for other departments as well". The pattern every department council copies is in `references/sops/department-council-framework.md`.

The council runs organic search + AI-search visibility for **recruitergtm.com** end to end. Humans keep only what software cannot do (Search Console "Request indexing", approvals, relationship outreach). The **seo-engine** skill still owns HOW a post is briefed, written and gated. This skill owns WHAT the department does each week and who does it.

## How to Invoke
| Command | What happens |
|---|---|
| `/seo-council status` | **Start here.** Prompts Reyhan with what's needed: open decisions, approvals waiting, Noroze tasks overdue, what the last run found. See "Status" below. |
| `/seo-council weekly` | Full weekly run (technical, performance, strategy → both QC gates → Slack + Pulse). Also runs by cron. |
| `/seo-council monthly` | Weekly run + AI visibility + links + monthly scorecard. Also runs by cron. |
| `/seo-council publish <n>` (or Reyhan says "publish 1 and 2") | Takes those posts from `publish-queue.md`: re-runs both content gates on today's copy, fixes banned terms, dead links and unverified stats, builds the pages in the article template (website skill section F: `ArticleLayout` + Kit, `library.ts`, its own `sitemap.ts` line), adds 2+ links in from live posts, shows Reyhan the result, deploys via the website skill on his go, then updates the queue, the register and Noroze's indexing task. |
| `/seo-council deploy` | Executes an approved council change (internal links, retitles, schema) via the website skill's deploy procedure, then posts "links deploy is live" to #recruitergtm-seo and unblocks Noroze's indexing task. |
| `/seo-council decide` | Walks Reyhan through the open decisions one by one, records each in `decisions/log.md` and in the rules below. |

### Status (what Reyhan sees when he asks "what's needed")
1. Read the newest `.claude/skills/seo-engine/metrics/recruitergtm/runs/<date>/brief-final.md`.
2. Pull open Pulse tasks on the Internal retainer whose title starts `[SEO` (`list_tasks`). Split them into: Reyhan's (decisions or approvals), Noroze's (due, overdue, blocked).
3. Read `publish-queue.md` (this week's 2 posts + pace) and `open-fixes.md` (in `.claude/skills/seo-engine/metrics/recruitergtm/`), then "Open Rule Conflicts" and the "First-run backlog" below.
4. Answer in chat, max 10 lines: **You need to: 1) … 2) …** (each with the exact command or button, e.g. "say *go on the link deploy*"), then **Noroze is on: …**, then **The council is doing: …**. Lead with what blocks the most impressions.

### Where things live
- Cloud scheduled tasks: `seo-council-weekly` `trig_014KW9ewcGcHukeB6Yka5wp1` (Mondays 08:00 UK, `CRON_TZ=Europe/London`) and `seo-council-monthly` `trig_01HcTrWXQ4C3T2vGU7T3VcMw` (1st of the month, 08:30 UK), repo `reyhanrecruitergtm/ea`, connectors Slack + Pulse + Ahrefs (connector_uuid `1a11a197-244e-4b0d-ae69-5ca9aab764e0`). **What they do is in `cloud-run.md` in this folder**; edit that file, push, and the next run follows it. Tested from the cloud 2026-12-17: Ahrefs, Pulse and the repo work; www.recruitergtm.com is blocked by the `claude-code-default` network settings until Reyhan allows it (fallback is in step 2). The old `seo-engine-metrics` task `trig_01GA75xDgWjdPrDUV8KnQREq` is switched off. The weekly repo sync (`scripts/weekly-repo-sync.sh`, launchd `com.recruitergtm.repo-sync`, Mondays 07:15 Lisbon) pushes local work before the council runs. They read the website from the LIVE site (sitemap + pages), because the website repo's `main` auto-deploys and is not the working copy.
- Run outputs: `.claude/skills/seo-engine/metrics/recruitergtm/runs/<YYYY-MM-DD>/`. Monthly scorecards: `.claude/skills/seo-engine/metrics/recruitergtm/<YYYY-MM>.md`.
- Ahrefs: project `10219809` (Site Audit, GSC, Rank Tracker: 47 keywords × US + GB), Brand Radar report `01a28164-8a2c-7020-8e3d-ed1f054c82b5`.

**Research this design rests on:** `research/seo-coaches-2026-12.md` (14 recent Neil Patel, Nathan Gotch and Ahrefs YouTube transcripts) and `research/seo-aeo-github-repos-2026-12.md` (marketingskills, claude-seo, geo-seo-claude, GEO paper, llms.txt). Re-read both when changing a member's job.

---

## Locked Rules

### A. Standing principles
- A1. **Every page in the library must rank (Reyhan, 2026-12-16): "all pages must rank otherwise what's the point of having them on our website".** Every page in `src/data/library.ts` has a target keyword in `content-register.md`, a Rank Tracker entry at least 2 contextual internal links from other posts (library cards and the sitemap do not count), and sits within 3 clicks of the homepage. Gotch's technical audit (2026) flags any page with fewer than 6 internal links in total or deeper than 3 clicks; the council uses the same flags. A page with no viable target after a full B0 terminology expansion is flagged to Reyhan for a merge, re-angle or noindex decision, never left silently untargeted.
- A2. **Rank organically first, AI citations follow.** Ahrefs' January 2026 study: 76% of AI Overview citations rank in the top 10. Indexing and ranking work always comes before AI-visibility work on the same page.
- A3. **No number without a source.** Every figure in a council output traces to a named tool call (Ahrefs endpoint + params, GSC pull, a file + line). The fact gate rejects anything else. Unchecked = `not checked`, never a zero.
- A4. **Cheapest capable model, budgeted units.** Data members run on Haiku, strategy on Sonnet. Ahrefs spend per run is stated up front. The plan allows 800,000 units a month and the council budget is **25,000 units per weekly run and 60,000 per monthly run**. Anything bigger is confirmed with Reyhan first (cost-control skill).
- A5. **Nothing deploys, sends or publishes without Reyhan.** Members draft. Code changes (internal links, schema, retitles) are prepared on a scratchpad copy and shown with a diff. The deploy follows `website/SKILL.md` exactly (case-studies stripped, all-route diff, both aliases, IndexNow).
- A6. **Two QC gates on every output, always** (CORE: min two QC agents). `seo-qc-facts` (correctness) and `seo-qc-priority` (does this move the number, is it in scope, is it the right owner). Content changes also pass the existing `contentos-gate-editorial` (≥90) and `contentos-gate-seo` (100%).
- A7. **Owner routing is fixed:**
  - Noroze: Search Console manual actions (Request indexing, URL inspection screenshots), first drafts of briefs and posts, register hygiene the council cannot reach.
  - Reyhan: approvals, deploys, anything touching positioning, prices or client names, relationship outreach for links.
  - Daniyal / Hamza: only if a fix needs app work outside the website repo.
- A8. **Output goes to Slack `#recruitergtm-seo` (C0BMBV1PKHT) and Pulse** (Internal retainer `c66ef5c9-1f4d-4df3-bbdb-13e3813d33de`).
  - Pulse tasks are titled `[SEO W<week>] <action>` and assigned to Noroze (`2d8a7151-3259-4bd5-a3ea-e0f396a77a51`) or Reyhan (`01fadbf8-ce2f-43a1-a2d7-8908b3ac6c11`).
  - Every Slack post is a draft for Reyhan to approve via `slack_send_message_draft` until two clean runs have passed. After that, posts go direct (log the switch in `decisions/log.md`).
- A9. **Never auto-send outreach.** Link-building and citation-source outreach are drafts only (CORE: never send emails).
- A11. **Diagnose before rewriting.** A zero-impression page first gets a URL Inspection (Noroze) for noindex, robots, canonical and "Crawled, not indexed" status. A page is only rewritten once it is confirmed indexable and linked (Gotch, Ahrefs 2026).
- A12. **The AI filter on every keyword (Ahrefs AEO course, 2026).** Before targeting a term, ask "can an AI Overview fully satisfy this searcher?" If yes, the click is gone. Prefer terms that need a tool, template, data or a judgement the AI answer cannot give.
- A13. **Information gain over volume.** Every page carries something a summary cannot: first-party numbers, a real author with credentials, a hands-on verdict. The November 2026 core update hit low-effort "best" and "alternatives" pages built from retrieval with no hands-on use (Gotch's study). Prune or consolidate pages that add nothing before writing new ones.
- A14. **Publishing cadence: 2 new posts a week, prompted every Monday (Reyhan, 2026-12-17; set to a flat 2 on 2026-12-18).** One is the Monday ContentOS post, one is the post written from that week's Wednesday Q&A (ContentOS Q&A routine, Thursdays). Each run reads `publish-queue.md`, reports the pace (new posts live in the last 4 weeks vs 8), and leads Reyhan's DM with the next 2 posts: title, keyword, at most 3 questions only he can answer, and the words to say ("publish 1 and 2"). **Publish finished drafts before writing new ones.** Under 4 ready drafts = also prompt him with a topic and brief to write. Refreshes do not count towards the 2.
- A15. **Every problem stays on the list until it is proven fixed.** `open-fixes.md` is the ledger. Each run re-checks every open row with live data, closes only what is gone, adds new findings, and escalates anything older than 14 days. A ticked task is not proof.
- A16. **Check the indexing tracker before calling a page unindexed.** Zero impressions can mean ranked nowhere, not missing from Google (2026-12-17: 3 of 6 "unseen" pages were already indexed). Every newly published post gets a Noroze task the same week: inspect, request indexing, update the tracker.
- A10. **The council never chases DR.** Ahrefs' 75k-brand study put DR's correlation with AI visibility at only 0.27-0.33, against 0.66-0.74 for brand and YouTube mentions. Link work targets the specific pages AI and Google already cite for our queries (C16), not raw link counts.

### B. Cadence
| When | Members | Output |
|---|---|---|
| **Weekly, Monday 08:00 UK** | technical, performance, strategy | Weekly brief + Pulse tasks |
| **Monthly, 1st working day** | + ai-visibility, links | Monthly scorecard `metrics/recruitergtm/YYYY-MM.md`. This replaces the old `seo-engine-metrics` cloud task, which ran monthly but never had Ahrefs access and still called the retired Perplexity API (switched off 2026-12-17) |
| **On every deploy** | technical only | IndexNow ping + "changed pages not submitted" check |

Cron wired 2026-12-17 on Reyhan's instruction (he skipped the usual two-clean-runs wait). The cloud runs post Slack as DRAFTS until two clean runs have passed (A8).

---

## The Members

| Agent file | Model | Job | Reads | Writes (draft) |
|---|---|---|---|---|
| `seo-technical` | Haiku | Indexing + crawl health. Zero-impression pages, orphans and weakly linked pages (link map from the codebase locally, or from the live site in cloud runs, + Site Audit), schema gaps, sitemap vs library, IndexNow status, non-www duplicates | Ahrefs Site Audit, GSC pages (via Ahrefs), `projects/website-nextjs/` | Request-indexing list for Noroze, internal-link insertion plan (source post → anchor → target), schema fix list |
| `seo-performance` | Haiku | Rankings + traffic. Fills Pos@14/30/60/90 in the register from Rank Tracker, flags GSC queries at positions 2-15 (the fastest wins), tracks movers and losers after Google updates | Rank Tracker (47 keywords × US/UK), GSC keywords/pages, Web Analytics | Register position updates, "upgrade next" list, update-impact note |
| `seo-strategy` | Sonnet | What to write or fix next. B0 terminology expansion for every untargeted page, refresh queue (rule A6), next briefs from the keywords bank, cannibalisation (two pages, one keyword) | Keywords Explorer, keywords bank, register, the other members' findings | Target keyword per page, brief stubs for Noroze, refresh list |
| `seo-ai-visibility` | Haiku | AI-search presence. Brand Radar prompts (our buying-intent prompts), `site-explorer-ai-responses-count` for us + 3 competitors, cited domains/pages → Citation Source Targets, extractability checklist per page | Brand Radar, AI responses count, `metrics/recruitergtm/` | Monthly citation scoreboard, extractability fails, citation-source target list |
| `seo-links` | Haiku | Authority. New/lost referring domains, broken backlinks to reclaim, unlinked brand mentions, the third-party pages AI cites for our category | Ahrefs backlinks / refdomains / broken backlinks / Brand Radar cited pages | Outreach target list with drafted asks (never sent) |
| `seo-qc-facts` | Sonnet | QC gate 1, correctness. Every number traces to a tool result in the run log, every URL resolves, every page named exists | The members' drafts + run log | PASS / FAIL with line-level fixes |
| `seo-qc-priority` | Sonnet | QC gate 2, judgement. Does each action move indexing, rank or citations? Is it in scope, owned by the right person, sized for the week (max 5 tasks for Noroze), free of banned copy and claims? | Drafts + CORE + this file | PASS / FAIL + reordered task list |

### Run order (chair)
1. **Stage 0, shared corpus (once per run):** pull GSC pages (90 days), the Site Audit issue list, Rank Tracker overview, and the internal-link map (codebase when run locally; the live site's sitemap + page HTML in cloud runs). Save them to `metrics/recruitergtm/runs/YYYY-MM-DD/`. Members read this folder and never re-fetch what is there (borrowed from claude-seo's Stage 0).
2. Run technical, performance, then strategy in that order; in a monthly run, ai-visibility and links run in parallel afterwards.
3. Merge into one draft: **Weekly SEO Brief**, max 1 screen, max 5 Noroze tasks + max 3 Reyhan decisions.
4. `seo-qc-facts`, then `seo-qc-priority`. A fail loops back to the member once. A second fail goes to Reyhan with the gate's reasons.
5. Route: Slack draft to #recruitergtm-seo, Pulse tasks created, run log saved, register updated.

### Weekly SEO Brief format (Slack)
```
SEO Weekly - W<nn> (<date>)
Numbers: <GSC clicks / impressions 7d vs prior 7d> · <pages with 0 impressions> · <tracked keywords in top 10 / top 3>
What moved: <1-3 lines>
Publish this week: 1) <post> 2) <post> · pace <n> new in 4 weeks vs 4-8 target · <n> drafts ready
Fixes: <closed this week> closed · <open> open · <over 14 days> overdue
Noroze this week (Pulse): 1) ... 2) ... (max 5)
Reyhan to decide: 1) ... (max 3)
Next up: <1 line>
```

### Severity → timing (from claude-seo)
Critical = this week · High = within 2 weeks · Medium = this month · Low = backlog. Every finding gets a recheck date 30 days out.

---

## First-run backlog (2026-12-17)
0. **Core-update risk audit first:** `/blog/best-ai-tools-for-recruitment-agencies` and `/blog/recruitment-tech-stack-2026` are listicles. Check each one for hands-on evidence (our own use, screenshots, verdicts) before anything else.
1. Internal links into the 6 zero-impression pages and every other library page with fewer than 2 contextual links. Insertion plan → Reyhan → one deploy.
2. Retitle `/claude-code-install` around "how to install claude code" (3,700 US / 8,700 global, KD 5). It is the biggest single opportunity in the library.
3. Register rows + target keywords for the 21 library pages that had none (first-pass targets are already in Rank Tracker, tagged by page).
4. Article/BlogPosting schema on the 12 pages that only carry layout schema, plus the 3 static HTML pages that have none.
5. ~~Brand Radar report + custom prompts~~ DONE 2026-12-17: report `01a28164-8a2c-7020-8e3d-ed1f054c82b5` "RecruiterGTM - AI Visibility (SEO Council)", brand RecruiterGTM/Reyhan Khan + recruitergtm.com, competitor Automindz. 15 prompts (tag `council-2026-12`) in US + GB. ChatGPT and AI Overviews refresh weekly; Gemini, Perplexity, Claude and AI Mode monthly; Copilot custom prompts are not offered (came back `off`).
   Rank Tracker loaded the same day: 47 keywords × US + GB = 94, tagged by page slug.
6. Noroze: Search Console "Request indexing" on the zero-impression pages after the link deploy, not before. Google should find the new links on the same crawl.

---

## Open Rule Conflicts (Reyhan to decide, raised 2026-12-17)
The coach research contradicts three seo-engine Locked Rules. The rules stay as they are until Reyhan decides.
1. **C4 FAQPage schema on every post.** Ahrefs and Gotch found no AI-citation lift from schema, and Patel says Google stopped showing FAQ rich results. FAQ *content* still helps (brand facts, numbers). Options: keep FAQ sections but make the schema optional, or keep everything.
2. **C1/C2 40-60 word answer blocks.** Answer-first is endorsed. Ahrefs explicitly says there is "no requirement to break content into tiny pieces". Options: keep answer-first but drop the word band, or keep the band.
3. **C3 one stat per 150-200 words.** Ahrefs' April 2026 test found "add statistics"-style GEO tactics did not beat untouched pages, and original data wins. Options: replace stat density with "at least one first-hand number per H2", or keep.
