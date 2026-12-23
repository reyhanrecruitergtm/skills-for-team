# Brief — Full Cycle Recruiting (2026)

**Client:** RecruiterGTM | **Pillar:** OperatorOS (`/operations-guide`) | **Status:** retargeted after Step 0, W38 run
**URL:** `/blog/full-cycle-recruiting` | **Drafted:** 2026-09-16

## Step 0 — Terminology map (rule B0)

Originally briefed as "recruitment fulfilment process". That term is **dead**: both spellings return warehouse
and order-fulfilment hiring pages, and Ahrefs returns no volume. Expanding the vocabulary first found a term
carrying **20x the volume at lower difficulty for identical content.** Every figure below is Ahrefs, US unless
marked, pulled 2026-09-16.

| Term | US vol | Global | KD | Verdict |
|---|---|---|---|---|
| **full cycle recruiting** | **1,200** | **1,600** | **1** | **WINNER — primary** |
| recruitment process | 2,800 | 20,000 | 7 | Too broad; Workable's 12,085-word pillar owns it |
| what is full cycle recruiting | 450 | 600 | 1 | Secondary — definition intent |
| recruitment process automation | 400 | 800 | 0 | Belongs to the existing workflow-automation brief |
| full life cycle recruiting | 300 | 400 | 0 | Secondary — in-body synonym |
| 360 recruitment | 800 (GB) | 2,000 | 22 | Secondary — UK/agency synonym, own FAQ |
| recruitment process steps | 250 | 1,300 | 9 | In-body |
| what is 360 recruitment | 200 (GB) | 600 | 21 | Covered by the 360 FAQ |
| recruitment lifecycle | 150 | 350 | 1 | In-body, used in the figure caption |
| full cycle recruiting meaning | 150 | 150 | 0 | Covered by the answer-first opening |
| executive search process | 150 | 350 | 3 | Adjacent, not targeted |
| full desk recruiting | 150 | 150 | 0 | **REJECTED — CORE bans "desk" in our copy (B0.6)** |
| full cycle recruiting process | 100 | 150 | 1 | Secondary |
| end to end recruitment | 100 | 1,100 | 0 | Secondary — in-body synonym |
| recruitment workflow | 100 | 350 | 2 | In-body |
| end to end recruitment process | 70 (GB) | 1,200 | 0 | Secondary |
| recruitment process flowchart | 70 | 600 | 0 | Not targeted — different format intent |
| recruitment operations | 70 | 150 | 1 | Adjacent |
| recruiting lifecycle | 60 | 70 | 0 | Variant of recruitment lifecycle |
| **recruitment process stages** | **60** | **100** | **12** | **The original target. 20x worse than the winner.** |
| recruitment process improvement | 60 | 100 | – | Not targeted |
| hiring workflow | 50 | 250 | 0 | In-house intent, not our ICP |
| job order management | 30 | 40 | – | Too thin |
| recruitment SOP | 30 | 100 | – | Too thin |
| recruitment process map | 30 | 60 | 0 | Too thin |
| placement process | 30 | 200 | 0 | Wrong parent topic (returns "dvc math placement") |
| recruitment fulfilment/fulfillment process | – | – | – | **No data. The original brief's target.** |
| recruitment delivery / recruitment process documentation / agency recruitment process / job order process / recruitment pipeline stages | 0 | 0-10 | – | Dead |

**Why the winner won:** "full cycle recruiting" names exactly what the post describes (one recruiter owning
every stage brief-to-placement), carries a ~2,500/mo US cluster at KD 0-1, and its cluster is dominated by
definition intent ("what is", "meaning", "definition") which suits our answer-first opening and FAQ schema.
**Caveat recorded honestly:** a share of that volume is in-house/junior recruiters rather than boutique agency
owners. "360 recruitment" is the term that hits our ICP squarely, so it is carried as a secondary with its
own bridging FAQ rather than being the head.

## Target query
Primary: **full cycle recruiting** (1,200 US / 1,600 global, KD 1)
Secondary: full life cycle recruiting · full cycle recruiting process · 360 recruitment (UK) ·
end-to-end recruitment process · recruitment lifecycle · recruitment process steps
Conversational/AI-search: "what is full cycle recruiting", "what does full cycle recruiting mean",
"is 360 recruitment the same as full cycle recruiting", "what are the stages of the full cycle recruiting process"

## Intent
Informational, buyer-adjacent. A boutique agency owner (solo up to two or three consultants) whose
delivery quality varies by consultant and by week, who wants to write the process down and is weighing
what to automate. Not an in-house talent leader, and not a tool listicle reader.

## Top 5 SERP (fetched and word-counted 2026-09-16, not estimated)

| # | URL | Publisher | Words | Angle |
|---|---|---|---|---|
| 1 | pin.com/blog/recruitment-process-guide/ | Pin | 3,659 | 8 stages, plan to offer |
| 2 | resources.workable.com/tutorial/the-recruitment-process | Workable | 12,085 | 10-step ATS pillar tutorial |
| 3 | venngage.com/blog/recruitment-process-flowchart/ | Venngage | 2,690 | 7 steps, flowchart documentation |
| 4 | talentera.com/en/blog/hiring-process/ | Talentera | 2,523 | Modern hiring steps and tools |
| 5 | jobsoid.com/articles/recruitment-process/ | Jobsoid | 3,904 (3,358 article-only) | 7 phases, JD-heavy |

**Method:** curl → BeautifulSoup → strip script/style/nav/header/footer/form/aside/svg/iframe → smallest
main container over 400 words → regex tokenise. Personio ranked top-3 but returned HTTP 429 twice and was
excluded rather than estimated.

**SERP median word count: 3,659** (3,358 using Jobsoid article-only; true median ~3,350–3,650).

## Combined subtopic map (deduped H2s across the top 5)
Definition of the recruitment process · full-flow diagram · why process matters · identifying hiring needs ·
writing the job description · job posting and recruitment marketing · internal vs external sources · passive
sourcing · referrals · screening and shortlisting · interviewing formats · evaluation criteria and scorecards ·
bias reduction · offer and negotiation · onboarding and induction · candidate experience · hiring team
collaboration · ATS · reporting and compliance · AI in recruitment · benchmarks and metrics · how many stages ·
recruitment vs selection · documenting as a flowchart · common documentation mistakes · FAQ.

**We cover:** the five stages, evaluation/scoring, AI in recruitment, documenting the process, candidate
experience, FAQ (5 Qs with FAQPage schema).
**We deliberately omit:** JD writing, job posting, referrals, internal vs external sourcing, bias reduction,
onboarding/induction, flowchart tooling. All are in-house-employer subtopics that do not apply to an agency
delivering for a paying client.

## Content gap we fill — measured, not asserted
Across all five ranking pages: **"trigger" appears 0 times, "client" 0 times, "boutique" 0 times,
"aftercare" 0 times, "sign-off" 0 times, "handover" 0 times.** Every one is written for an in-house employer
hiring into its own organisation. The process ends at onboarding, and automation is only ever discussed as
ATS features, never as events that fire a document. Nobody maps a Trigger / Input / Output / Gate column set,
and nobody addresses the agency's dual obligation to a paying client AND a candidate.

That dual obligation is the whole angle. It is the one thing an agency owner cannot get from any page
currently ranking.

## Top 5 SERP for "full cycle recruiting" (fetched + word-counted 2026-09-16)

| # | URL | Publisher | Words | Format |
|---|---|---|---|---|
| 5 | visier.com/blog/hr-glossary-what-is-full-cycle-recruiting/ | Visier | 439 | HR glossary definition |
| 6 | adp.com/resources/.../full-cycle-recruiting.aspx | ADP | ~807* | Article / tutorial |
| 7 | greenhouse.com/blog/blog-full-cycle-recruiting | Greenhouse | 1,828 | Article / tutorial |
| 8 | business.linkedin.com/.../hr-glossary/full-cycle-recruiting | LinkedIn | 1,367 | HR glossary |
| – | indeed.com/career-advice/.../full-cycle-recruiting | Indeed | 1,546 | Career-advice guide |

\* ADP returned a hard 403 to curl (Akamai); count came via WebFetch extraction and excludes ~30 heading
words, so it is measured-but-approximate, not curl-verified.

**SERP MEDIAN: 1,367 words.** Also on page 1: a Reddit r/recruiting thread at position 2 (DR 95, 857 traffic),
and **fullcyclerecruiting.com at position 4 on a DR of 0** — direct proof the SERP is winnable without authority.
Google is also showing a People Also Ask block ("What is full cycle recruiting?", "What is a full lifecycle
recruiter?", "What are the 7 stages of the recruitment process?", "What is full circle recruiting?").

**Dominant format:** answer-first definition + tutorial guide. Two of the five are literally "HR glossary"
entries. Our answer-first 58-word opening plus FAQPage schema matches this exactly.

## Coverage vs the top 5
Deduped H2 frequency: definition "What is…" **5/5** · challenges/drawbacks **4/5** · benefits **3/5** ·
process steps/phases **3/5** · best practices/tips **3/5** · tools **2/5** · fit-for-your-org 1 · FAQ 1.

**We cover:** definition (hero + FAQ 1), process steps (the five-stage visual), best practices (the four-column
framework, what not to automate, how to document it), FAQ, and — added 2026-09-16 to close the one real gap —
**challenges** ("Where full cycle recruiting breaks down"), which 4 of the 5 competitors carry and we did not.
**Benefits** is covered inversely, as the cost of not having a defined process, which suits the argument better
than a benefits list.

## Content gap we fill — measured
Across all five ranking pages (~5,987 words): **"trigger" 0 · "client" 0 · "sign-off" 0 · "approval gate" 0 ·
"agency" 1** (ADP, describing agencies as a channel employers buy from). Every ranking page is written for an
in-house talent team filling its own roles. Not one addresses an agency's dual obligation to a paying client
AND a candidate, and nobody frames documents as fired by events rather than produced by effort.

## Word count
**Draft: ~2,400 words vs a SERP median of 1,367.** Clears the median by ~75%, comfortably inside the
"don't go 3x longer" guardrail. The earlier 3,659 median was measured against "recruitment process" pillar
competitors — the term we deliberately did NOT target.

## Internal links
- Pillar: `/operations-guide`
- Spoke: `/blog/why-your-recruitment-agency-is-not-growing`
- Spoke: `/blog/recruitment-automation-mistakes`
- Supporting: `/claude-for-recruiters`

## Stat sources
- 650+ recruitment-agency audits over three years — RecruiterGTM proprietary, verified `context/me.md`.
- 100+ Claude Ops Manager deployments — RecruiterGTM proprietary, verified `memory/wiki/CORE.md` (2026-09-15;
  supersedes the older "45 Claude Code setups" / "36 AI Operations Managers" / "54" figures, which must never be used).
- 13-document worked example — enumerated on the page itself, so the count is verifiable by the reader.
- No client data used. See the anonymisation note below.

## Anonymisation note (important)
The argument originated in consulting work for an executive search firm. **Nothing traceable to that account
appears on the page**: not the client, the niche, their stage naming, their document suite, their audited
document count, their turnaround figures, or their candidate-fit model. All stages and document names on the
page are generic industry terms, and the Trigger / Input / Output / Gate framework is RecruiterGTM's own.
Any future edit must hold this line.

## Distribution + backlink note
- **LinkedIn:** one post on the single idea "you already have the templates, what you don't have is a trigger",
  carrying the 13-document list as the hook. CTA: comment keyword for the four-column page.
- **Newsletter (Beehiiv):** lead item, same angle, link to the post.
- **Skool:** post alongside `fulfilment-prompt.md` from the 2026-09-16 Weekly Q&A — the prompt is the giveaway,
  the article is the explainer.
- **YouTube:** yes, fits the "AI & Tech for Recruiters" series as a converter episode with a hard CTA. The
  stage diagram is the on-screen visual.
- **Citable stat for outreach:** the measured gap itself — "across the five top-ranking guides to the
  recruitment process, the word *trigger* appears zero times." That is a genuinely linkable claim for
  outreach to recruitment newsletters and ops communities.
- **IndexNow:** ping at deploy per seo-engine SKILL.md Step 5.

## Format
Answer-first guide (59-word opening definition) + five-stage visual (`<figure>` + caption) + four-column
framework strip + FAQ with FAQPage schema + BlogPosting schema with full author credentials.
