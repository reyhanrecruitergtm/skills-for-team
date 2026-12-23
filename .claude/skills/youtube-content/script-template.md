# YouTube Script Template (LOCKED)

This is the exact structure every RecruiterGTM YouTube script follows, whoever writes it (Claude,
Shayan or anyone else). **Reference build: `projects/youtube-channel-launch/scripts/
one-hire-builder-recruiter-script-v2.docx`.** Copy the latest script as the skeleton so the tables,
fonts and the RGTM Client Filming Instructions link carry over. Match it line-for-line.
(Refreshed 2026-12-14 to match the scripts actually being filmed. The older master doc
"3 Ways Recruitment Agencies Should Be Using AI in 2026" is where the format started.)

**Golden rule:** never write the script cold. First research the topic from Reyhan's own
context (skills, memory/wiki, projects, this week's Q&A/deck, real client proof), then pour
that research into this structure. The A-Roll is *talking points in Reyhan's voice*, not a
word-for-word teleprompter read.

---

## 1. Metadata header (table at the top)

| Field | What goes in it |
|-------|-----------------|
| **Stage of Awareness** | Unaware / Problem aware / Solution aware / Product aware / Most aware |
| **Lead Type** | Who this pulls, written for the real audience (solo or small-team agency founders) |
| **Title** | The video title (matches a `youtube-content` title formula). Add "(working title)" if not final |
| **Hook Angle** | One or two sentences: the claim the hook makes and why it pulls this lead type |
| **Series** | `AI & Tech for Recruiters` (converter) or `Founder Lessons` (nurture) |
| **Format** | Framework / Case study / Tutorial / Behind-the-scenes / Contrarian (or a hybrid) |
| **SEO** | Primary keyword a recruitment agency owner would search (+ volume, or "volume not checked yet") |
| **Edit style** | e.g. "Reyhan Khan, screen-share heavy, zooms on the numbers" |
| **Target runtime** | e.g. "6-7 minutes (about 1,160 spoken words)". Must match the word count |

## 2. Notes + "Before You Film" (one cell under the metadata)

1. The fixed intro line: "This is an outline to record around, not a teleprompter read. Skim it
   before you film and follow the RGTM Client Filming Instructions linked above."
2. **Before You Film** (bold), then:
   - **Version line first:** `vN (DD Mon): what changed. Spoken length N words, about M minutes.`
     (spoken words = A-Roll only, at ~180 words a minute)
   - One `•` bullet per thing to check, decide or prepare on the day: where each number comes from,
     what stays anonymised, what must exist before filming (graphics, live pages), what Reyhan
     still has to confirm, and which other videos this one depends on.
   - **Last line:** `Stats preflighted against CORE + context/me.md: …` listing every stat used.
   - An empty Before You Film box means the script is not ready to film.

---

## 3. HOOK (its own table)

Columns: **# · Scene Description · A-Roll (Script) · B-Roll (Supporting Visuals)**

- One scene. Reyhan on camera per the filming instructions. Straight in, no intro.
- The hook = a bold stat or contrarian claim in the first line, then the tension, then a one-line
  promise of exactly what the video delivers ("In this video: …"). No throat-clearing.
- The hook never promises the viewer revenue (no "this hire adds $1M").

---

## 4. Body Script — Talking Points (its own table)

Columns: **Scene # · Scene Description · A-Roll (Script) · B-Roll (Supporting Visuals)**

The body runs in this fixed order:

1. **Credibility stack (locked wording, 2026-12-14):**
   - "I'm Reyhan Khan, founder of RecruiterGTM"
   - "We help recruitment agencies scale"
   - The **two** approved stats that fit the topic (list: `SKILL.md` rule C1)
   - One bridge line into the video
   No other positioning line here ("we install Claude…", "fastest-growing community…").
2. **The problem** — the old/manual/expensive way the audience does this today. Name the real pain.
3. **The reframe / framework** — the counter-intuitive shift ("never do X, do Y instead"). This is
   the teachable core. Give it a name where one exists (OperatorOS / OutboundOS / SourcingOS).
4. **The build / steps** — numbered, concrete. Tools named, the exact moves.
   Each major block ends with a **"Realistic Outcome:"** line (activity/time outcomes, never revenue).
5. **"Here's the deal"** — real numbers from a real build (this week's Q&A / a client / our own
   business), then the lesson in one or two lines.
6. **Social proof** — 1–2 named clients with a sanctioned, verified outcome (booked calls,
   impressions, time bought back). Check the slate first: never the same client in two videos
   published back to back.
7. **CTA** — one clear ask. Tech series = hard CTA (community / claude-code-dfy / book a call for a
   pilot). Founder series = soft CTA (newsletter + subscribe). Optional "watch X next" only if X
   will already be live.

The **B-Roll column** is for the editor (Shayan) and graphics (Shehroz): name the screen
recording, dashboard, prompt-run or graphic for every scene. Sample data only; blur client and
candidate names.

---

## 5. Delivery

- Save as `projects/youtube-channel-launch/scripts/<slug>-script-vN.docx` (syncs to Drive). A
  change is a new vN file; never overwrite a version someone may be filming from.
- Link the Drive file on the Pulse video card (`script_url`), and regenerate the card's
  `recording_bullets` (header, BEFORE YOU FILM, `SCENE N — TITLE` bullets) and `editor_notes`
  (`• ScN:` B-Roll per scene) from the same script.
- Scanners before delivery: `content-os/banned_terms_check.py`, `humanizer/scripts/check_ai_signs.py`,
  `content-os/hollow_line_check.py` on the A-Roll text.

---

## 6. Voice (must match)

- One idea per line, heavy white space.
- Practitioner not consultant. Real names, real numbers, real timelines.
- Contrarian framing: "the old way vs the system." Anti-fluff.
- British/neutral English. Em dashes sparse. No hashtags.
- Every stat runs through the preflight check (approved stats only — see SKILL.md rule C1).
