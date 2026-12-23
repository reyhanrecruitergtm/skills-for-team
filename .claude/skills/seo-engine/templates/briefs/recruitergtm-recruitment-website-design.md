# Brief — Recruitment Website Design: Build and Own It Yourself

**Client:** recruitergtm · **Pillar:** OperatorOS (`/operations-guide`) · **Status:** brief ready
**Slug:** `recruitment-website-design` · **Date:** 2026-10-01
**Paired video:** "I Rebuilt My Website With Claude Code (No Developer)" (script built 2026-10-01)

---

## Terminology map (B0.5 — every term tested, including the zeroes)

Live Ahrefs, US, 2026-10-01.

| Term | US vol | Global | KD | Parent topic | Verdict |
|---|---:|---:|---:|---|---|
| **recruitment website design** | **450** | **1,400** | **0** | **recruitment website design** | **WINNER** |
| website redesign process | 250 | 350 | 0 | website redesign agency | secondary, in-body H2 |
| claude code for beginners | 150 | 500 | — | — | secondary, in-body |
| how to build your own website | 1,400 | 2,500 | 0 | website builder | rejected — 3x volume but parent topic is "website builder", generic consumer intent, not our ICP |
| claude code tutorial | 2,800 | 7,800 | 0 | claude code tutorial | rejected — 6x volume, KD 0, very tempting. Searcher is a software developer, not a recruitment agency owner. Same call as 2026-09-30 (took "recruitment automation tools" 600 over "ai app builder" 31k) |
| recruitment agency website | 70 | 250 | 83 | michael page | rejected — KD 83 and the parent topic is a job board brand, so intent is candidates looking for work |
| website for recruitment agency | 20 | 90 | 86 | robert half | rejected — same, KD 86 |
| recruitment website design cost | — | — | — | — | covered in-body (cost H2) |
| claude code web development | 10 | 30 | — | — | zero, wrong ICP |
| build website with claude code | 0 | 0 | — | — | zero |

**Why the winner won:** "recruitment website design" is its own parent topic at KD 0 with 1,400 global,
and the searcher is unambiguously a recruitment agency owner thinking about their site. The two bigger
terms are both traps: "claude code tutorial" (2,800) is developers, and "how to build your own website"
(1,400) consolidates into "website builder", a consumer-software topic. Two sibling terms look on-ICP but
are KD 83-86 because their parent topics are Michael Page and Robert Half, meaning Google reads them as
candidate job-search queries.

**Conversational variants (B7):**
1. "How do I redesign my recruitment agency website myself?"
2. "Can I build a recruitment website without hiring a developer?"
3. "What does recruitment website design cost in 2026?"

**List-intent (B8):** NO. Page 1 is service pages, template galleries and two how-to videos. Format =
step-by-step guide with comparison tables, not a listicle.

---

## SERP scan (live, 2026-10-01, US, top 6)

| Pos | URL | DR | Traffic | Backlinks | Format |
|---|---|---:|---:|---:|---|
| 2 | dribbble.com/tags/recruitment-website | 93 | 641 | 1 | Inspiration gallery |
| 3 | recruiterweb.co.uk | 64 | 238 | 59,694 | Vendor homepage |
| 4 | shazamme.com/recruitment-website-templates-designs | 67 | 470 | 2 | Vendor template page |
| 6 | behance.net/search/projects/recruitment website | 94 | 123 | — | Inspiration gallery |
| 1-block | wave-rs.co.uk, venn.careers, frontlinesourcegroup.com | — | — | — | Agency service pages + one blog post |
| 1-block | 2x YouTube: "How To Create A Recruitment Website On WordPress", "Cheapest & Fastest Tutorial" | — | — | — | Video tutorials |

**Dominant format:** split between vendor service pages and inspiration galleries, plus live video intent.
**Word-count target:** ~1,800. The content competitors are thin (Shazamme ranks #4 on 2 backlinks), so
depth is the differentiator rather than matching a high median.

**People Also Ask (position 5 block) — must be answered in-body or FAQ:**
- What is a recruitment website?
- What website do recruiters use the most?
- What are the four P's of recruitment?  ← tangential, answer briefly or skip
- What is the 80/20 rule in recruiting?  ← tangential, skip

### Content gap
**Every result either sells you the build or shows you pictures of other people's builds.** Dribbble,
Behance and Pinterest show you designs you cannot have. RecruiterWEB, Shazamme, Wave and Venn sell you a
platform or a project. Not one result on page 1 teaches a recruitment agency owner to build and own the
site themselves, and not one mentions what has actually changed in 2026.

**Two live YouTube results on page 1** confirm video intent for this query. Our paired video embeds
directly, with VideoObject schema (post-sop 4.3) — a real structural advantage over the galleries.

**Winnability:** genuinely high. KD 0, and Shazamme sits at #4 with 2 backlinks, so the organic slots are
not backlink-defended. This is the stronger of the two posts on pure ranking odds.

---

## The packet (1.7)

**The one citable stat (first-hand, ours):** a full 51-route rebuild of recruitergtm.com, done in a week
by one non-developer, where the design system swap was **two commits** — the whole re-skin landing through
token values rather than page edits, with **96 pill-shaped elements squared across 39 files while 42
genuine circles were preserved** by a generated codemod.

Supporting first-hand numbers, method-stated:
- all 51 routes verified rendering after the token swap, zero failures
- the brand violet `#8A00FF` measures 3.3:1 as type on dark, so it is a fill colour only
- the content box is 1,280px inside a 26px gutter, and three config files have to agree on it
- the first build attempt invented copy for three pages and was discarded and redone

**Additional verified numbers used in the post** (added 2026-10-01 after Gate 1 asked for provenance —
all three checked out, the brief's list was incomplete):
- **The header sat 60px wider than the page content.** Source: `.claude/skills/website/SKILL.md`
  section E — intermediate container breakpoints made the header 1400px against 1280px of content,
  which is 60px per side. Found via Habib's website testing report, 20 Sep 2026.
- **Three wording failures flagged in already-published copy.** Source:
  `memory/wiki/projects/project_website_redesign_2026.md`, "Gate results — 3 failures, all inherited
  from live copy, NOT introduced" (one banned word, two instances of another, three prose em dashes).
- **A card with no summary fails the build.** Source: `.claude/skills/website/SKILL.md` section B — the
  card function asserts on a missing summary and on a meta-row count that is not 3. Gate 1 first noted this claim had no context for a reader who has not seen our code. The fix added
  context but introduced four NEW technical terms ("function", "renders", "throws an error", "build"),
  which Gate 1 caught on the following pass and rightly called a repeat. Now stated plainly: "A card
  missing one now gets blocked automatically before it can go live." **Lesson: explaining a term is not
  the same as removing the jargon around it.**

**LinkedIn angles:** (a) the real cost of a freelancer-run site is that you stop making changes;
(b) the deploy that said success while the site served the old version.
**YouTube:** YES — embed + VideoObject schema. Page 1 already has video.

---

## Structure

- H1: Recruitment Website Design: How to Build and Own It Yourself (primary keyword, once)
- 40-60 word answer paragraph
- H2s as questions, each opening with a 40-60 word answer:
  1. What is a recruitment website, and what should it actually do? (answers PAA)
  2. What changed in 2026?
  3. Should you build, buy a template, or hire an agency? (comparison table with verdict labels, C10)
  4. How do you redesign a recruitment website yourself? (the 7 steps — the core)
  5. Which design skills and repos do you install?
  6. What does recruitment website design cost?
  7. What goes wrong? (the dos and don'ts table)
- Table: build / template / agency with verdict labels + stated criteria
- Table: the four design skills, what each does, repo
- Table: dos and don'ts, each with the failure that taught it
- FAQ: 5 questions
- CTA: book a call

**Internal links:** pillar `/operations-guide` + spokes
`/blog/recruitment-automation-tools-you-can-build-yourself`, `/blog/recruitment-tech-stack-2026`.
**Affiliate URLs (G6):** none of the named tools have one. The design repos are open source (no affiliate),
Claude Code and Vercel have none on file. Do not fake any.

## Facts preflight
- Approved stats only: 650+ agencies audited · 4yrs / 8yrs. No Skool member count.
- **Costs:** reuse the verified pattern already published on
  `/blog/recruitment-automation-tools-you-can-build-yourself` — "a paid Claude plan: required",
  "hosting, internal or testing: nothing, Vercel's Hobby plan covers personal and internal use",
  "hosting on your commercial site: their paid plan, check Vercel's pricing page for the current figure".
  NO invented figures for Claude or Vercel.
- **Emil Kowalski pack:** credit emilkowal.ski. No install repo is recorded in our workspace — do not
  invent a GitHub URL. The other three repo URLs are verified from the skill files themselves.
- **The GitHub gap is real:** recruitergtm.com source exists only in one local folder with no repo. The
  post teaches "put it in a repo on day one" as a lesson learned, which is honest. Do not imply we have one.
- No revenue promises. No claim that we deliver SEO results for agencies (feedback_no_seo_client_results_claim).
