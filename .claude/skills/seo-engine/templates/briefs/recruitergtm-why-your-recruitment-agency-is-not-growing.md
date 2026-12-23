# Brief — Why Your Recruitment Agency Is Not Growing (RETRO-BRIEF)

**Client:** RecruiterGTM | **Pillar:** OutboundOS (`/outbound-guide`) | **Status:** retro-brief, back-filled 2026-09-17
**URL:** `/blog/why-your-recruitment-agency-is-not-growing` | **Published:** 2026-08-07 | **Refreshed:** 2026-09-17

> Back-filled to close the Rule A1 gap flagged by Gate 2 (`content-register.md` had this logged as
> "retro-brief pending"). The post shipped in August without a brief. This documents what it actually
> targets, measured rather than assumed.

## Step 0 — Terminology map (rule B0)

Every figure Ahrefs, US, pulled 2026-09-17. Blank difficulty = Ahrefs returned none.

| Term | US vol | Global | KD | Verdict |
|---|---|---|---|---|
| **recruitment business development** | **150** | **250** | **0** | Highest in the cluster, but **already claimed** by `recruitergtm-recruitment-business-development-strategy.md` — do NOT retarget this post onto it |
| how to grow a staffing agency | 100 | 200 | – | US-market synonym; worth a body mention |
| how to get clients for recruitment agency | 80 | 250 | 0 | Maps to H2 #1; already covered |
| recruitment agency growth | 50 | 250 | – | Body mention |
| recruitment agency growth strategy | 50 | 50 | – | Thin |
| how to grow a recruitment agency | 40 | 150 | – | Body mention |
| how to scale a recruitment agency | 0 | 20 | – | Dead |
| **why is my recruitment agency not growing** | **–** | **–** | **–** | **The post's own H1 query. No volume data.** |
| how to find clients as a recruiter · how to scale a recruitment agency without hiring · how can a recruitment agency use ai · recruitment agency linkedin business development · how to get inbound leads recruitment agency · how do small recruitment agencies compete · recruitment agency ai tools · recruitment agency plateau · why do recruitment agencies fail · scale a staffing agency · grow recruitment business · staffing agency growth strategies | 0 | 0-10 | – | No measurable volume |

**Honest conclusion:** there is no meaningful organic-traffic play here. The entire cluster tops out at
150/mo, and the single highest term is already assigned to another post. **This post's value is AI-search
citation, not rankings.** It is built as six conversational question H2s, each matching how someone prompts
an AI engine rather than how they type into Google (rule C8). That is the correct strategy for this topic,
and it should be judged on citation, not position.

**Do not retarget.** Unlike the full-cycle-recruiting case, this URL is live and established. Moving it would
cost a redirect for no volume gain, since no better term exists in the cluster.

## Intent
Informational, buyer-adjacent. A boutique recruitment agency owner (solo up to two or three consultants) who
is billing and delivering but has flatlined, and suspects the problem is structural rather than effort.

## Word count + SERP check (item 9) — MEASURED, not waived

Gate 2 correctly pushed back on an earlier draft of this brief that conflated two different facts. Recording
them separately, both pulled 2026-09-17:

1. **Volume:** Ahrefs returns no volume estimate for "why is my recruitment agency not growing."
2. **SERP:** a direct `serp-overview` pull on that literal query returns **an empty result set** — no tracked
   ranking pages at all. So "no qualified SERP" is now a measured fact, not an inference from missing volume.

**Adjacent-term check**, on the term Gate 2 nominated: **"how to get clients for recruitment agency"**
(80 US / 250 global, KD 0 — already this post's H2 #1, and unclaimed by any other post). That SERP is real,
and its composition matters more than its word count:

| Type | Results |
|---|---|
| Forum / UGC | Reddit ×3 (r/Recruitment, r/RecruitmentAgencies), Quora, Facebook group |
| Video | YouTube |
| Social article | LinkedIn Pulse (DR 99) |
| Vendor blog | Loxo (DR 76), Recruiterflow, Recruit CRM |

**Finding:** the SERP is dominated by practitioner discussion, not polished vendor content. Google is serving
Reddit threads above vendor blogs for this query. A word-count median across a mixed forum/blog SERP is not a
meaningful target for a long-form post, so B3 is recorded as **measured-and-not-applicable** rather than
waived-for-lack-of-data. The three comparable vendor blogs (Loxo, Recruiterflow, Recruit CRM) remain
available to word-count if a hard number is ever wanted.

**Strategic read (rule C16):** if we want presence on this query, the lever is earning a place in those
Reddit threads, not out-writing Loxo. Worth adding to the Citation Source Target list.

**This post: 1,847 rendered words.** Clears the G1 600-word floor roughly 3x.

## Content gap we fill
First-party operating data no competitor has: a named funnel from a real OutboundOS campaign (3,456 contacts,
882 accepted, 318 replied, 100 interested), the 98% 18-month placement-retention figure, and the 5-vs-20-person
productivity comparison drawn from 650+ agency audits. Competitors in this space publish advice; this post
publishes numbers (rule C9).

## Internal links
- Pillar: `/outbound-guide`
- Spokes: `/blog/full-cycle-recruiting` · `/blog/recruitment-tech-stack-2026` · `/blog/how-to-hire-a-gtm-engineer` ·
  `/blog/how-patrick-hit-2m-linkedin-impressions-90-days` · `/blog/sourcing-automation-playbook`
- CTA: `/start-pilot`

## Stat sources
- 650+ recruitment agencies audited · 200+ GTM Engineer placements · 98% still in role at 18 months ·
  50+ OutboundOS deployments — all RecruiterGTM proprietary, verified `context/me.md`.
- OutboundOS campaign funnel (3,456 / 882 / 318 / 100) — RecruiterGTM proprietary, published on the live post
  since August 2026. ⚠️ Dated only as "earlier this year"; tighten to a named month when the campaign data is
  to hand (Gate 1 note, non-blocking).
- Community member count — **deliberately removed 2026-09-17.** CORE allows it from Skool only, never a
  context file. Do not reinstate a hardcoded number.

## 2026-09-17 refresh log
C14 freshness (dateModified + visible "Last updated") · G6 Apollo affiliate link added, plus second-mention
links for Clay/HeyReach/Instantly · D2 two spokes added · C4 all five FAQs rewritten to be distinct from the
H2s · two answer-first H2 openers · three forced-negation constructions removed · stale community count
removed · author schema given `jobTitle` + `worksFor` · **og:image restored** (see site-wide note below).

## ⚠️ Site-wide defect found during this refresh
Next.js **replaces** a parent `openGraph` object rather than deep-merging it, so every page defining its own
`openGraph` without an `images` key silently loses the layout default. Verified empirically: **no page on
recruitergtm.com renders an `og:image`, including the homepage.** Every social share of any page shows no
image. Fixed on this post and on `/blog/full-cycle-recruiting`. **Every other page still needs it.**

## Distribution + backlink note
- **LinkedIn:** the founder-is-the-system frame, carrying the funnel numbers as the hook.
- **Newsletter:** lead item linking the refreshed post.
- **Citable stat for outreach:** the 98% 18-month retention figure — genuinely linkable, and ours.
- **IndexNow:** ping at deploy per SKILL.md Step 5.
