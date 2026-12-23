# Skill: Website

Manage RecruiterGTM website pages. Edit the Next.js repo directly, track all pages and their purpose, and plan SEO strategy.

## How to Invoke
`/website` followed by what you need — new page, page update, SEO plan, etc.

## Website
- **Domain:** recruitergtm.com
- **Built with:** Next.js (App Router) + Tailwind, in `projects/website-nextjs/`. Hosted on Vercel; pushes to `main` auto-deploy.
- **Lovable is RETIRED (2026-07-15, per Reyhan: "I never use Lovable anymore").** Never write Lovable prompts; make changes directly in the repo. Routes live in `app/<slug>/page.tsx`, shared views in `src/views/`, redirects in `next.config.mjs`, sitemap in `app/sitemap.ts`.
- Changing a page's URL = `git mv` the route dir + permanent redirect from the old slug + sitemap update + grep for internal links.

## Deploying — `vercel deploy --prod` alone does NOT make anything live (found 2026-10-06)

**Read this before any deploy.** The setup is counter-intuitive and a prod deploy silently goes nowhere.

| Thing | Value |
|---|---|
| Project this repo is linked to (`.vercel/project.json`) | **`website-nextjs`** (`prj_L1pH8nItMuQlxqvtiSRR9nropP0C`) — has NO custom domain |
| Project the domain is *assigned* to | `recruitergtm-website` (`prj_OQp4nTcMixCwpMN10z4oBebmuqfv`) — its own production is months stale and serves nothing |
| What actually serves `recruitergtm.com` | an **alias pinned to one specific `website-nextjs` deployment** |

So the live site is a `website-nextjs` deployment that somebody aliased by hand. `vercel deploy --prod` creates a
new production deployment and moves the `website-nextjs-five-iota.vercel.app` alias, and **the real domain does
not follow it.** The deploy looks completely successful and the site does not change.

**The two-step that actually publishes:**
```bash
cd projects/website-nextjs
vercel deploy --prod --yes                 # note the returned deployment URL
vercel alias set <that-deployment>.vercel.app www.recruitergtm.com
vercel alias set <that-deployment>.vercel.app recruitergtm.com
```
Both domains, every time — `recruitergtm.com` and `www` are aliased separately and setting one leaves the other
on the old deployment.

**Before the alias, diff the new deployment against live.** Deploys go from the WORKING TREE, not from committed
state (that is why several live pages are untracked in git), so whatever is sitting uncommitted goes out too.
Curl the same path list against `website-nextjs-five-iota.vercel.app` and `www.recruitergtm.com` and confirm every
existing page returns the same status, so the only difference is the page you meant to add. On 2026-10-06 the tree
also held three pages the content register still called "GATED, awaiting approval" — all three were already live,
so the register was stale, but a deploy would otherwise have published unapproved work.

**Unpublished pages sit in the tree (checked 2026-12-09).** `app/case-studies/` + `src/views/CaseStudiesB1.tsx` are untracked and NOT live (404), and `app/sitemap.ts` lists `/case-studies`. A deploy straight from the tree publishes them. Until Reyhan approves that page, deploy from a copy without them: rsync the project to the scratchpad (exclude node_modules/.next/.git), delete those two paths and the sitemap line, `vercel deploy --prod --yes` from the copy, run a page-by-page text diff of every `app/**/page.tsx` route against live, then alias.

**Rollback is one command.** Record the current target first (`vercel inspect https://www.recruitergtm.com` →
the `url` field), then re-alias both domains back to it.

**Worth fixing properly at some point:** either move the domain onto the project this repo is linked to, or
re-link the repo to the project that owns the domain. Until then the alias step is mandatory and easy to forget.

## Design Inspiration
Layout/component patterns worth borrowing (systems, not branding) live in `design-inspiration.md` — read it before any new page or redesign for recruitergtm.com or Pulse Recruit. First entry: hikmahaiagency.com (interactive funnel-viz hero, contextual colour system, proof density). Add a numbered entry whenever Reyhan flags a design he likes.

## Locked Rules

### A. Page build rules

- A0. (2026-12-16) **"Blog" and "resource" mean the same thing** when Reyhan says them: every post under `/blog/*` and every guide/playbook/lead-magnet page listed in `src/data/library.ts` is a resource. Any audit, refresh or checklist he asks for on "blogs" covers the whole library, and vice versa.
- A1. (2026-09-29) **No prompts, for Lovable or anything else.** Pages are written directly in the repo. There is nothing to "save a prompt" for — the route file IS the record.
- A2. **The repo is the page register.** Routes in `app/<slug>/page.tsx`, the shipped list in `app/sitemap.ts`. Read those to find out what is live; never trust a hand-typed page list, including the one further down this file. Record a page's downstream connections (webhook → Slack / Attio / n8n / beehiiv) in a comment next to the `WEBHOOK_URL` in its view, so it travels with the code.
- A3. Save BEFORE the page is shipped, not after — easier to capture intent at the time of build than reconstruct later.
- A4. (2026-07-13) Every resource/guide/lead-magnet page includes the main site Header (`src/components/Header.tsx` in `projects/website-nextjs/`) at the top so visitors can navigate to the rest of the site. No standalone mini-navs on resource pages — flagged by Reyhan on the newsletter-launch-guide build.
- A5. (2026-07-13) Never put tool pricing on a public page without verifying it via web search the same day, and add a "pricing checked [month year]" line under any pricing table.
- A6. (2026-08-02, updated 2026-11-07) Every giveaway/lead-magnet page and blog post, once Reyhan approves it, gets ONE entry in `src/data/library.ts` in the same pass; that single list feeds `/resources`, `/blog` and the `LibraryLinks` block. A new post also needs `<LibraryLinks path="/blog/<slug>" />` before `</main>` — plus the sitemap entry. A page is not "done" until it's listed in the Resource Library. Flagged when `/contentos-breakdown` (then `/linkedin-content-sprint`) went live without a Resources card.
- A7. (2026-10-20) **No resource or blog page ships without a target keyword plus full SEO and AEO optimisation.** Keyword in title (≤60 chars), H1, URL where feasible and first 100 words; the first paragraph answers the core question in 40–60 words (what AI engines quote); question-phrased H2s; 3–5 item FAQ with FAQPage JSON-LD; Article JSON-LD with author + dates; meta description ≤155; openGraph with images; spoke links up to its pillar hub, hub links down to every spoke. One primary keyword per page, never two pages on the same primary. Set by Reyhan: "none of the resource articles should be without the right keywords and SEO/AEO optimizations."
- A8. (2026-10-20) **`/resources` is the single content library, organised by the 5 RecruiterGTM pillars** (AI Layer first, Multichannel Outbound, Content + Authority, ATS + Database incl. sourcing, Productization). Blog is a category inside it; blog URLs under `/blog/<slug>` never change. The flagship hub is `/ai-in-recruitment` (target "ai in recruitment"). See `decisions/log.md` 2026-10-20. Built 2026-11-07: `/resources` is the pillar library with a Blog filter, Blog left the header for the footer, `/blog` stays live as the newest-first index. Still open: `/ai-in-recruitment` does not exist yet, so the AI Layer hub is `/operations-guide`, and Productization has no hub guide.
- A9. (2026-12-10) **Every page on the site will route to ONE funnel landing page that holds Reyhan's VSL + the Scaling Roadmap quiz funnel** (decided with Mo Adris on the 10 Dec call: the site is the trust layer, the funnel page is the decision page). The page is NOT built yet: until Reyhan confirms it is live, leave existing CTAs as they are. Once live, every action CTA points there; the A8 pillar-vs-stage question for `/resources` is still open. Plan: `projects/recruitment-scaling-roadmap/README.md`.


### B. Card display standard (blog + resources) — set 2026-09-16

**Every card on `/blog` and `/resources` carries all five of these. No exceptions, no partial cards.**
Reyhan set this after the Market Pulse card went out with no subheading and looked, in his words, lame.
The Claude for Recruiters card is the reference for what "good" looks like.

| # | Element | Rule |
|---|---|---|
| 1 | **Kind label** | Uppercase, tracked, azure. Says what the thing IS (Outbound / Claude AI / Market Pulse / Case Study). Always present. |
| 2 | **Title** | Barlow Condensed caps. The real title, never truncated in the markup. |
| 3 | **Summary** | 1–3 lines of real prose. **A card with no summary does not go live.** This is the hard one — it is what the Market Pulse card was missing. |
| 4 | **Meta strip — exactly 3 rows** | Label + value. Three, always. Not two, not four. Fixed per card type (below). |
| 5 | **Action** | Explicit verb + arrow: "Read the post →", "Open the playbook →", "Read the edition →". Never a bare "Learn more". |

**The three meta rows, fixed per type:**

| Card type | Row 1 | Row 2 | Row 3 |
|---|---|---|---|
| Blog post | Topic | Published (`4 September 2026`, not `2026-09-04`) | Format (`Article`) |
| Playbook | Topic | Cost | Format (`Playbook`) |
| Guide | Topic | Cost | Format (`Guide`) |
| Market Pulse | Edition | Published | Headline figure |

**Featured variant.** The lead item in a section (currently Claude for Recruiters, and the latest Market
Pulse edition) uses the wide two-column layout: copy left, the same 3 spec rows right. Featured carries
MORE than the minimum, never less. **A section with only one item uses the featured layout, not a lone
card stranded in a 3-column grid** — that is what made the Pulse block look thin.

**Enforce it in the builder, not by eye.** The card function asserts on a missing summary and on a meta
row count that is not 3, so a bad card fails the build instead of reaching the page. Any future card
renderer keeps those assertions.

**Grid rule:** card grids use a page-coloured gap with a per-card hairline
(`background:var(--hall)` + `box-shadow:0 0 0 1px #262629`), never a grid-coloured container background.
Otherwise an uneven last row leaves a dead grey cell — it happened with 13 playbooks in 3 columns.

**Known data gap:** blog posts have no read-time field in `app/blog/page.tsx`, so row 3 is `Article`.
If Reyhan wants read time, add the field at source and it becomes row 3.

### C. The two page buckets — set by Reyhan 2026-09-18

**Every page on recruitergtm.com is either a Core page or a Value page. Decide which before
touching it, because the two are built, reviewed and approved differently.**

#### Core pages — few, heavy, manually approved

The money pages: the homepage and the offer pages. **Reyhan approves every one of these by hand,
every time.** Never batch-approve a Core page, never assume a sibling's approval carries over.

Stays at roughly **5-10 offer pages even if the business triples**, plus the thank-you pages.

**Thank-you pages are Core** (Reyhan, 2026-09-18). They are the last thing a
converting visitor sees, so they get per-page sign-off like any offer page -
never sampled. If this list is growing, something is
being mis-filed as Core — check before adding.

| Route | Page |
|---|---|
| `/` | Home |
| `/outboundos` | OutboundOS offer |
| `/sourcingos` | SourcingOS offer |
| `/contentos` | ContentOS offer |
| `/claude-code-dfy` | Claude Code Ops Manager offer (still needs a real page) |
| `/lisbon-mastermind-2026` | Mastermind |
| `/talentacademy` | Talent Academy offer (renamed from /gtmacademy 2026-09-18) |
| `/call-booked` | Thank-you: call booked |
| `/playbook-thank-you` | Thank-you: playbook |
| `/newsletter/thanks` | Thank-you: newsletter |

Core pages get: bespoke B1 Signal composition (hero + spec panel, gate-board sections, the card
standard), full copy attention, and per-page sign-off.

#### Value pages — many, light, sampled + agent-scored

Blog posts, resources, playbooks, guides, market-pulse editions. **This set only ever grows.**

They must be:
- **Light** — no bespoke per-page layout. One template per type, content slots into it.
- **Cheap to edit** — changing the template changes them all. Never hand-tune an individual one.
- **SEO/AEO-shaped in the content**, per `.claude/skills/seo-engine/PLAYBOOK.md`.

**The approval protocol (this is the part that matters):**
1. On a site-wide change, Reyhan reviews **2–3 Value pages** of his choosing and approves those.
2. Every remaining Value page is then **scored by QC agents against the approved ones** before it
   goes live. His approval of the sample stands in for the rest ONLY because the agents have
   verified the rest match.
3. **Never ship an unscored Value page on the back of a sampled approval.** If the agents cannot
   score a page, it does not go out, and Reyhan is told which one and why.

Scoring runs the existing two gates, comparing each page against the approved sample:
`contentos-gate-editorial` (writing score, must be ≥90) and `contentos-gate-seo` (100% of the
pre-publish checklist). Structural parity is checked too: same template, no broken images or
links, no empty content slots, card standard intact (section B).

#### Why the split exists
Core pages carry the offer and convert, so they earn per-page attention and manual sign-off.
Value pages carry the SEO/AEO surface and scale into the hundreds, so they earn a template and an
automated gate. Treating a Value page like a Core page wastes Reyhan's review time; treating a
Core page like a Value page ships an unreviewed money page.


### D. One CTA per page — set by Reyhan 2026-09-18

**Every page closes on exactly one ask.** Never a bespoke "Book a Call" block with the shared
footer CTA stacked underneath it — that asks the visitor twice in a row.

Two shapes are allowed. Pick one per page:

1. **Footer CTA (the default).** The page has no closing CTA section of its own. It passes its
   own wording into the shared block so the ask still speaks to that page's engine:
   ```tsx
   <Footer
     ctaTitle="Want this built for you?"
     ctaSubtitle="We build and run SourcingOS for recruitment agencies…"
   />
   ```
2. **Bespoke closing block + `<Footer hideCTA />`.** Only when the closing section carries real
   content the footer CTA cannot — a comparison table, a benefits grid, a pricing breakdown.
   `/outbound-os` and `/gtmengineerplaybook` are the two pages that earn this.

Zero CTAs is correct for index pages (`/blog`, `/resources`), confirmation/thank-you pages, and
`/start-pilot` — a booking page pointing at booking is circular.

A long content section that merely *contains* a booking link is NOT a CTA block (the homepage's
"Three ways to work with us" pricing table ends in a "Book a call" link and is fine). A CTA block
is short and exists to ask.

**This is enforced, not just written down.** `scripts/align-audit.js` counts CTA blocks per page
and fails any page with more than one, reporting e.g.
`2 CTAs -- page must close on one: Want this built for you? + the footer CTA`.
Run the gate before any page goes live.

#### How this was found
Sixteen pages shipped with two — all nine blog posts, `/clay-x-claude-code-for-recruiters`,
`/market-pulse`, the three playbook editions, `/gtmengineerplaybook` and `/outbound-os`. The
earlier fix to the four guide pages only fixed the guides; nobody checked the rest until Reyhan
asked "have you checked if all of these have one CTA section at the bottom or two?"


### E. One content box site-wide — set by Reyhan 2026-09-28

**Every page is 1280px of content inside a 26px gutter. Three rules have to agree on that,
and they are easy to break one at a time.**

| Where | Value |
|---|---|
| `tailwind.config.ts` → `theme.container` | `padding: "1.625rem"`, `screens: { "2xl": "1332px" }` — **no other breakpoints** |
| `.b1-page .wrap` (in all 7 `src/styles/*.css`) | `width:100%;max-width:1332px;margin:0 auto;padding:0 26px` |
| `.b1-layout .container` (`b1-layout.css`) | `max-width:1332px; padding-left:26px; padding-right:26px` |

1332 total minus 26px each side = **1280 of content**. That is the number to preserve; 1332 is
just the arithmetic.

- **Never reintroduce the intermediate container breakpoints** (`sm`/`md`/`lg`/`xl`). They are
  what made the header 1400px while the page content was 1280px, so the nav sat 60px wider than
  everything under it, and at a 1280px viewport the content ran edge to edge with no margin.
  Capping only at `2xl` keeps the container fluid below that and identical to `.wrap`.
- **Change all three together or none.** A width change in one place silently desynchronises
  the header from the body, which reads as "the site looks slightly off" and is very hard to
  spot by eye.
- **Verify with geometry, not by looking.** Measure `header .container` and the page's content
  host at 1512 / 1440 / 1366 / 1280 and assert the left offsets are equal. Then run
  `scripts/align-audit.js` at 1200 / 1600 / 2000 (it is a browser script — inject it via
  Playwright `add_script_tag` and call `window.b1AlignAudit()`; it does not run under plain node).

#### Two traps in the same area

- **`bg-white` does not work on a `.b1-layout` page.** `b1-layout.css` rewrites it to the card
  colour with `!important` to neutralise light-theme leftovers. Anything that genuinely needs a
  light ground (e.g. a logo chip) needs its own class — see `.logo-chip`.
- **Tool logos need a light chip.** The marks are a mixed set: square icons, wide wordmarks
  (Stardex 160×37, SalesQL 132×28) and one with a dark ground baked in (n8n). On the bare ink
  page the dark ones vanish and the wordmarks are unreadable crushed into a square. Use
  `.logo-chip` (58×42 light tile, 46×30 `object-fit:contain` image).

#### How this was found
Habib's website testing report, 20 Sep 2026: "the site has very small left and right margins on
a 14 inch laptop screen." He was right, and it was worse than cosmetic — at 1280px the content
touched both edges, and on the homepage the nav had never lined up with the page beneath it.


### F. Article template for every resource page — approved by Reyhan 2026-12-19

**Every Value page (blog post, guide, playbook, tool) uses one template.** Dark header and title
area, off-white `#FAFAF7` reading area, dark footer. This is the one approved exception to the
dark-theme rule in CORE. The homepage and offer pages stay dark.

- F1. **Use the shared pieces, never a custom layout.** `src/components/article/ArticleLayout.tsx`
  (page shell), `src/components/article/Kit.tsx` (Figure, DataTable, Compare, Flow, Bars, Stats,
  Cards, Prompt, Video, Shot, Faq and the rest), `src/styles/article.css`. Never wrap a resource in
  `b1-layout`: its `section > *` rule stretched text to 1,280px, which is why posts were hard to read.
- F2. **Text column 680px, figures up to 988px.** Paragraphs 1 to 3 sentences, about 25 words.
- F3. **Order on the page:** title, one-line summary, hero visual, short answer (40 to 60 words),
  three takeaways, sections with a contents menu, FAQ, one closing CTA, related resources (automatic).
- F4. **A visual about every 250 to 300 words, made from the page's own facts.** Bars only for real
  numbers, Flow only for a real sequence. Never invent a number to fill a figure.
- F5. **Real screenshots beat diagrams when proof exists.** Caption says what it shows. Hide names,
  emails and client data first.
- F6. **The page must be in `src/data/library.ts`** or the build fails on purpose (this feeds the
  related block, the listing and the sitemap).
- F7. **Reference page:** `/blog/full-cycle-recruiting`.
- F8. (2026-12-21) **Members and clients on a resource page: niche, plus location if needed, never a name**, unless
  Reyhan has published their case study (e.g. Patrick Schildmann). Same rule as `seo-engine` E2.
- F9. (2026-12-21) **After changing a claim or headline, search the page's `page.tsx` as well as its content file.** Titles
  and descriptions Google shows live there. The "$500k/Year" claim survived in a description after the headline changed.

## Building a page

1. Decide the bucket first — Core or Value (section C). It changes how the page is built and approved.
2. Write it in the repo: `app/<slug>/page.tsx` for the route + metadata, the view in `src/views/`.
3. Match an existing page rather than inventing a composition — `/outboundos` and `/sourcingos` are the current reference for an offer page.
4. Never hardcode colours or fonts. Use the design tokens; the dark RecruiterGTM theme is the default (see CORE).
5. Close on exactly one CTA (section D) and keep the one content box (section E).
6. Add it to `app/sitemap.ts`, and to `/resources` if it is a resource or lead magnet (A6).
7. Changing a live URL = `git mv` the route dir + permanent redirect in `next.config.mjs` + sitemap update + grep for internal links.

## Pages — reference notes

> **Not a live inventory.** `app/` and `app/sitemap.ts` are authoritative; the site has far more
> routes than the handful noted here. These are just pages with context worth remembering.

### /start-pilot
- Form for leads wanting to start a managed pilot
- CTA: "Start Pilot Now"
- Webhook: Slack #client-onboarding + Attio update

### /claude-for-recruiters
- Free guide with 4 live Claude demos for recruiters
- CTA: Join Skool + Subscribe Newsletter

### /case-study/patrick-schildmann
- Case study landing page with Tella video embed
- Patrick Schildmann, Patrick Michaeli GmbH, Germany
- Finance & accounting recruitment

---

## SEO Strategy (Planned)
- Service pages: /outboundos, /sourcingos, /contentos
- Case study pages: /case-study/[name] (one per client)
- Resource pages: /claude-for-recruiters, future guides
- Blog/content: TBD
