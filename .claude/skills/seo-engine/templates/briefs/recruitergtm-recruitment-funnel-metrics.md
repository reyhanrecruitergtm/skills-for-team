# Brief — Recruitment Funnel Metrics

**Client:** RecruiterGTM | **Pillar:** OperatorOS (`/operations-guide`) | **Status:** Ready to Write → Drafted W46 (gates pending)
**Created:** 2026-10-19 | **Author:** ContentOS blog writer (Claude) | **Week:** W46 Systems theme (sequential W46 / ISO 43)

## Target query
Primary: **recruitment funnel metrics** — US 80/mo, KD 1, informational intent, Tier 1 (keywords bank). Hub: `/operations-guide`.

Buyer / reader persona: a solo or two-senior-plus-VA boutique recruitment agency founder who knows last month's placements and this month's live roles and almost nothing in between; a live buyer for a 90-day Business Development pilot with both funnels measured weekly.

## Terminology map (B0) — volumes NOT re-pulled this run
Ahrefs was not run in this session and every external page fetch failed (`getaddrinfo ENOTFOUND`, see `projects/content-os-engine/memory/signals-2026-w46.md`). The target's 80/KD 1 figure comes from the keywords bank / week brief. Related terms below are the cluster from the week brief; their individual volumes are **not pulled** and are recorded as such rather than guessed.

| Axis | Term | Volume / KD | Note |
|---|---|---|---|
| Plain description (winner) | recruitment funnel metrics | 80 / KD 1 (bank) | Names our content exactly; ICP match once framed for agencies |
| Conversion framing | recruiting funnel conversion rates | not pulled | Covered in-body (every table row carries a conversion rate) |
| In-house framing | hiring funnel metrics | not pulled | Searcher skews in-house TA; covered by the "in-house vs agency" contrast, not targeted |
| Benchmark framing | recruitment funnel benchmarks | not pulled | Covered in-body (benchmark column on both tables + FAQ 2) |
| Candidate-side | candidate funnel | not pulled | Covered as H2 3 |
| Pipeline framing | recruitment pipeline metrics | not pulled | Covered in H2 4 (CRM/ATS pipeline stages) |
| Stage-specific | submittal-to-hire | not pulled | Covered in candidate table + FAQ 3 |
| Stage-specific | offer acceptance rate | not pulled | Covered in candidate table (Placed row) |
| Tested-and-rejected | full desk metrics / desk metrics | n/a | "desk" is banned by CORE; never a target |

Why the winner won: the only term in the cluster that names the stage-by-stage view and still reads as agency-side; KD 1 is winnable at our DR; the rest of the cluster is served in-body (B0.4).

## Intent
Informational. The searcher wants stage definitions, formulas and benchmarks. Commercial lean for us: an owner who cannot name their reply-to-conversation rate is the person who buys a measured 90-day pilot.

## Top SERP competitors (WebSearch snippet-level only, W46; on-page word counts NOT measured because page fetches were blocked this run)
1. In-house TA guides: Cercli, HR Cloud, Alcor ("6 Most Important Recruitment Funnel Metrics"), ZenHR (2022), Adaface, WeCreateProblems, Ceipal, Toggl. Format: guide / short listicle of 6-10 metrics (source of hire, cost per hire, time to fill, offer acceptance, stage conversion, drop-off). Written for employers, never for agencies.
2. Benchmark pages: Pin, HeroHunt, Metaview, Noon. Format: benchmark tables for one funnel (candidate outreach), no client-side funnel.
3. Nobody on page 1 treats an agency's TWO funnels together.

- **Dominant format:** guide (answer-first definitions + a metrics table). We match it with two tables.
- **Median word count:** **unmeasured estimate ~1,500-2,200** (snippet-level only; disclosed as an estimate, not a measured median). Our target: ~1,800-2,200, set by covering both funnels in one URL (C13) rather than by padding.
- **List-intent (B8):** no explicit "best/top" phrasing in the query; guide format, not listicle.

## Content gap we fill
A recruitment agency runs two funnels, a client business development funnel (list → reply → conversation → meeting → terms signed) and a candidate funnel (sourced → replied → screened → submitted → interviewed → offered → placed), and no ranking page defines both, benchmarks both, or shows a solo/boutique firm how to instrument both in a CRM + ATS with a weekly Claude read-out and a fix-first order. Distinct from W37 `recruitment-metrics-that-matter` (vanity vs revenue-predictive); this post is stage-by-stage and links to W37 as a spoke.

## Conversational phrasings (B7)
1. "What recruitment funnel metrics should a small recruitment agency track?"
2. "How do I measure my recruitment funnel stage by stage without an ops team?"
3. "What is a good reply rate and submittal-to-interview ratio for a recruitment agency?"

## Our post
- **Working title (≤60):** Recruitment Funnel Metrics: Two Funnels Every Agency Runs (57 chars)
- **H1:** Recruitment Funnel Metrics: The Two Funnels Every Agency Runs (2026)
- **Meta description (≤155, benefit-led):** Your agency runs two funnels and most owners count the bottom of one. Stage-by-stage recruitment funnel metrics, verified benchmarks, and what to fix first.
- **Format:** guide + two stage tables + fix-first numbered list + FAQ
- **Word count target:** ~1,800-2,200
- **URL slug:** /blog/recruitment-funnel-metrics
- **Publish date:** 2026-10-19 (datePublished = dateModified = 2026-10-19)

## Structure (H2 outline, each H2 opens with a 40-60 word answer)
1. Quick answer (40-60 words) + key takeaways (4) + TOC
2. What Are Recruitment Funnel Metrics for a Recruitment Agency? (two funnels; in-house guides vs agency; 650+ audits observation; link to W37 spoke)
3. What Does the Client Business Development Funnel Measure? (table: stage · metric · how to count · benchmark; Shmookh second/third-email anchor + Pin 93.2%; Validity deliverability; the single-campaign cliff anchor + Pin omnichannel 287%)
4. What Does the Candidate Funnel Measure? (table; stale-data anchor; RecruitBPM retained vs contingent fill; LinkedIn Talent Trends 45%)
5. How Do You Instrument Both Funnels in a Boutique Firm? (Attio/any CRM stage fields; ATS stage rename; Bullhorn GRID 78% vs 51%; the weekly Claude read-out; links to workflow-automation + CRM spokes)
6. What Do the Numbers Look Like When Both Funnels Are Counted? (original data cluster, C9: Reyhan's 10-12 calls/wk + 40/20/20/20 split; W38 1,000-company UK build → 263 / 454 → 87 roles across 70 firms under $40/mo; Cleverly 5.8% vs 2.1%; 50+ OutboundOS / 20+ SourcingOS)
7. Which Stage Do You Fix First? (fix-first order; pillar link)
8. CTA → /start-pilot
9. FAQ (4 Qs, mirrored in FAQPage JSON-LD)

## FAQ
1. Q: What are recruitment funnel metrics? A: stage-by-stage counts + conversion rates across the two agency funnels.
2. Q: What is a good reply rate for recruitment outreach? A: Instantly 2026 3.43% B2B baseline / 6-8% recruiting; Pin 2026 LinkedIn 17.08% vs email 4.96%; 93.2% of replies within three touches.
3. Q: What is a good submittal-to-interview ratio for a recruitment agency? A: no published benchmark we can stand behind; measure a 30-day baseline and use it to tell a brief problem from a screening problem.
4. Q: How does a solo recruiter track funnel metrics without an ops team? A: CRM stage per client-funnel step, ATS stages renamed to the seven candidate rows, Claude weekly read-out.

## Internal links
- **Pillar:** `/operations-guide` (anchor: recruitment agency management system)
- **Spoke:** `/blog/recruitment-metrics-that-matter` (anchor: the recruitment metrics that predict revenue and the vanity numbers that lie)
- **Spoke:** `/blog/recruitment-workflow-automation` (anchor: our guide to recruitment workflow automation)
- **Spoke:** `/blog/crm-for-recruitment-agency` (anchor: whether your recruitment CRM is blocking your AI layer)

## Stats / sources (ALL from the evergreen durable stats bank or approved proprietary numbers; no new third-party stat was page-verified this run)
1. Pin 2026 Recruiting Outreach Benchmark Report (4M+ messages, 1,500+ orgs, Jun 2025-May 2026): LinkedIn message reply 17.08% vs cold email 4.96%; 3 touches capture 93.2% of replies; omnichannel beats single-channel by 287%+ — https://www.pin.com/?via=RecruiterGTM (affiliate URL per week brief; report hosted on pin.com)
2. Instantly 2026 Cold Email Benchmark Report: 3.43% baseline B2B cold-email reply; recruiting-specific 6-8% — https://instantly.ai/?via=obl
3. Validity 2026 Email Deliverability Benchmark Report: 83.1% average inbox placement; warmed domains 87% vs unwarmed 12% — https://www.validity.com/
4. Cleverly cold-email benchmarks: lists of ≤50 recipients 5.8% reply vs 2.1% for large blasts — https://www.cleverly.co/
5. RecruitBPM: retained fill rate ~95% vs contingent ~20-30% — https://www.recruitbpm.com/
6. LinkedIn Talent Trends (18,000 professionals, 26 countries): 45% open to a recruiter's message if the approach is right — https://business.linkedin.com/talent-solutions
7. Bullhorn GRID 2026 Industry Trends Report (~2,300 respondents, Nov-Dec 2025): 78% of firms growing revenue >25% run AI embedded in their ATS vs 51% of firms whose revenue fell >10% — https://www.bullhorn.com/
8. Proprietary (context/me.md + CORE + week brief): 650+ agencies audited in 3 years; 50+ OutboundOS deployments; 20+ SourcingOS deployments; 85 Claude Ops Managers deployed since January 2026; Reyhan's own funnel 10-12 discovery calls/week, ~40% LinkedIn / 20% outbound / 20% referrals / 20% newsletter+search+YouTube, zero paid; W38 build: 1,000-company UK TAM → 263 hiring companies / 454 live roles → 87 unique live roles across 70 firms for under $40/month (Claude + Exa + Apify).
- Not used (no URL we can stand behind for the external link this run): ATLAS 2026 36.99% sourcing bottleneck. Not used (off-topic): SparkToro zero-click.
- Internal anchors (anonymised, no client numbers): a GTM Engineer on second/third-email replies; an Eastern European retainer client's three-week reply cliff after one campaign paused; a client's lost reply from outreach referencing the candidate's previous role. Uniqone 1,000/39 figures excluded per week brief.

## CTA
- **Primary:** Book a call → `/start-pilot` (90-day Business Development pilot with both funnels counted weekly). Secondary: `/newsletter`. Never pricing.

## Distribution note (C16)
Core insight (two funnels, one report) repurposes as W46 LI #1 (Knowledge) and #2 (Authority). Citation-source targets: recruiting-ops newsletters and benchmark roundups (Pin/HeroHunt/Metaview pages already own "benchmarks"; our angle is the agency's client funnel they omit), recruitment-founder communities, Elite Recruiter / Resilient Recruiter show notes.

## Pre-publish checklist (writer self-check; QC gates run separately)
- [x] H1 contains primary keyword exactly once
- [x] Answer paragraph 40-60 words (59)
- [x] Every H2 opens with a 40-60 word answer (verified by script)
- [x] FAQ 4 Qs + FAQPage schema, text mirrored exactly
- [x] Internal links: 1 pillar + 3 spokes
- [x] Word count in target band
- [x] Stats with named source + date + external link
- [x] BlogPosting + FAQPage JSON-LD (author name/jobTitle/worksFor)
- [x] Metadata: title ≤60, description ≤155, canonical, OG
- [x] CTA + affiliate URLs on Instantly, HeyReach, Apify, Pin
- [x] Voice: zero em dashes, no AI vocabulary, no "desk", no Apollo, RecruiterGTM LLC in footer
