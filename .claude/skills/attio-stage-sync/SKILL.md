---
name: attio-stage-sync
description: Weekly Attio stage hygiene driven by email and call evidence. Reads the last 7 days of Gmail threads and Fireflies recaps against every open Sales Pipeline 2026 record, proposes stage changes with verbatim evidence and posts them to Slack for Reyhan's approval. It never moves a deal by itself. Also catches prospects with meetings who never got a pipeline record. Invoke `/attio-stage-sync`. Runs Mondays on a cron.
---

# Attio Stage Sync

## What This Skill Does

Keeps the pipeline board honest so it stops reading richer than it is.

This is the counterpart to [[pipeline-close-scan]]. The close-scan says where to push; this one says what is actually true. They are deliberately separate — mixing "who do I chase" with "what is dead" is how dead deals end up on close lists.

**The problem it solves, with real numbers.** In one week of September 2026 four deals were found sitting in open stages after the prospect had already said no in writing: Ariana Anderson ($9,000, declined 8 Aug, sat in On Hold/Need Time for 38 days), Ross Shanken ($9,000), Ted Hellmuth ($7,500, declined in May), Keith Winer ($7,500). That is $33,000 of fiction on a board used to forecast. Every one was discoverable by reading the last email on the thread.

**Channel coverage.** Reyhan's decisions happen over email and Google Meet (confirmed 2026-09-17). Phone is rare, LinkedIn is minimal. Gmail + Fireflies is therefore near-complete coverage of the decision surface — do not treat missing LinkedIn data as a material gap here.

---

## Locked Rules

### A. Evidence
- A1. **Every stage change cites a verbatim quote and a date.** No quote, no move. This applies to every proposed change.
- A2. **Read message bodies, never search snippets.** Gmail `search_threads` truncates and omits messages. Use `get_thread` with `messageFormat: PLAIN_TEXT`; parse oversized output with `jq`/`grep`. A decline is routinely buried mid-thread under a polite opener.
- A3. **Check sent mail separately** (`in:sent to:(...)`). An agreement Reyhan sent is the trigger for Ready to Sign, and it only appears in sent mail.
- A4. **Silence is never a decline.** No reply is Unresponsive or Went Cold, never Lost. Lost requires words.
- A5. Fireflies `action_items` and summaries count as evidence equal to email.

### B. Nothing moves without Reyhan's yes (Reyhan's decision, 2026-12-21)
Replaces the 17 Sep 2026 rule that let four stages move automatically. The sync checks, shows the evidence and asks. Label these four as **Clear**, because the language is explicit and a one-word yes is enough:
- B1. **Lost**: an explicit decline. "going with another partner", "not proceeding", "decided to go a different direction", "won't be moving forward".
- B2. **No $$$**: an explicit budget refusal. "budget dried up", "can't justify the spend", "no budget this year".
- B3. **90 Day Back Burner**: a timing objection with a horizon. "revisit in Q1", "not until we've hired", "circle back after year end". Include the revisit date.
- B4. **Ready to Sign - Send Contract**: Reyhan sent an agreement or contract, found in sent mail.
- B5. Anything ambiguous, hedged or inferred is labelled **Your judgement**. When torn, use that label.
- B6. After Reyhan answers, apply every approved move in one pass, with the note (E1) and watermark (E2). A scheduled run never applies anything.

### C. Extra care
- C1. **WON** — Attio is the P&L source of truth ([[feedback_attio_is_pnl_source_of_truth]]). A wrong WON corrupts revenue reporting, which is worse than a stale stage. Always label it Your judgement.
- C2. **DQ** — fit is a judgement call, never a phrase match. Always label it Your judgement.
- C3. Never move a record into a *later* stage than the evidence supports. Advancing a deal on optimism is the failure this skill exists to prevent.

### D. Proposals (everything else)
Propose, with evidence, for:
- D1. **Interested + Negotiation** — they asked questions and got answers.
- D2. **Interested BUT Need Time** — "reviewing internally", "need time", "circle back" with no date.
- D3. **Interested BUT Unresponsive** — 30 days silent after a reply.
- D4. **Went Cold** — 60 days silent.
- D5. Reyhan's answer on a proposal is executed on the spot, in one uninterrupted pass ([[feedback_batch_approved_edits]]).

### E. The audit trail
- E1. Every change writes a note on the person record: old stage → new stage, the verbatim quote, the source (email date or meeting title), and `changed by weekly sync`.
- E2. Set `last_touch_date` on the list entry to the run date, and use it as the watermark so the same thread is never processed twice.
- E3. Never edit `deal_value` — it is Reyhan's number. Flag mismatches instead (Julia Arpag: record said $3,000, proposal said $7,200).

### F. Reconciliation
- F1. **Meetings without records.** Any external participant in a Fireflies call in the last 7 days with no Sales Pipeline 2026 entry gets reported by name. Never auto-create — Reyhan decides what is a deal. (First sweep, 2026-09-15, found seven: Paul Harrison, Robin Hamers, Rick Wong, Harvinder Rattan, Jon Jönsson, Carl Wheatley, Tara Allen.)
- F2. **Contradictions.** Report where the stage and the evidence disagree — a prospect attending a recurring client call while sitting in Referral Check (Eddie Halket), a deal in Proposal Sent whose proposal was never delivered (Craig Alston).
- F3. **Never create or delete records.** After Reyhan's yes, this skill edits stages and writes notes. Nothing else.

### G. Boundaries
- G1. Never send email. Never reply to a prospect. This skill reads email, and writes to Attio only after Reyhan's yes ([[feedback_never_send_emails]]).
- G2. Disqualification sweeps and reactivation campaigns belong to [[pipeline-cleanup]], which runs monthly and has its own named-approval gate. Do not duplicate it here.

---

## Run Order

1. Pull all open Sales Pipeline 2026 entries across every pre-close stage. Resolve names, emails, `last_email_interaction`, `last_touch_date`.
2. Gmail: inbound and sent, last 7 days, for those addresses. Read bodies per A2.
3. Fireflies: last 7 days, `mine: true`. Capture participants, summaries, `action_items`.
4. Classify each record against sections B, C and D. Change nothing in Attio.
5. Draft the note (E1) for every proposed change, ready to write once Reyhan says yes.
6. Run reconciliation F1 and F2.
7. Post one Slack DM to `U0AD7M61FLY`, in this order: **Clear, needs your yes** · **Your judgement** · **Meetings with no record** · **Contradictions**. Name every deal and quote the evidence.

## Cadence

Weekly, Mondays 08:00 UK. Weekly because stage drift compounds: the fortnightly close-scan is only as good as the board it reads, so this has to run at least as often.

Related: [[pipeline-close-scan]] · [[pipeline-cleanup]] · [[feedback_attio_is_pnl_source_of_truth]] · [[feedback_attio_dedup]] · `memory/wiki/projects/project_pipeline_unanswered_2026_09.md`
