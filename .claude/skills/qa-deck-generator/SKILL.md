# Q&A Deck Generator Skill

Generate the weekly RecruiterGTM Community Q&A presentation deck — dark theme (locked 2026-07-08), 1280×720 screen-share ratio, anchored to OperatorOS classroom material, with interactive audience polls baked in.

## ⛔ STOP: Approval Gate (read this before anything else)

**Never build, render or start a deck file until Reyhan has approved, in his own words, BOTH (1) the slide-by-slide topic list AND (2) the Skool announcement post.** This is Rule A10 (added 2026-11-25). It was moved to the top on 2026-12-02 because Reyhan flagged that decks were still being started without his approval: "Every time you just start making the deck, without getting approval from me."
- **Step 1 output = the slide topic list + the Skool post, in chat. Nothing else.** No `deck.html`, no build folder, no "rough draft deck to look at", no slide copy beyond the topic list.
- **Answers to questions are not approval.** If his answers change the outline or the post, show the revised versions and wait again.
- **Approval = he says "approved", "go", "build it" (or clearly equivalent) about the outline AND the post.** If it is unclear which one he approved, ask. Never report a post as approved unless he said so.
- **Audience:** mostly solo recruiters and very small teams where the member is the decision maker (see `qa-topic-scout` → Audience). Never big-firm framing.

## How to Invoke
`/qa-deck-generator` followed by:
- Topic + date, OR
- Recent context (yesterday's Skool post, a specific OperatorOS module the talk extends)

---

## Locked Rules

### A. Cadence + format
- A0. **DEFAULT FORMAT = the Q&A deck template — corrected 2026-09-09 after Reyhan flagged the wrong template was used.** Name it "the Q&A deck template" in every message and file, never "Komal's template" (Reyhan, 2026-11-11). Fixed **16:9 slides** on a `#stage`/`#slide` grid, one `<section class="s">` per slide toggled by `.on`, arrow-key + spacebar navigation, `data-note` speaker notes (N to toggle), fullscreen (F), progress bar and slide counter. All sizing in `vh` so it scales to any screen. **Canonical template: `~/Desktop/Community-Decks/weekly-qa/2026-09-03-find-open-jobs/Live Jobs Deck.html`** — copy its head (CSS), chrome and JS verbatim, then write slides in its class vocabulary (`.h1 .h2 .lede .say .kick .rule .big .mid .brand .stamp .cards .card .stiles .stile .ladder .lrow .res .rrow .refstrip .opts .opt .matnote`, `.compact` for dense tables, `.poll` for poll slides).
  - Palette + type come from **`memory/wiki/references/reference_resource_design_system.md`** (Komal's Skool Sprint deck): Montserrat 400/600/700/900, `--ink:#0A0A0A` `--panel:#1A1A1C` `--panel2:#131315` `--paper:#FAFAF7` `--muted:#8A8A90` `--faint:#3A3A3E` `--violet:#8A00FF` `--vsoft:#B44DFF`. Headings 900 weight, tight `-.02em`. This is the CORE dark-theme rule — it outranks anything else in this file.
  - **Every slide gets a real `data-note`** — what Reyhan actually says, where to pause, what to ask the room. The notes are half the value of this template.
  - PDF export is built into the template's `@media print` block (1280×720, one slide per page). Nothing extra needed.
  - **RETIRED formats:** the flowing "proposal-style" scroll deck (2026-08-19 `new-era-outbound`) and the old fixed 1280×720 slide decks. Do NOT build either unless Reyhan explicitly asks for that format by name. Sections C, D, E and G below describe the retired systems and are kept only for reading old decks.

- A1. RecruiterGTM Weekly Q&A runs every Wednesday, 4:30–6:00 PM UK. The deck is for screen-share during the live call.
- A2. **15–18 slides per deck. HARD CEILING (Reyhan, 2026-09-23).** Never exceed 18, and never pad to reach 15. If the material does not fit, CUT it and push the detail into the takeaway files — do not add slides. When a topic genuinely covers more ground than 18 slides, merge related slides (e.g. gate + rules into one) and let the giveaway files carry the depth. The old 8–10 rule applied to the retired fixed-slide format and is void. **Update (Reyhan, 2026-12-02): with the weekly update slides (A11) and setup + score slides per part (A13/A14), up to 20 is allowed: "I don't want it to go past 20 slides if possible so make sure you capture the content within 20."** Never pad to fill the extra room.
- A2b. **ONE poll, straight after the cover, asking one super-direct question (Reyhan, 2026-12-09: "Polls in the start are the same as almost every time. I want it to be just 1 poll instead of two and a super direct question").** Short options (1-3 words each), no sub-clauses in the question. This replaces the old "2 polls back to back" rule (2026-09-23), which had become the same opening every week. Never scatter polls or add a late one. This supersedes B1/B3 below.
- A2f. **Every number on a slide says, in plain words, what it counts and what it means for the member (Reyhan, 2026-12-09: "I don't understand what is 92% and what is 10% right now").** Never a big number over a terse label. Use a row per stat: the number · what it counts (full sentence, source under it) · what it means for a solo recruiter. Keep the concept (e.g. the shift cards) and the evidence (the numbers) on separate slides, never stacked on one.
- A2b-i. **When the deck opens with an add-on segment (e.g. a giveaway built from last week's call), the add-on comes straight after the cover and the poll moves to open the main topic (Reyhan, 2026-12-16: "First you need to show them the post placement cadence and then go into [the poll]... has to be afterwards").** The poll always belongs to the main topic, never in front of an unrelated add-on.
- A2c. **Polls are answered out loud (Reyhan, 2026-10-21).** Poll CTA = "Unmute and say your number. Typed it in the chat? I will call on you." — never "drop it in the chat" alone. Each poll's `data-note` tells Reyhan to go round 3–4 people by name, and to call out chat answers and ask why they picked it.
- A2e. **Vary the polls every week, and keep them concrete (Reyhan, 2026-12-09: "we do the same poll every time").** Before drafting, read the poll slides of the last 2 decks and never reuse their shape ("where did you first hear", "how many do you run"). Ask about something the member can count or name from their own firm, e.g. "Which channel brought in your last 5 clients?"
- A2d. **Guest presenter segment (first used 2026-10-21, Tyson Franco).** When a member presents, add 2 slides straight after the cover: a guest intro (name, setup title, time box, "write down one thing you would copy") + a "Your questions for [name]" slide (unmute or get called on from chat). They count toward the 18 ceiling. Never invent details of the guest's setup on the slides; keep it to what Reyhan gave.
- A3. **1280×720 slide size** (16:9, fills Zoom/Google Meet share at full screen). (Legacy fixed-slide format only — see A0.)
- A4. **Always export both HTML + PDF.** HTML for editing, PDF for screen-share.
- A5. **Output folder:** `~/Desktop/Community-Decks/weekly-qa/YYYY-MM-DD-topic-slug/` with `deck.html` + `deck.pdf` inside.
- A6. **Every deck's copy is written to ContentOS rules and style, every time. Non-negotiable (Reyhan 2026-08-12).** Before rendering, run ALL slide copy — titles, body, cards, callouts, poll options — through `content-os/SKILL.md`: obey the Section A–M rejection rules (banned words incl. ship / guessing / leverage / robust / seamless / "real"-as-filler / "moat" & idioms; banned fragment patterns like "That is it." / "X is real."; hollow-line check; ≤1 prose em dash), practitioner voice, plain 60/40 US–UK English, real numbers + real names. Then run the humanizer + the Section M final-pass checklist. Deck copy is copy; the CORE "always invoke the writing skill" rule applies. Never ship a raw first draft. After the pass, self-audit with a grep for banned words + em dashes before declaring the deck ready.
- A7. **Footer clearance is mandatory — this keeps recurring, so treat it as a hard gate.** The brand mark + slide number sit at `bottom:22px` (baseline ≈ y698). Every slide MUST reserve `padding-bottom:96px` on `.slide` so the content box ends at y624, and **no content may cross y624**. Mechanical check before shipping: render EVERY slide to PNG (`pdftoppm -png -r 96`) and confirm the lowest content element (banner, callout, foot-note, table, last card) has a **clear visible gap above the brand mark** — its bottom edge must sit at ~y630 or higher, never touching the `RecruiterGTM` text. If ANY slide crosses it, the slide is overfull: FIX by cutting content, not by shrinking padding — shorten copy, drop a table row, fold trailing foot-notes up into the intro/sub line, or reduce a dense block's font (e.g. a `.small` prompt variant). Re-render and re-check. A trailing free-flow `.foot-note` right under a tall table/callout is the usual culprit — either give it clear room or remove it. Never tell Reyhan a deck is ready until this PNG check passes on all slides. (Failed 2026-08-12 logo-over-text; again 2026-08-19 slide-6 foot-note over brand.)
- A8. **The bottom "lesson / CTA" banner gets real height** — never a thin cramped strip. Give it `min-height` (~96px+), 19–20px text, generous padding, and pin it to the bottom of the content area (`margin-top:auto`). It carries the single most important line of the slide. Include a short tag chip (e.g. "Lesson", "Do this", "Your homework").

### A9. Giveaway + action item (mandatory — every deck, no exceptions)
- **A9. Every Q&A deck MUST carry a GIVEAWAY element and an ACTION ITEM for the viewers (Reyhan 2026-09-16). Non-negotiable, same weight as the polls.**
  - **Giveaway** = a real artifact the attendee leaves with and can use the same day: a copy-paste prompt, a template, a checklist, a script, a mini-SOP. Not a summary of what you said, and not "the recording". It gets its own slide near the end (before the homework slide), built on the template's `.promptcard` / `.promptbar` / `pre` pattern when it is a prompt.
    - Save the full version alongside the deck as a named file in the SAME output folder (e.g. `fulfilment-prompt.md`) and name that exact filename on the slide + in the Resources/homework slide, per `feedback_no_vague_instructions`. Reyhan posts it in the community after the call.
    - The on-slide version is the trimmed one; the file carries the full version. Never let the prompt card clip — pin it with `flex:0 0 auto` and verify the LAST line renders (`pdftotext -f N -l N deck.pdf -`), not just that A7 passes.
  - **Action item** = one concrete thing the viewer does this week, on the closing slide, scoped so it is finishable without buying anything. Three numbered steps max. It must point back at the giveaway so the two connect.
  - Both get checked in Section J before the deck is called ready.

- A10. **Approval gate: slide topics AND the Skool post, both approved explicitly, before any build (Reyhan, 2026-11-25).** Step 1 is the outline + Skool post only. Build nothing until Reyhan has approved BOTH in words. Answers to open questions are not approval of the post. If his answers change the outline (a topic cut, a new use case), show the revised outline + post again and wait. Never call a post "approved" unless he said so. (Failed 2026-11-25: deck built after he answered 4 questions, post never approved, then reported as approved.)
- A11. **Every deck opens with "This Week's Update" slides (Reyhan, 2026-12-02).** Right after the title slide and before the polls: 1-3 slides, one update each, titled `This Week's Update - [Specifier]` (e.g. "This Week's Update - Founder OS", "This Week's Update - Talent Partner Demo With Paul Harrison"). The updates are Reyhan's news (an investment, a launch, a guest demo, a playbook coming), so never invent them: if he has not given any, ask for them in Step 1 alongside the outline. They count toward the 18-slide ceiling (A2): make room by merging slides elsewhere, never by going over. The same updates open the Skool post (community-os D5).
- A13. **Teach the setup, never showcase our process (Reyhan, 2026-12-02: "the deck looks a bit salesy right now with us presenting a very short card on each process without giving much insights into the ideal way for a recruiter to set it up or what metrics to aim for").** Every system or process slide carries: (1) **how a solo recruiter or small team sets it up**, as numbered steps they can copy; (2) **what to aim for**, as target numbers with a source (our pilot goals, our outbound bars, OperatorOS cadences, a named report), never invented; (3) our own example only as an illustration, with honest context about where it sits in Reyhan's week (e.g. the weekly board meeting is his growth brainstorming, on top of meeting the team 3x a week and staying close to every client relationship). Never overstate a tool: the morning brief's whole job is to sort the member's top 3-5 priorities for the day, or set it to Mondays and Fridays to plan by the week.
  - **A13b (Reyhan, 2026-12-02, from a screenshot):** on a setup slide the example column mirrors the steps **row for row**: step N on the left, how WE run step N on the right, in the same grid row so the two columns line up (use the `.pair` grid from the 2026-12-02 deck, both columns labelled). **Never fill the example with client quotes or testimonials** ("I didn't ask you to quote our current clients everywhere"); a client or member appears only on a slide where Reyhan named them.
- A14b. **The self-audit is ONE slide, never more (Reyhan, 2026-12-09: "most times clients don't do this, we don't even have time to cover the scores at the end").** All areas with their 1/3/5 lines go in one compact table, with the total-to-stage bands as a strip on the same slide. No separate stages slide, and no score slide per part. The deck is never built around the scoring.
- A14. **Self-audits are Acquisition.com-scorecard style (Reyhan, 2026-12-02).** Members score each area 1-5 by picking the description that sounds like their week (1, 3 and 5 written out), the total maps to named stages described in recruiter terms, and the slide credits the idea ("a mini version of the Acquisition.com scaling scorecard"). Yes/no checklists alone read abstract when the slide is up.
- A15. **When Reyhan asks for "unique" or "more innovative" options, the research goes after plays most recruiters have NOT tried, not the best-evidenced standard channels (Reyhan, 2026-12-09: "I also don't see you finding more innovative ways that can work for recruiters").** Brief the research to hunt for mechanics borrowed from other industries, AI-native builds and signal loops (e.g. a weekly executive moves note, a free sample talent map, a free AI tool for the niche, a placed alumni club), then check each for a named example. "No recruiter example found" is a selling point for an innovative play, not a reason to drop it: say so on the slide note. Upgrade each channel he already knows (newsletter, podcast, events) into a less obvious version rather than repeating it. Also: never credit the external source of a concept name he adopts unless he asks (2026-12-09: "Allbound" used without naming Understory/Alex Fine).
- A12. **The Skool post follows `community-os` D5 exactly (Reyhan, 2026-12-02):** first line `Q&A Topic - [Mon DD, YYYY] - [Title of Topic]`, last line `See you all at [time] UK | [time] EST`. Read D5 before drafting the post, every time.

### B. Interactive polls (mandatory — 2–3 per deck)
- B1. Every Q&A deck MUST include **2–3 interactive poll slides** distributed across the deck (not all at the end).
- B2. **Always one poll early** (slide 2 or 3) to get the audience warm and engaged.
- B3. **Always one poll late** (before Resources) to drive a conversation that bleeds into open Q&A.
- B4. Poll format: a single direct question + 3–5 short response options + "Respond in the chat with the number" CTA.
- B5. Poll slides have a distinct visual style — yellow/amber accent stripe + eyebrow "Audience Poll" — so attendees see it's their turn to engage.
- B6. Poll questions are conversational, not yes/no. "How many team members do you have? Solo · 2 · 3 · 4 · 5+" beats "Do you have a team? Yes/No."

### C. Visual design system (locked — DARK theme per Reyhan 2026-07-08; light theme retired)
Tokens (use exactly):
- `--violet: #B44DFF` (accent/text on dark — readable violet)
- `--violet-deep: #8A00FF` (fills: numbered circles, solid accents)
- `--violet-bg: #221238` (violet-tinted card/strip background)
- `--ink: #FFFFFF` (headings)
- `--ink-soft: #C9C9CE` (body text)
- `--mute: #8E8E96`
- `--bg: #101014` (slide background)
- `--card: #1A1A20`
- `--divider: #2A2A32`
- `--poll-amber: #F59E0B`
- `--poll-amber-bg: #1C1508` (dark amber-tinted poll slide background)
- Table headers: `#26262E` background, white text (never a `var(--ink)` fill on dark — ink is now white)
- Page background around slides: `#050506`; dot-grid: `rgba(180,77,255,0.07)`
- Reference dark deck: `~/Desktop/Community-Decks/weekly-qa/2026-07-08-database-reactivation/deck.html` (first dark deck — copy its CSS, not the old light lean-operator deck's)
- Logo note: dark backgrounds pair with the violet "Transparent Icon.png" per `reference_recruitergtm_logo_path.md`
- Font: Montserrat (300, 400, 500, 600, 700, 800, 900)

Slide chrome:
- Brand mark `RecruiterGTM` bottom-left in violet uppercase
- Slide number `01 / 09` bottom-right in mute
- Subtle dot-grid background pattern (radial-gradient at 38px spacing)
- `eyebrow` label at top of every content slide (violet, uppercase, 3px letter-spacing)

### D. Standard slide structure (8–10 slides)
1. **Cover** — title + eyebrow (e.g. "OperatorOS · Q&A") + date + host
2. **Setup / Hook** — frames why this topic matters. Often a Before/After or yesterday's Skool post reference.
3. **Poll #1 (audience warm-up)** — light, builds engagement (e.g. "How many team members do you have?")
4. **Core Framework #1** — quadrant, table, or X/Y graph (see Section E for visuals)
5. **Core Framework #2** — supporting framework or list
6. **Poll #2 (mid-deck)** — sharper question tied to the topic
7. **Core Framework #3** — playbook, timeline, or table
8. **Poll #3 (optional, late)** — bleeds into open Q&A
9. **Resources** — OperatorOS modules + template links + DM CTA
10. **Final slide** — open Q&A invitation, single line ("Bring your questions.")

Adjust depending on topic — but always keep **at least 2 polls** distributed across the deck.

### E. Visual patterns (reusable)
**Quadrant (2×2 cards):** for splitting a concept into 4 zones — e.g. functions, decision matrices.
**X/Y axis graph:** for plotting items against two dimensions. MUST have visible axis lines, labelled endpoints, plotted points with dots + name labels. Not just 4 boxes — a real graph.
**Hire-order / system table:** numbered rows, role/name/range columns. Used for the "people" or "systems" slides.
**Two-column compare:** Before/After or You-Keep/You-Hand-Off splits. Card on left (neutral), card on right (violet-accented = where you want them to land).
**Timeline (4-column):** M1-3 / M4-6 / M7-9 / M10-12 cards. Final cell uses violet-accent for the payoff.

### F. Anchor to OperatorOS content (do not invent frameworks if one already exists)
Before drafting any deck, check `~/Desktop/Skool Courses/operator-os.html` for relevant existing language. Reuse:
- "From Operator to Lean Operator"
- "Stay the operator. Stop being the implementer."
- "Two calls a week. That's the cadence." (Mon + Fri)
- "Daily EOD reports tie it together. No standups."
- "Three workspaces. One operating system." (Team Tasks · CEO Tasks · Content Tracking in Pulse)
- "Three tools. That's it." (Pulse + Slack + Claude Code)
- "Freedom is the KPI."
- "5 MITs" (Most Important Tasks)
- "High / Medium / Low and the art of saying no"

Always close the Resources slide with the relevant OperatorOS Module(s).

### G. Poll slide HTML template
Use this exact structure for poll slides — distinctive amber styling so attendees know to respond:

```html
<div class="slide poll-slide">
  <div class="poll-stripe"></div>
  <div class="eyebrow poll-eyebrow">Audience Poll</div>
  <h1 class="poll-question">[QUESTION HERE]</h1>
  <div class="poll-options">
    <div class="poll-option"><span class="poll-num">1</span><span class="poll-label">Solo</span></div>
    <div class="poll-option"><span class="poll-num">2</span><span class="poll-label">2 people</span></div>
    <div class="poll-option"><span class="poll-num">3</span><span class="poll-label">3 people</span></div>
    <div class="poll-option"><span class="poll-num">4</span><span class="poll-label">4 people</span></div>
    <div class="poll-option"><span class="poll-num">5</span><span class="poll-label">5+</span></div>
  </div>
  <div class="poll-cta">Respond in the chat with the number that matches you.</div>
  <span class="brand">RecruiterGTM</span>
  <span class="slide-num">XX / YY</span>
</div>
```

Poll-specific CSS (add to deck styles):

```css
.poll-slide { background: var(--poll-amber-bg); }
.poll-stripe { position: absolute; top: 0; left: 0; right: 0; height: 6px; background: var(--poll-amber); }
.poll-eyebrow { color: var(--poll-amber); letter-spacing: 3px; }
.poll-question { font-size: 56px; font-weight: 800; line-height: 1.1; letter-spacing: -1.5px; color: var(--ink); margin: 30px 0 40px; max-width: 1000px; }
.poll-options { display: grid; gap: 14px; max-width: 700px; margin-bottom: 36px; }
.poll-option { display: flex; align-items: center; gap: 18px; background: #fff; border: 1.5px solid var(--divider); border-radius: 12px; padding: 16px 22px; }
.poll-num { display: flex; align-items: center; justify-content: center; width: 38px; height: 38px; border-radius: 50%; background: var(--poll-amber); color: #fff; font-weight: 800; font-size: 16px; }
.poll-label { font-size: 18px; font-weight: 700; color: var(--ink); }
.poll-cta { font-size: 15px; color: var(--ink-soft); font-style: italic; }
```

### H. How to apply

1. **Confirm topic + date + tie-in.** Ask Reyhan if it ties to yesterday's Skool post, a specific OperatorOS module, or a new angle.
2. **Read the relevant OperatorOS section.** Pull existing frameworks rather than inventing.
3. **Propose the 8–10 slide structure** with poll placements highlighted. Wait for approval before building.
4. **Build the HTML** using the locked design tokens (Section C) and visual patterns (Section E).
5. **Render to PDF** via Chrome headless:
   ```bash
   "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
     --headless --disable-gpu --no-pdf-header-footer \
     --print-to-pdf="<output>/deck.pdf" \
     "file://<output>/deck.html"
   ```
6. **Save both files** to `~/Desktop/Community-Decks/weekly-qa/YYYY-MM-DD-topic-slug/`.
7. **Tell Reyhan the deck is ready** with the path. Don't auto-open per `feedback_never_auto_open_files.md`.

### I. Poll question library (steal from this list when the topic fits)

**Audience size / stage:**
- "How many team members do you have? Solo · 2 · 3 · 4 · 5+"
- "How long have you been running your agency? <1yr · 1-3yrs · 3-5yrs · 5-10yrs · 10+yrs"
- "Where are you in the AI adoption curve? Haven't touched it · Experimenting · Daily use · Running automations · Full Claude Ops Manager"

**Pain / bottleneck:**
- "What's your biggest bottleneck right now? Lead gen · Sourcing · Fulfilment · Content · Ops"
- "When was the last time you took a full week off? Never · 6+ months ago · 3-6 months · 1-3 months · This year"
- "What do you spend most of your week doing? Selling · Recruiting · Managing the team · Doing the work yourself · Admin"

**Buy-in / readiness:**
- "What would you delegate first? Outbound · Sourcing · Content · Ops · Sales"
- "Which feels harder right now — hiring or automating? Hiring · Automating · Both equally · Neither"
- "If you had $4k/mo to hire one person, would you hire? Recruiter · GTM Engineer · Ops Manager · Content Manager · No one — automate instead"

**Confidence / commitment:**
- "By end of Q3, you will have: Hired 1 new person · Automated 1 workflow · Both · Neither · Already done both"

### J. Output checklist before shipping

- [ ] Cover slide has eyebrow, title, date, host name
- [ ] Exactly 1 poll, straight after the cover, one direct question (A2b)
- [ ] Every number says what it counts and what it means for the member (A2f)
- [ ] At least one visual framework (quadrant, X/Y graph, or compare)
- [ ] All slides have brand mark + slide number
- [ ] Resources slide names specific OperatorOS modules
- [ ] PDF renders cleanly at 1280×720 (open it, scroll through)
- [ ] No invented stats — every number traces back to context files, memory, or Reyhan's input
- [ ] **Giveaway artifact present** (prompt / template / checklist), on its own slide, full version saved as a named file in the same folder and that filename stated on the slide (A9)
- [ ] **Action item present** on the closing slide, ≤3 steps, points back at the giveaway (A9)
- [ ] Slide count between 15 and 18 (A2 hard ceiling)

---

## Reference deck (canonical example)

`~/Desktop/Community-Decks/2026-06-03-lean-operator-qa/deck.html`

The Lean Operator Q&A deck (3 June 2026) is the canonical reference. It demonstrates:
- The "Stay the operator, stop being the implementer" frame
- 2×2 quadrant (functions you keep strategy on vs. hand off implementation)
- Real X/Y axis graph with plotted points (NOT 4 boxes)
- Numbered systems list with ATS first
- Firefighting table with named owners
- 4-column timeline with violet-accented payoff cell
- OperatorOS Module 2 / 5 / 6 anchored on Resources slide

Future decks borrow CSS + visual patterns from this file.
