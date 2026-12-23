# GTM Delivery Skill

Reyhan's weekly delivery-management system for retainer clients. Keeps every GTME focused on the right accounts, gives them concrete ideas/experiments per account each week, and makes sure every client is on track for a **complete recruitment-systems transformation** — not just campaign results — against the DeliveryOS 90-day timeline.

This is the skill Reyhan runs to do what he already does manually every week (see the Shmookh example in `examples/shmookh-weekly-review.md`): look across each GTME's book, spot what's behind, give direction, and confirm ownership.

---

## What This Skill Does

Produces, per GTME, a **Weekly Delivery Review** with:
1. A per-account status read against the DeliveryOS timeline + the Transformation Standard.
2. Gap analysis — where each account is behind, where comms/sentiment are slipping.
3. 2–3 concrete ideas/experiments to test that week (from `experiments-bank.md`).
4. A clear, dated **Focus of the Week** per account.
5. A **GTME coaching message** drafted in Reyhan's voice, ready to paste into Slack.
6. An updated **Transformation Scorecard** per client.

The review is the source of truth; the coaching message and scorecard are derived from it.

---

## Locked Rules

### A. The Transformation Standard (every retainer client, every engine)
Every retainer client — OutboundOS, SourcingOS, or ContentOS — must be driven toward ALL of these, not just their core engine. This is what makes it feel like a transformation instead of "we ran some campaigns":
1. **Claude Ops Manager** set up for their operations + daily productivity.
2. **Claude connected to ALL their tools** (ATS, CRM, email, LinkedIn, sheets) so the client can *operate from inside Claude* — this is the transformation feeling, non-negotiable.
3. **GTM engine live and delivering results** (the core — outreach/sourcing/content).
4. **≥4 signals launched** (signal-triggered campaigns — never fewer than 4).
5. **1 lead magnet** (salary guide, market map, report, etc.).
6. **A newsletter** (in most cases — nurture the database/audience).
7. **Weekly reporting call** + 12-month community access (already in every agreement).

Track all 7 on the scorecard for every client. A client missing #1/#2/#4/#5/#6 is behind on transformation even if the engine is "working."

### B. Ownership & cadence
- B1. **One clear owner per account.** Name support roles explicitly (e.g. "Daniyal = implementation support"). Ambiguity is the #1 cause of dropped balls — the Justin W confusion happened because primary/support wasn't locked.
- B2. **Run weekly.** Each GTME gets a review + a focus-of-week every week.
- B3. **Confirm the roster against Attio every run** — owners and engines change. Never assume last week's book.
- B4. When a client is too high-maintenance for the assigned GTME, escalate the ownership decision to Reyhan (e.g. Justin W stays with Shmookh + Daniyal support, not Komal — Komal can't take a panicky client right now).

### C. DeliveryOS timeline adherence
- C1. Every account is mapped to its DeliveryOS milestone + phase (see `## DeliveryOS Timeline`). Flag any account behind its expected milestone for its day-count.
- C2. The 90-day clock starts at deal-closed date (from Attio). Always compute current day = today − deal_closed_date.

### D. Voice (coaching messages)
- D1. Reyhan's internal voice: direct, "bro," bullets, lead with the problem, name the specific number/fact ("0 campaigns on LinkedIn and only 1 on email"), end by asking the GTME how they're approaching it. No corporate softening. See `examples/shmookh-weekly-review.md`.
- D2. Be specific and evidence-based — quote the actual gap (campaign counts, win counts, engagement %, client complaints), never vague "do better."
- D3. Always close the loop: the GTME replies with their focus-of-week; Reyhan adjusts ownership/strategy. The skill supports both directions.

### E. Data sources
- Attio (active retainers, deal-closed dates, deal value, owner) · Slack (client channels for campaign activity + sentiment; team DMs) · Fireflies (client call notes) · Pulse (tasks/accountability) · DeliveryOS (milestones/targets, when queryable — Daniyal owns). Cross-check stats before writing (`feedback_preflight_check`). Never auto-send Slack messages — draft for Reyhan's approval.

### F. Review evidence (added 2026-11-10 after a review missed the team channel and Reyhan's own messages)
- F1. **A review is not complete until all of these are read:** every client channel · `#recruitergtm-team` (`C0ACDEJCLDQ`: weekly goals, EODs, Reyhan's instructions) · Reyhan's own messages since the last review (`from:<@U0AD7M61FLY>`) · DMs between Reyhan and each GTME · `#notifications` (Pulse weekly retainer report) · `#client-onboarding` · the morning brief in Reyhan's self-DM · Gmail for client escalations. State in the output what was not read.
- F2. **`campaign_metrics` rows are running totals per campaign, not daily counts.** Never SUM them. Take latest minus the value N days ago, per campaign.
- F3. **`retainers.health` is green on nearly every account, so ignore it.** `retainer_account_status` keeps a September narrative when a human has edited it (`updated_at` set): check `drafted_at` before quoting it.
- F4. **A missing `slack_channel_id` does not mean no channel.** Search Slack by company name and read it directly. Pulse's red flag "no Slack channel" and the weekly report's "no live campaigns" are false whenever the channel or API keys are unlinked.
- F5. **Roadmap ticks lag reality.** A 0% roadmap can have live campaigns. Confirm status from Slack and calls before calling something undone.
- F6. **`slack_read_channel` with `oldest` returns the oldest N messages after that point,** so the newest ones can be cut off. Set `oldest` close to now, or read without it.
- F7. **Check both directions against Attio:** WON deals missing from Pulse, and accounts marked ended in Pulse that the team is still servicing.
- F8. **Do not read `retainers.monthly_amount` or `finance_payments`** unless Reyhan asks in that session (`feedback_no_financial_docs_access`).
- F9. **Ranking rule:** explicit client escalation and dated promises first, then launches past D30 with nothing sent, then engines with falling results, then admin mismatches. Before ranking an account low-activity, check whether it is waiting on a client approval.

---

## Current Roster — from Pulse / DeliveryOS

_Snapshot pulled 2026-11-10 from Pulse (`retainers`, `retainer_members`), Attio WON deals, Slack intros and Reyhan's DMs; pods and leads updated 2026-11-16 from Reyhan's pod assignments. Always re-query: this table goes stale within weeks. If the Pulse connector is down, read the Supabase tables directly. Owners below come from what the team and Reyhan actually said, because `retainer_members` is often wrong. Active = `retainers.status = 'active'`, excluding the `Internal` row._

| Client | Company | Engine(s) | Pod · Lead | Onboarded |
|---|---|---|---|---|
| Duncan Seward | IRG Law | OutboundOS (data build) | B · Hamza end to end | 10 Dec 2025 |
| Georgiana Larg + Aimen | Transilvania HR | OutboundOS | A · Shmookh | 15 Jan 2026 |
| Phil Feigenbaum + Jason, Kristen | Huffman Associates | OutboundOS | A · Daniyal | 27 Apr 2026 |
| Paul Lingle + Ash | TriPax Resources | SourcingOS + BD | A · Daniyal | 28 Apr 2026 |
| Mohammad Adris | Responsum | SourcingOS | No pod: close-out (pack sent by Komal 22 Oct; close in Pulse) | 8 Jun 2026 |
| Patrick Henn | UniqOne | OutboundOS Lite: monthly extension from 1 Nov 2026, expected 5-6 months | B · Komal main (Reyhan, 3 Dec 2026) | 3 Jul 2026 |
| Greg Schreiber + Matt Doyle | Vaspian + Axiom Talent | OutboundOS + SourcingOS | A · Shmookh (Axiom) + Daniyal (Vaspian) | 7 Jul 2026 |
| Youri Pinnard | RH-Credit | OutboundOS + CV Intelligence build | B · Komal (comms + goals), Hamza (build) | 10 Aug 2026 |
| Lauren Harris + Mark Hedges | Broad Street Search | OutboundOS | B · Komal (comms + goals), Hamza (Claude layer, from Daniyal) | 31 Aug 2026 |
| ~~Adnan + Nazia Ahmed~~ | Oakbridge Talent | OutboundOS | Not renewing (Reyhan, 3 Dec 2026); moved to the community | 1 Sep 2026 |
| Dan Curtin | Nitruc | OutboundOS | A · Daniyal (Reyhan, 3 Dec 2026) | 23 Sep 2026 |
| Jeff Beutel | Tag-Search | OutboundOS | A · Shmookh | 1 Oct 2026 |
| Eddie Halkett + Hannah James | Resource17 | OutboundOS | B · Komal main (comms + goals), Hamza (build) | 6 Oct 2026 |
| Carl Wheatley + Mahin | X2 Talent | SourcingOS | B · Hamza end to end (Noroze on Mahin) | 26 Oct 2026 |
| Sean McDermott | MCGI Corp | SourcingOS | B · Hamza end to end | Won 31 Oct; launch call 11 Nov |
| Phillip Bell | Bell & Associates | OutboundOS | A · Shmookh | 6 Nov; launch call 12 Nov |
| Darren Simmons | Executives In Sport Group (EISG) | Claude pilot + BD (scope being confirmed, see `memory/wiki/clients/eisg.md`) | A · Shmookh | Onboarding call 16 Nov 2026 |
| Vince Dorazio | UpRecruit | OutboundOS + Claude AI Ops Manager + FounderOS Cockpit + MPC app | A · Daniyal (primary) + Shmookh; Komal community + education | 25 Nov 2026 (launch call) |
| Jordan Schafer | Brhino Search | Claude AI Ops Manager + OutboundOS (3 playbooks + network reactivation) + 3 evergreen SourcingOS campaigns | B · Komal main (Reyhan, 14 Dec 2026); build support not assigned yet | Build from 14 Dec 2026; launch 11 Jan 2027; day 90 = 10 Apr 2027 |
| Antony Bromhead + James Dees (signer Shawn Fowler) | Analog Solutions | Claude AI Ops Manager + SourcingOS | A · Shmookh (main) + Daniyal (support); Komal community + education (Reyhan, 7 Dec 2026) | 7 Dec 2026 (launch call); day 90 = 6 Mar 2027 |

**Pulse is now the source of truth for pods (2026-12-03):** every retainer has `pod` (A/B) and one main GTME in Pulse Agency; `list_retainers` returns `pod` and `main_gtme`. Read those first; this table is the fallback.

**Pods (Reyhan, 2026-11-16; fully live by Fri 20 Nov 2026).** Supersedes the unconfirmed 2026-11-06 proposal.
- **Pod A: Shmookh + Daniyal.** **Pod B: Komal + Hamza** (Komal owns client comms + goals, Hamza owns the builds; Carl, Sean, Duncan and Patrick are Hamza's end to end).
- Reyhan is strategist on both pods.
- **Komal (Reyhan, 2026-11-25):** two hats. Pod B GTME (comms + goals on the Pod B rows above, unchanged) AND community manager + educationist on every account. On Pod A accounts she is on for community + education only, so she goes in `retainer_members` on every account.
- Capacity: each person carries 3-4 accounts alongside their work outside the pods. Pods do not need equal numbers.
- The pod that wins each month gets a pod bonus. Reyhan sets the formula later; do not score or rank pods until it exists.

**Ended in Pulse but still being serviced:** Justin Williams (Ethix): final website + Claude deliveries, routed through Komal and Daniyal.

**Slack channels Pulse has not linked:** Nitruc `C0C3YLRPQFN` · Resource17 `C0C6MDWNMGF` · Tag-Search `C0C6YD2S7T2` · X2 Talent `C0CCFPMC1F0` · Bell `C0CFM5TK9J5` · MCGI `C0CDS2KSXJB`.

**Pulse data gaps (fix with Daniyal, due Tue 17 Nov 2026):** `retainer_members` on every row must match the pod table above. EISG is assigned to Reyhan only. Patrick Henn still shows offboarding (forced red) but is OutboundOS Lite from 1 Nov. Responsum is past its offboarding buffer and needs closing. Dan Curtin, Jeff Beutel and Resource17 show no campaign data.

> Salar left 2026-06-16 — don't assign to him. See `project_team_roles_june`.

---

## DeliveryOS Timeline (the yardstick)

Source of truth: `projects/deliveryos/deliveryos-schema.md`. Map every account to this.

| Milestone (`key`) | Day | Means |
|---|---|---|
| `access_collected` | D0–7 | Onboarding intake + tool access gathered |
| `baseline_d30` | D30 | First launch live, baseline volume hit |
| `responses_d60` | D60 | Optimised, second launch, first positive replies |
| `report_d75` | D75 | Performance report + scale recommendation |
| `renewal_d90` | D90 | Validate, scale winners, renewal conversation |

**Phases / targets:** P1 (M1): 2,000 email + 500 LinkedIn leads · P2 (M2): +1,500 email + 500 LinkedIn · P3 (M3): 5 positive replies (the bar on every outbound account whether the agreement states it or not; an internal expectation, not a contractual guarantee: [[feedback_five_reply_expectation]]). SourcingOS swaps leads → **30–50 candidate conversations/mo**; ContentOS → **50k–100k impressions / 25k reach/mo**.

**4-week sprint:** Discovery & Setup → Build → Launch → Full Operation.

---

## Workflow

### Step 1 — Lock the roster
Pull active retainers from Attio (Sales Pipeline 2026, won + active) and Pulse, then reconcile both ways (Rule F7). Confirm owner + engine(s) per account from Slack intros and Reyhan's messages, not `retainer_members` alone. Flag any account with no clear owner. List every client launching in the next 7 days from the calendar and `#client-onboarding`.

### Step 2 — Place each account on the timeline
Compute current day (today − deal-closed). Note expected milestone/phase. This is the yardstick for "behind or on track."

### Step 3 — Read current state per account
For each account pull what's actually happening:
- **Outreach:** campaigns live + volume (Instantly/HeyReach/Lemlist), replies, wins. Quote real counts.
- **Signals:** how many of the ≥4 are live? (X/4)
- **Content (if ContentOS):** posts shipped, engagement % trend, approval-process friction.
- **Transformation Standard:** Claude ops set up? Claude connected to their tools? Lead magnet? Newsletter?
- **Client sentiment + comms:** Slack channel activity, any WhatsApp/escalation complaints, response speed.
- **Promises:** every dated commitment made to the client and everything Reyhan personally owes them, from calls and Slack.
- **Team and Reyhan context:** run the full Rule F1 list before moving on.

### Step 4 — Gap analysis
Compare state vs (a) DeliveryOS milestone for the day-count, and (b) the 7-point Transformation Standard. Name every gap with its evidence.

### Step 5 — Ideas + focus of week
For each account, pull 2–3 experiments to test from `experiments-bank.md` (matched to engine + what's missing). Then write a clear, dated **Focus of the Week**.

### Step 6 — Draft the GTME coaching message
One message per GTME, Reyhan's voice (Rule D), account-by-account, ending with "let me know how you're approaching them." Draft only — Reyhan sends.

### Step 7 — Update the Transformation Scorecard
Per client, update the 7-point scorecard. Surface clients behind on transformation even if the engine is "fine."

---

## Per-Account Review Template

```
### <Client> — <Engine(s)> · Day <N> (<Phase>, expected: <milestone>)
- Outreach: <campaigns live + volume + replies/wins — real numbers>
- Signals: <X/4 live> — <which ones>
- Content: <posts shipped, engagement trend, approval friction>  [ContentOS only]
- Transformation: Claude ops <✓/✗> · tools connected <✓/✗> · lead magnet <✓/✗> · newsletter <✓/✗>
- Client sentiment / comms: <Slack + escalations + responsiveness>
- GAPS vs timeline + standard: <specific, evidence-backed>
- Ideas to test this week: <2–3 from experiments-bank>
- ▶ Focus of the week: <clear, dated, owner + support>
```

## Transformation Scorecard (per client)

```
| Deliverable | Status |
|---|---|
| 1. Claude Ops Manager (ops + productivity) | ✓ / ✗ / in progress |
| 2. Claude connected to their tools | ✓ / ✗ / in progress |
| 3. GTM engine live + results | <summary> |
| 4. ≥4 signals launched | X/4 |
| 5. Lead magnet | ✓ / ✗ |
| 6. Newsletter | ✓ / ✗ / n/a |
| 7. Weekly report cadence | ✓ / ✗ |
```

---

## How To Invoke
- `/gtm-delivery` — full weekly review across all GTMEs.
- `/gtm-delivery Shmookh` (or any GTME) — review just that person's book.
- `/gtm-delivery <client>` — deep-dive one account.

Output: the Weekly Delivery Review + the draft coaching message(s) + updated scorecard(s). Save reviews to `~/Desktop/Clients/_delivery-reviews/<YYYY-MM-DD>-<gtme>.md` only if Reyhan wants a record; otherwise keep in chat (`feedback_no_unnecessary_md_files`).

---

## Related
- `experiments-bank.md` — the library of weekly experiments/ideas by engine (read in Step 5).
- `examples/shmookh-weekly-review.md` — the real review thread that defines the voice + depth.
- `.claude/skills/launch-plan/` — how a new account's 90-day plan is built (feeds the timeline).
- `.claude/skills/gtm-engine/` — campaign execution commands (sequence writing, signal scanning, reply handling) the GTMEs run.
- `projects/deliveryos/deliveryos-schema.md` — DeliveryOS milestones/targets source of truth.
- `context/team.md`, `project_team_roles_june` — current roster/ownership.
