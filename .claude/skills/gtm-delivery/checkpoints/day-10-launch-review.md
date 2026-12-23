# Day 10 — Launch Review Checklist

The first of three retainer checkpoints: **D10 (launch review)** → D45 (mid-pilot review) → D75 (performance + renewal review).

**What D10 is for:** Day 10 sits mid-way through sprint week 2 (Build). Launch is week 3 (~D21). So D10 is not "how are results" — it is **"will this account launch on time, and will it launch well?"** Everything checked here is a thing that, if missing at D10, either delays launch or produces a weak launch we pay for over the remaining 80 days.

**Day count:** `Day N = today − onboarding_date` (Pulse `retainers.onboarding_date`; cross-check Attio deal-closed). Run this review on the first working day at or after D10.

---

## How to run it (the quality mechanism)

1. **Evidence, not assurances.** Every item is marked from an artifact you can point at — a Clay table, a screenshot, a domain record, a Pulse row, a message in the client channel. A GTME saying "yes that's done" is **not** a pass. If there is no artifact, it is a FAIL.
2. **Mark each item PASS / FAIL / N/A.** No "in progress" — in progress at D10 is a FAIL with a date attached.
3. **Gates 2, 3 and 4 are blocking.** Any FAIL in Access, Market/Data, or Sending Infrastructure means the D21 launch date is at risk and goes to Reyhan the same day.
4. **One owner per fix.** Every FAIL leaves this review with a named owner and a dated commitment, and lands in Pulse.
5. **The verdict is a decision, not a summary.** The review ends with an explicit go / no-go on the launch date.

RAG: **GREEN** = 0 fails · **AMBER** = fails only outside Gates 2–4 · **RED** = any fail in Gates 2–4, or ≥2 gates with fails.

---

## Gate 0 — Account facts

| # | Check | Source | Pass bar |
|---|---|---|---|
| 0.1 | Day count computed from a real onboarding date | Pulse `retainers.onboarding_date` | Date exists; N calculated |
| 0.2 | Engine(s) confirmed | Pulse / signed agreement | outbound / sourcing / content named |
| 0.3 | **One named lead GTME + named support** | Pulse `retainer_members` | Both named. "Reyhan + Daniyal only" = FAIL |
| 0.4 | Fee confirmed against the payment rail, not Pulse | `reference_payment_structure` | `monthly_amount` is wrong on 10/14 accounts — never quote it |
| 0.5 | Launch date committed and written down | Pulse task / client channel | A calendar date, not "week 3" |

## Gate 1 — Commercials & success definition

| # | Check | Pass bar |
|---|---|---|
| 1.1 | **Success definition agreed in writing** — the one number the client watches, and by when | A number + a date, from the client's own words |
| 1.2 | Phase targets set against DeliveryOS | P1: 2,000 email + 500 LinkedIn (OutboundOS) · SourcingOS: 30–50 candidate conversations/mo · ContentOS: 50k–100k impressions / 25k reach/mo |
| 1.3 | Guarantee understood by both sides | P3 = 5 positive replies; client has heard it stated |
| 1.4 | Payment received and reconciled | Attio (SoR) + rail confirmation |
| 1.5 | Launch approver named + approval turnaround agreed | A person and a number of hours |

> 1.1 is the single most common miss. An account with no success definition at D10 cannot be reviewed at D45 or renewed at D75 — you will be arguing about the goalposts in month 3.

## Gate 2 — Access & tools *(blocking — was due D7)*

| # | Check | Pass bar |
|---|---|---|
| 2.1 | `access_collected` milestone hit | Hit on or before D7. Hit late = note the slip |
| 2.2 | All tool logins captured in the vault | ATS, CRM, email, LinkedIn, sheets — no "we'll get it later" |
| 2.3 | Client's own Clay / Instantly / HeyReach accounts exist and are ours to work in | **Deliver in the client's tools — they pay the credits** (launch-plan A0). Our credits funding ongoing fulfilment = FAIL |
| 2.4 | Sender identity confirmed — whose name and inbox outreach goes from | Named person, matching the agreement |
| 2.5 | LinkedIn in or out of scope, in writing | Explicit yes/no |
| 2.6 | Deliverability history asked | Prior burned domain / restricted account known before we build on it |

## Gate 3 — Market, data & signals *(blocking)*

| # | Check | Pass bar |
|---|---|---|
| 3.1 | ICP written down and reverse-engineered from their **actual past wins** | Not the client's aspiration — their placement history |
| 3.2 | TAM built in the client's Clay, sized to feed P1 | Enough verified contacts to support 2,000 email + 500 LinkedIn in month 1 |
| 3.3 | **Every company verified by domain, not by name** | Matched record's root domain == target domain. Name-only matching returns different same-named companies |
| 3.4 | Company size from LinkedIn `employeeCountRange`, never `employeeCount` | Per-company verified, not asserted |
| 3.5 | Signals chosen, each backed by a **live count** in this client's TAM | "X companies in your market are doing Y right now." Round-number placeholders = FAIL |
| 3.6 | ≥1 signal built and refreshing | Clay table exists and populated |
| 3.7 | Suppression loaded **before** any list is finalised | Client list, DNC, agreements-in-place, competitor firms, non-compete/handshake |
| 3.8 | Geo boundary resolved for the edge cases | e.g. US-HQ with a London office — in or out |
| 3.9 | List scored ≥ B | `list-quality-scorecard` — **grade < C = do not send** |
| 3.10 | Every address verified; catch-all / risky / role-based / unknown dropped | Verification run, not assumed |

## Gate 4 — Sending infrastructure *(blocking — the #1 cause of a slipped launch)*

| # | Check | Pass bar |
|---|---|---|
| 4.1 | Domains purchased | Must have happened in week 1. Bought at D10 = launch slips, no exceptions |
| 4.2 | 3–5 cold domains, 3–5 inboxes per domain | Per `email-deliverability` A3 |
| 4.3 | SPF, DKIM, DMARC configured and passing | Verified, not "set up" |
| 4.4 | **Warm-up running, with a start date** | Count the days. See the warm-up conflict note below — resolve it per account and write the answer down |
| 4.5 | Send caps set to 30–50/day per inbox | Not defaults |
| 4.6 | HyperTide provisioned (if in scope) | Passed through at $75/mo |
| 4.7 | HeyReach connected, connection cadence ramped | Connection requests go out **blank — never a note** |
| 4.8 | Bounce-stop rule understood by the GTME | **>2% = stop the campaign, clean, re-warm** |

## Gate 5 — Copy & compliance

| # | Check | Pass bar |
|---|---|---|
| 5.1 | One distinct angle per signal, drafted | Not one sequence reused across signals |
| 5.2 | 3-touch minimum per channel | Per OutboundOS copy rules |
| 5.3 | No links in cold email; max 1–2 personalisation variables | |
| 5.4 | Client's voice guardrails followed verbatim where they gave them | Their banned words are banned |
| 5.5 | Copy run through copy-engine + humanizer + anti-slop gate | Never show a first draft |
| 5.6 | Banned-phrase check run with the script, not from memory | `.claude/skills/content-os/banned_terms_check.py` |
| 5.7 | Permission confirmed for anything naming a third party | Named clients/placements/candidates — written OK, or anonymise |
| 5.8 | Consent + exclusivity where a real person is being marketed | GDPR. Applies to any candidate-led / MPC campaign |
| 5.9 | Copy approved by the client, or in their queue with a deadline | Approval is the usual silent launch-delayer |
| 5.10 | Top objection + the answer captured for reply handling | |

## Gate 6 — Claude / AI layer *(Transformation Standard 1 & 2)*

| # | Check | Pass bar |
|---|---|---|
| 6.1 | Claude Ops Manager install started, with a date to finish | Not "later in the pilot" |
| 6.2 | Claude connected to their tools — ATS, CRM, email, LinkedIn, sheets | The client can operate **from inside Claude**. This is the transformation feeling — non-negotiable |
| 6.3 | Client is on a business plan (Team/Enterprise) | Section 8.2 of the agreement requires it — Pro/Max have no DPA |
| 6.4 | Lead magnet + newsletter scheduled into the 90 days | Not built yet at D10; must be **on the plan** with dates |

## Gate 7 — Client experience & cadence

| # | Check | Pass bar |
|---|---|---|
| 7.1 | Shared Slack channel live and being used | Every pilot client gets one |
| 7.2 | Weekly reporting call in the calendar as a recurring slot | Booked, not "we'll sort it" |
| 7.3 | Reply owner named — who answers positive replies, us or them | The handoff that quietly breaks accounts |
| 7.4 | Client has been given something visible in the first 10 days | Market map, TAM count, first copy — proof of motion. Silence for 10 days after payment is how renewals are lost |
| 7.5 | Sentiment read | Response speed, tone, any escalation outside the channel |
| 7.6 | 12-month community access activated | In every agreement |

## Gate 8 — Internal hygiene

| # | Check | Pass bar |
|---|---|---|
| 8.1 | Pulse retainer complete — onboarding date, members, engine | Gaps here break every downstream review |
| 8.2 | Attio updated; deal state matches reality | Attio is the source of truth |
| 8.3 | Milestones exist with target dates | `access_collected` … `renewal_d90` |
| 8.4 | Open tasks have owners and live due dates | **An overdue pre-launch task at D10 is a red flag by itself** |
| 8.5 | Affiliate links used for every tool set up | |
| 8.6 | Deliverables filed to `~/Desktop/Clients/<client>/` | |

## Gate 9 — Verdict

```
Launch date (D21):   ON TRACK / AT RISK / SLIPPED → new date: ______
RAG:                 GREEN / AMBER / RED
Blocking fails:      <list, with owner + date>
Escalations:         <what needs Reyhan today>
▶ Focus of the week: <one line, dated, owner + support>
```

Then: draft the GTME coaching message in Reyhan's voice (direct, specific, quote the real number, end by asking how they're approaching it), push every fix into Pulse with an owner and due date, and re-check the blocking fails at D14 rather than waiting for D45.

---

## Engine swaps

- **SourcingOS** — Gate 3 targets candidate supply, not company TAM; Gate 4 is lighter if outreach is LinkedIn-only; add ATS integration to Gate 6.
- **ContentOS** — Gate 4 becomes the posting/approval pipeline; Gate 5 covers the content calendar; Gate 3 becomes ContentGPS + social listening set-up.
- **Candidate-led / MPC** — Gate 5.8 (consent + exclusivity) and candidate-side suppression become **blocking**, alongside Gates 2–4. There is no campaign without real, consented candidates.

## Conflicts to resolve (flagged, not silently decided)

1. **Warm-up length.** `email-deliverability` says *4 weeks minimum* before any real send. `launch-plan` warms over weeks 1–3 and launches ~D21. These cannot both be true. Either the D21 launch is LinkedIn-first with email following at D28+, or the 4-week rule needs restating as a ramp. Decide once, then this checklist enforces it.
2. **Signal count.** The Transformation Standard says **≥4 signals**; the 2026-08-25 rule locks OutboundOS at **exactly 3 Signal Intent Playbooks**. If a playbook == a signal, the two rules contradict. Confirm whether the ≥4 signal target survives the 3-playbook rule.
