---
name: community-roundup
description: Weekly Saturday recap email to paying community members + retainer clients, sent from beehiiv as ONE segment ("Community + Clients"). Komal builds the formatted beehiiv DRAFT by EOD Friday, Reyhan reviews and schedules it for 1 PM UK Saturday (Komal is a beehiiv Contributor, draft only). The inverse of the Wednesday newsletter (which EXCLUDES the same segment). Invoke `/community-roundup` on any weekly recap task, or when a new member/client needs adding to the roundup audience.
---

# Community Roundup Skill

## What This Skill Does
Turns Komal's Friday recap doc into a QC-passed beehiiv draft for the Saturday 1 PM UK send to every paying community member and retainer client. Claude never sends; Komal cannot (Contributor); Reyhan schedules it. Set up 2026-10-26 from Komal's first edition ("RecruiterGTM weekly recap, 24 Oct 2026").

## Locked Rules

### A. Audience and sending
- A1. **One segment, two uses.** beehiiv segment **"Community + Clients"** (renamed from "Newsletter Exclude", 2026-10-26; same custom field `newsletter_status = excluded`). The Saturday roundup INCLUDES it; the Wednesday prospect newsletter EXCLUDES it (`newsletter-writer`). Never create a second segment on the same field.
- A2. **Komal is a beehiiv CONTRIBUTOR (Reyhan, 2026-10-26, to protect the lead list): she drafts, she cannot publish, schedule, import or touch segments. Reyhan presses Schedule/Send in the beehiiv app for Saturday 1 PM UK.** Claude only creates/edits the DRAFT (`mcp__beehiiv__*`). Never publish or send from Claude. Subscriber imports and segment edits = Claude (connector or browser) or Reyhan, never Komal.
- A3. **Everyone in the audience has Skool** (Reyhan: all retainer clients are in Skool), so Skool replay/thread links are fine. On the first run, verify the client-only names (Christina Martins, Adnan Ahmed, Matthew Doyle, Patrick Henn) actually have Skool access and report any who do not.
- A4. **Every new member or client is added to beehiiv with the custom field on day 0.** Komal posts name + email + member/client in Slack on day 0; Claude (or Reyhan) does the import, since a Contributor cannot. Safety net: monthly re-run `projects/newsletter-ops/build_exclusion_list.py` from Pulse, import the delta.
- A4b. **Audience rule (Reyhan, 2026-10-26): every Attio Sales Pipeline 2026 WON contact, any deal type (community, retainer, GTM Academy, custom build), PLUS every community member — EXCEPT Giles Guest** (his newsletter_status = `roundup_removed`, never re-add). Re-sync against Attio WON before each monthly refresh; the latest community join on 2026-10-26 was Jodi Mayer.
- A5. **One email per person.** Many people have two emails (Skool vs company). Import only one, prefer the one already in beehiiv, else the Skool email. Never import both (double send).
- A6. This send does **not** count toward the weekly prospect-newsletter goal in `context/goals.md`.

### B. Template (locked to Komal's edition 1, Reyhan 2026-10-26)
- B1. **Subject:** `RecruiterGTM Weekly - <hook>` under 60 chars, hook scored via `/subject-lines` mode A1. The prefix is the recognisable weekly marker; the hook is the week's strongest takeaway (a number, a named thing, or a real question).
- B2. **Preview text:** the 3-4 section topics, comma-separated, no full stop.
- B3. **Body, in this order, section headers allowed** (this format differs from `newsletter-writer`, which bans headers):
  1. `Hey everyone,`
  2. `If you only read one line this week: <the single takeaway>.`
  3. `# This week's calls` → `## Wed Q&A with Reyhan: <topic>` and `## Fri Outbound Mastery: <topic>`. Each: who shared what (full name on first mention), what was taught (3-6 lines or a short bullet list), homework if any, then `[Watch the replay](<Skool classroom link>)`.
  4. `# Member spotlight` → one member, one thing they found or did, a quote if there is one, a link to the Skool thread.
  5. `# <Sprint or build update>` (only while one is running) → counts, who is waiting on what, the deadline, a tracker link.
  6. `# Coming up` → dated bullets `Wed DD Mon: ...`, next two calls plus any event.
  7. `See you on the calls,` / `Reyhan and Komal`
- B4. **Length 400-550 words.** Edition 1 = 449.
- B5. **Voice:** Komal's recap register, plain, specific, no hype. "We" for the team. No PS, no offer, no pitch. Service unlocks are never pitched here (community-os A5: onboarding + coaching calls only).
- B6. Dates and deadlines stay as written when Reyhan has confirmed them; a deadline in the body never moves without him.

### C. QC gates (run before any beehiiv draft is created)
- C1. `python3 .claude/skills/content-os/banned_terms_check.py <file>` → clean, 0 em dashes.
- C2. `python3 .claude/skills/content-os/hollow_line_check.py <file>` → clean, then read every line against the deletion test.
- C3. `python3 .claude/skills/humanizer/scripts/check_ai_signs.py <file>` → none.
- C4. **Preflight every name, number, date and link.** Replay links open the right classroom item; thread links open the right post; tracker links resolve. Verify, never trust the doc.
- C6. **List every commitment made in Reyhan's name** ("we'll help each of you...", "Reyhan is testing...", any deadline) in the handoff message. Never cut or soften them; he decides.
- C7. No revenue promises, no "ship" language, no justification prose (CORE).
- C8. Subject scored via `/subject-lines` A1; top 3 shown in the handoff.

### D. Weekly loop
- D1. **By EOD Friday (Reyhan, 2026-10-26):** Komal builds the post directly in beehiiv as a formatted DRAFT (subject, preview text, body, links, test send to herself) and pings Reyhan in Slack. A Google Doc is optional working space, not the deliverable. Doc title if used: titled `RecruiterGTM weekly recap, DD Mon YYYY`, shared with reyhan@recruitergtm.com. Inputs: Fireflies transcripts of the Wed + Fri calls, the Skool feed, the sprint tracker, GCal for "Coming up".
- D2. **(Automation, later) Saturday ~7 AM UK:** find the doc (Drive search on the title pattern, newest) → run gates C1-C8 → create the beehiiv DRAFT: audience = include segment "Community + Clients", subject, preview text, body → Slack DM to Reyhan (self-DM `U0AD7M61FLY`) and Komal (`U0BAKGNHG5S`): draft link, QC summary, flagged commitments, subject top 3.
- D3. **Friday evening or Saturday before 1 PM UK:** Reyhan reviews the draft, confirms Email only + include segment "Community + Clients" + recipient count, and presses Schedule for 1:00 PM London. Komal cannot.
- D4. Editions 1 and 2 run manually (`/community-roundup`). Only after two clean runs: wire the Saturday cloud routine via `/schedule` (cron `0 6 * * 6` UTC ≈ 7 AM UK). Same wire-last pattern as `rgtm-outbound`.
- D5. If the doc is missing on Saturday morning: DM Komal and Reyhan, do not invent a recap.

### E. Archive
- E1. Working copy of every edition: `projects/community-roundup/editions/YYYY-MM-DD-edition-NN.md` (final copy + QC notes + subject options).
- E2. After Komal confirms the send: save the full body + metadata (sent date, subject, preview, sections, links) as `memory/wiki/references/reference_roundup_YYYY-MM-DD.md`, add to `memory/wiki/index.md`, log in `memory/wiki/log.md`. Unarchived send = bug (same rule as `newsletter-writer`).

## Files
- `projects/community-roundup/komal-beehiiv-setup.md` — Komal's in-app steps (seat, segment rename, import, weekly send). beehiiv facts verified against the help centre 2026-10-26: Lite = Owner + 1 seat, Pro = Owner + 9, no per-seat charge; role = Contributor with Publication access (Reyhan, 2026-10-26: draft only, cannot publish/import/segment; Reyhan sends); roundup posts are **Email only**, never web.
- `projects/community-roundup/editions/` — edition working copies.
- `projects/newsletter-ops/build_exclusion_list.py` + CSVs — the audience list (shared with `newsletter-writer`).
- `projects/newsletter-ops/beehiiv-community-import-2026-10-26.csv` — the 25 members/clients not yet in beehiiv (built from the 2026-08-31 list; refresh from Pulse before import).
- Plan: `~/.claude/plans/community-roundup.md`.

## First-run checklist (owner: Komal in beehiiv, Claude for the rest)
- [ ] Refresh the audience list from Pulse (95 members now vs 81 on the 2026-08-31 list) → regenerate the import CSV.
- [x] beehiiv: segment renamed "Community + Clients" (2026-10-26, dynamic, newsletter_status = excluded).
- [x] beehiiv: 25 imported 2026-10-26 (tag community-import-2026-10-26, no automation). Counts reported in chat.
- [ ] Verify Skool access for the four client-only names (A3).
- [ ] Edition 1 through gates → beehiiv draft → DM.
