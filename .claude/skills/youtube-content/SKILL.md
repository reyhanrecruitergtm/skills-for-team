# YouTube Content Skill

Produce everything for a RecruiterGTM YouTube video: the **full recording script** (in Reyhan's
locked template format), plus the packaging — titles, descriptions, thumbnail concepts, tags,
pinned comment, and LinkedIn clip ideas. This is the **production** layer; the **`youtube-planner`**
skill owns the slate/tracker/series planning.

---

## How to Invoke

Give a topic, outline, transcript, or "record a video on X" → `/youtube-content`

**Two modes:**

- **Script mode** (topic → recording script): the default when Reyhan says he wants to *record*
  a video on a topic. Output = a full script in the locked template (see `script-template.md`).
- **Packaging mode** (outline/transcript → metadata): titles, description, thumbnails, tags, etc.

Script mode outputs a script HTML doc; packaging mode outputs:
1. **5 title options** with different angles
2. **Full description** (primary keyword above fold, hook, timestamps if needed, CTAs, links)
3. **3 thumbnail concepts** with AI generation prompts (Ideogram / Nano Banana / Midjourney)
4. **7-10 tags**
5. **Pinned comment** to drive engagement
6. **End screen / card strategy**
7. **Content pillar tag** (Content GPS matrix)
8. **3-5 LinkedIn clip ideas** from the same video

---

## Locked Rules

**A. Script = research first, then the template**
- A1. **Never write a script cold.** For any topic Reyhan gives, FIRST research it from his own
  context — the relevant skill(s), `memory/wiki/`, `projects/`, this week's Q&A deck
  (`~/Desktop/Community-Decks/weekly-qa/`), and real client proof — then pour that into the template.
  A well-researched outline grounded in Reyhan's material is the whole point, not a generic script.
- A2. **Follow `script-template.md` line-for-line** (metadata header → Notes + "Before You Film"
  box → Hook table → Body "Talking Points" table with A-Roll + B-Roll columns). Reference build:
  `one-hire-builder-recruiter-script-v2.docx`. Read the template before writing any script.
- A3. **A-Roll is talking points in Reyhan's voice, not a teleprompter read** — this satisfies the
  "video = bullets not scripts" rule (`feedback_video_bullets_not_scripts`) because the body is an
  outline to record *around*, following the fixed 7-beat body order.
- A4. Deliver the script as a **.docx built on the latest script as its skeleton** (same tables,
  same fonts), saved as `projects/youtube-channel-launch/scripts/<slug>-script-vN.docx`. That folder
  syncs to Drive: link the synced file on the Pulse video card (`script_url`), and regenerate the
  card's `recording_bullets` + `editor_notes` from the same script so card and doc never disagree.
  New version = new file (bump vN), never overwrite. Never a native Google Doc. Never auto-open it.
  (HTML until Nov 2026; .docx is what every script since has used — locked 2026-12-14.)
- A5. Body order is fixed: credibility stack → problem → reframe/framework → build/steps
  (each block ends "Realistic Outcome:") → live proof / "Here's the deal" → social proof → one CTA.
- A6. **One intro line in every script (locked 2026-12-14, Reyhan):** Scene 2 opens
  "I'm Reyhan Khan, founder of RecruiterGTM" / "We help recruitment agencies scale", then the
  **two** approved stats that fit the topic, then one bridge line into the video. No other
  positioning line ("we install Claude…", "fastest-growing community…") in the credibility stack.
- A7. **Every script carries the "Before You Film" box:** a version line first (what changed, spoken
  word count, minutes at ~180 wpm), one bullet per thing to check or decide on the day, and a last
  line "Stats preflighted against CORE + context/me.md: …". An empty box = not ready to film.
- A8. **Scripts written by anyone else (Shayan included) go through this same template and
  preflight before the card moves to Film.** Rebuild into a new vN file; leave their original
  untouched and say what changed in the version line.

**B. Series, format, CTA (mirror youtube-planner)**
- B1. Every video is exactly one series: **AI & Tech for Recruiters** (converter, hard CTA) or
  **Founder Lessons** (nurture, soft CTA). Set it in the metadata header.
- B2. Tech videos → hard CTA (Skool / claude-code-dfy / outbound-os / book a call). Founder → soft
  CTA (newsletter + subscribe). Promotional mix ≤30%.
- B3. Default editor = **Shayan**; graphics on request = **Shehroz**. Fill the B-Roll column for them.
- B4. **Check the slate before you pick proof or a thesis.** Never publish two videos back to back
  with the same client testimonial (Paul Lingle, Patrick Schildmann, Shana/Julia), and never repeat
  the core lesson of a published video — point to it instead ("I made a whole video on this").
  Spoken end-screen references only name videos that will be live first; otherwise say "the video
  at the end of this one".

**C. Preflight — verify before any script or description ships**
- C1. **Approved stats only (single list for both YouTube skills, refreshed 2026-12-14):** 650+
  agencies audited (80%+ of them knew only the 4 basic ICP fields) · 250+ GTM Engineers trained and
  placed (98% still in role at 18mo) · 100+ Claude Ops Managers deployed · 50+ OutboundOS
  deployments · 20+ SourcingOS deployments · 8 small software products built with Claude · 50+
  offshore recruiters placed · **4 yrs recruitment systems / 8 yrs GTM**. Skool member count: read it
  from `memory/wiki/CORE.md`, never from here. Client proof: Patrick Schildmann books five meetings a
  week (Reyhan, 2026-12-14) + his public case study (2M impressions, 19k profile views, 5 campaigns
  in 90 days). NOT valid: "700+ agencies", "8 years in recruitment", "250+ placed across 300+
  companies". (`feedback_preflight_check`)
- C2. **No revenue promises.** Sanctioned outcomes = profitability ↑, stress ↓, more conversations,
  time bought back. Client numbers are testimonials only. (`feedback_no_revenue_promises`)
- C3. **Never invent tool prices.** Use confirmed prices from context/deck; if a tool's price isn't
  confirmed, present the total range and flag the unconfirmed one for Reyhan — don't assert a number.
  (`feedback_never_assume_tool_prices`) · **Always use affiliate links** for any tool named in the
  description (Clay, Instantly, HeyReach, Apify, Pin.com; Apollo is retired). (`feedback_always_use_affiliate_links`)
- C4. **Talent placement stays educational** on YouTube — never pitch without ≥2 real sample
  candidates + video intros (those live at the call stage). (`feedback_talent_needs_sample_candidates`)
- C5. **Entity:** RecruiterGTM LLC on any on-screen legal/branding. **Positioning: scale is the
  headline, Claude/AI is how we do it** (2026-12-10, `feedback_positioning_agency_scale`). Never
  frame scale as a revenue promise to the viewer.
- C6. Run script + description copy through the writing standard (humanizer + anti-slop) before
  delivery; match the master-doc voice (one idea per line, practitioner, contrarian, British English).

---

## The Full Video Pipeline (locked 2026-10-02)

A video is not done when the script is written. It is done when Reyhan can open one Pulse row,
see what to record and where the visual lives, and start filming. Five artefacts, in this order.

**1. The script** → `projects/youtube-channel-launch/scripts/<slug>-script-vN.docx` (see A4)
Locked template (`script-template.md`), 6–8 min unless Reyhan says otherwise. Count the spoken
words and divide by ~180 to check runtime before declaring it done — A-Roll bullets at 1,400
words is roughly 8 minutes, and every added beat has to come out of somewhere else.

**2. The companion blog post**, through both QC gates (CORE: Editorial ≥90, SEO 100%).
Brief first, per `seo-engine` rule A1. The video and the post share their proof numbers, so
write them together and fix a number in both or neither.

**3. The landing page — the post, live, as the screen-share asset.**
Build it as a real route in `projects/website-nextjs/app/<slug>/`, not a local file. Reyhan
screen-shares a URL, not a file path. It needs: BlogPosting + FAQPage JSON-LD inline, a
`/resources` card meeting the card standard (website skill section B), a `app/sitemap.ts`
entry, and `vercel --prod` followed by **both** alias commands and a real verification request.

**4. The visual.** Every explainer needs one diagram that carries the whole idea, built as
markup in the page rather than an image, so it stays sharp and themeable. Build the thing the
B-Roll column is already asking for, then point the script at it.

**5. The Pulse row.** `create_content_post`, channel `youtube`, scheduled to the recording date.
- `body` = the recording brief: script path, landing-page URL, the screen-share map (scene →
  section), the headline numbers, and anything that must stay anonymised.
- `internal_notes` = series, pillar, gate scores, preflight, open questions, runtime warnings.
- **Pulse has no `update_content_post`.** You can only create. If a thin row already exists at
  that slot, create the full one and tell Reyhan to delete the stub — never silently leave both.

### Locked rules for the pipeline

- **P1. The script's screen-share map points at a live URL, never a local draft path.** A map
  pointing at `projects/blog-drafts/...` is useless on camera.
- **P2. Anonymise the client unless Reyhan has confirmed clearance**, and say so in the Pulse row
  so it cannot be forgotten at the edit.
- **P3. Never publish an archived build of our own site to a public URL.** Old builds carry
  retracted stats. Run them locally for the before/after and say so in the row.
- **P4. Screenshots of a local site run in PRODUCTION mode**, never `next dev` — the dev badge
  appears in the corner of the shot and on camera during a screen share.
- **P5. Re-gate after porting.** A post that changes between passing its gates and going live is
  not the post that passed. Either re-run them or say plainly in the row that the scores are
  from the earlier version.

---

## Channel Context

- **Channel:** RecruiterGTM (Reyhan Khan)
- **Niche:** GTM systems, AI for recruiters, Claude Code use cases, recruitment agency ops
- **Audience:** Recruitment agency owners, founders, GTM engineers
- **Skool community:** https://skool.com/recruitergtm
- **Website:** recruitergtm.com
- **Claude Code DFY page:** recruitergtm.com/claude-code-dfy

---

## The 4 Content Pillars (Content GPS Matrix)

Every video is tagged into one pillar:

| Pillar | Focus | Example angles |
|--------|-------|----------------|
| **OutboundOS** | Client-side outbound, lead gen, market mapping | TAM builds, Clay workflows, Instantly setups, funding signals |
| **SourcingOS** | Candidate sourcing, evergreen pipelines, intent signals | Boolean builds, MPC correlation, waterfall enrichment, ATS integration |
| **ContentOS** | LinkedIn / YouTube / newsletter systems | Voice training, content flywheels, batching, distribution |
| **OperatorOS / Claude Code** | Backend ops, SOPs, Claude Code setups | Ops manager builds, skill design, MCP integration, agency automation |

Every video should test **one pillar × one format**:

| Format | What it is |
|--------|------------|
| Case study | Real client before / after with numbers |
| Framework | Named system / process / matrix |
| Tutorial | Step-by-step setup or walkthrough |
| Behind-the-scenes | How Reyhan runs his own desk |
| Contrarian take | Counter-intuitive opinion with evidence |

---

## YouTube Algorithm (April 2026 State)

Three primary signals:

1. **Click-Through Rate (CTR)** — target 5%+. Below 2% = thumbnail / title problem.
2. **Average View Duration (AVD)** — target 50%+ of video length retained.
3. **Session Time** — the new north star. YouTube rewards videos that keep viewers on the platform *after* yours ends. Always link to your next video.

**Satisfaction signals** matter too — repeat views, not-interested clicks, likes, comments, subscribes. The algorithm surveys viewers post-watch.

**Implication for this skill:** every description includes a "Watch next" link to a related RecruiterGTM video. Pinned comment drives engagement. Mid-video CTA pushes to Skool or newsletter (not just a subscribe ask).

---

## Title Formulas That Work (April 2026)

**Length:** 50-60 characters. Primary keyword in first 40 characters. Natural language beats keyword stuffing.

**Formulas:**

1. **How to [Specific Outcome] (2026 Guide)**
   Example: "How to Install GTM Systems for Recruiters (2026 Guide)"

2. **[Number] [Specific thing] [Big promise]**
   Example: "5 Claude Code Skills Every Recruiter Needs in 2026"

3. **The [Tool/Framework] that [Result]**
   Example: "The Claude Code Setup That Replaced My VA"

4. **Why [Popular belief] is Wrong (Do This Instead)**
   Example: "Why Mass Outreach is Dead for Recruiters (Do This Instead)"

5. **[Name] [Result] in [Timeframe] with [Method]**
   Example: "How Patrick Hit 2M LinkedIn Impressions in 90 Days"

**Always generate 5 title variants across different formulas** so Reyhan can pick the one that fits the video best.

---

## Description Structure

**Above the fold (first 125 characters):** This is what shows in search results and suggested videos before "Show more". Must include primary keyword + hook.

**Full structure:**

```
[Hook line — 1 sentence using primary keyword in first 70 chars]

[2-3 sentence expansion of what the viewer will learn and why it matters]

────────────────────
🎯 JOIN THE COMMUNITY
────────────────────
Build your own GTM system with recruitment agency owners inside the RecruiterGTM community:
👉 https://skool.com/recruitergtm

────────────────────
📚 FREE RESOURCES
────────────────────
• Claude Code for Recruiters: https://recruitergtm.com/claude-code-dfy
• OutboundOS playbook: https://recruitergtm.com/outbound-os
• Newsletter (weekly): https://recruitergtm.com/newsletter

────────────────────
⏱ TIMESTAMPS
────────────────────
0:00 — [Hook / what you'll learn]
[timestamps per major section]

────────────────────
🔗 TOOLS MENTIONED
────────────────────
[tool 1 with affiliate link if applicable]
[tool 2]

────────────────────
📺 WATCH NEXT
────────────────────
[related RecruiterGTM video URL]

────────────────────
📬 CONNECT
────────────────────
LinkedIn: https://linkedin.com/in/reyhankhann
Skool: https://skool.com/recruitergtm
Website: https://recruitergtm.com

#RecruitmentSystems #ClaudeCode #GTM
```

**Rules:**
- First 70 characters must contain the primary keyword. This is what ranks.
- Put Skool community link in the FIRST section (above the fold when expanded). Don't bury it.
- Timestamps only if video is 8+ minutes. Adds perceived value and boosts retention.
- "Watch next" link drives session time. Always include.
- Hashtags at the end only. 3 max. More than 3 gets suppressed.
- 300-500 words total in the description. Long enough for credibility without bloat.

---

## Thumbnail Strategy

**Specs:**
- 1280x720px (16:9)
- Under 2MB
- Must be readable at mobile size (5-inch screen ~ 10% of desktop view)

**MrBeast Formula (still valid in 2026):**
- One face
- One object / visual element
- One idea (1-2 words of text max)

**Reyhan-specific rules:**
- Brand colour: Violet Ray `#8A00FF` as the dominant accent
- Background: pure black or dark gradient (matches recruitergtm.com and landing pages)
- Face: Reyhan, closed-mouth / focused expression beats shocked-face by 15-20% CTR
- Text: 1-2 words MAX, bold sans-serif, thick stroke, white or violet
- High contrast between face and background — never a flat grey mid-tone
- Object: a specific symbol of the video (Claude logo, dashboard screenshot, octopus, etc.)

**Examples of good thumbnail text for our niche:**
- "AI OPS MANAGER"
- "CLAUDE CODE"
- "NO MORE MASS DMs"
- "$5K → FREE"
- "GTM ENGINE"
- "I QUIT OUTBOUND"

**Zoom-out test:** Preview the thumbnail at 10% size. If you can't read the text and recognise the subject, redesign.

---

## Thumbnail AI Tool Workflow

**Recommended stack (April 2026):**

| Tool | Best for | When to use |
|------|----------|-------------|
| **Ideogram 3.0** | Text rendering on image | Final step — the 1-2 word overlay. Renders text cleanly unlike Midjourney. |
| **Midjourney v7** | Artistic concept direction | First step — exploring 3-5 visual concepts for the video theme |
| **Nano Banana (Gemini 2.5 Flash Image)** | Fast realistic iteration | Best for photo-realistic faces + backgrounds. Fast enough for bulk generation. |
| **Canva Magic Studio** | Batch assembly + A/B variants | Final assembly — drop the generated image in, add Reyhan's face cutout + text |

**Founder workflow (Reyhan + Daniyal):**

1. **Reyhan:** Write the video title and pick the 1-2 word thumbnail text
2. **Daniyal / designer:** Generate 3 concepts in Midjourney (or Nano Banana for realistic)
   - Prompt template: *"YouTube thumbnail, [subject/object], dark background with violet glow #8A00FF, high contrast, cinematic lighting, 16:9 --ar 16:9 --v 7"*
3. **Daniyal:** Take best Midjourney output, drop into Ideogram with the 1-2 word text overlay
4. **Daniyal:** Assemble in Canva — add Reyhan's face cutout (use [remove.bg](https://remove.bg) or Canva's built-in), place text, export at 1280x720
5. **A/B test:** Upload 3 variants via YouTube's thumbnail test feature (now built into YouTube Studio)

**Alternative: Nano Banana only** — since Reyhan is using it for LinkedIn graphics, same workflow extends to YouTube. Nano Banana can generate the full thumbnail concept in one prompt if you include text instructions. Faster for a single-tool workflow.

---

## Tags

YouTube tags have lower ranking weight in 2026 than they did pre-2023, but still help with related-video surfacing and disambiguation for niche content.

**Tag strategy:**
- 1-2 broad tags (e.g., "recruitment", "AI for business")
- 3-4 niche tags (e.g., "claude code for recruiters", "recruitment GTM systems")
- 2-3 specific tags (video topic, tools mentioned)
- 1 brand tag ("RecruiterGTM", "Reyhan Khan")

**Total: 7-10 tags.** More than that dilutes signal.

---

## Pinned Comment Strategy

The pinned comment is prime real estate. Use it to:

1. Ask a direct question related to the video (drives comments)
2. Link to the Skool community or a related free resource
3. Include a keyword variant for SEO

**Template:**

```
If this resonated, the full system lives inside the RecruiterGTM community → https://skool.com/recruitergtm

Question for you: [specific question tied to the video topic]

Drop your answer below 👇
```

---

## End Screens & Cards

**End screen (last 20 seconds of video):**
- 1 slot: Subscribe button
- 1 slot: Related RecruiterGTM video (drives session time — algorithm gold)
- 1 slot: Link to skool.com/recruitergtm or recruitergtm.com/claude-code-dfy

**Cards (during video):**
- Mention a tool or previous video → drop a card pointing to it
- Max 3 cards per video. More feels spammy.

---

## LinkedIn Clip Ideas (Bonus Output)

Every YouTube video can be sliced into 3-5 LinkedIn posts. The skill outputs clip ideas with:

1. **Time range** in the video (e.g., 3:20 - 4:15)
2. **Hook** for the LinkedIn version
3. **Pillar** (Recruitment Systems / AI Opinion / etc.)
4. **Day suggestion** (Tuesday for Recruitment Systems, Wednesday for AI Opinion)

This feeds into the content-os skill to hit 5x/week LinkedIn posting without extra work.

---

## Output Format

When invoked, return a single structured block with all sections. Always end by asking which title Reyhan wants to go with so he can confirm before finalising the description.

---

## Quick Checks Before Publishing

- [ ] Title 50-60 chars, primary keyword in first 40
- [ ] Description first 70 chars has the hook + primary keyword
- [ ] Skool community link in first section of description
- [ ] Timestamps if video is 8+ minutes
- [ ] "Watch next" link at the bottom (session time)
- [ ] 7-10 tags
- [ ] Thumbnail readable at 10% zoom
- [ ] Thumbnail has 1-2 words of text max
- [ ] Pinned comment drafted
- [ ] End screen set up with subscribe + related video + external link
- [ ] LinkedIn clip plan exported to content-os queue

---

## Reference — Top Strategists to Model

| Strategist | Why model them |
|------------|----------------|
| **Paddy Galloway** | Packaging rigor. 30% time on ideation + packaging. Tested formats over invention. |
| **Jay Clouse (Creator Science)** | Email-first funnel for niche creators. YouTube is discovery, community is monetisation. Maps perfectly to RecruiterGTM → Skool. |
| **Matt Gray** | Content GPS framework. Batching system. 1 long-form → 25+ pieces. |
| **Dan Koe** | Profound message over production polish. iPhone + CapCut is enough. |
| **Sean Cannell (Think Media)** | Every video earns views independently. Don't rely on sub base. |

**Primary model for Reyhan:** Hybrid of Jay Clouse (email-first, community-funneled) + Paddy Galloway (packaging rigor) + Matt Gray (batching / Content GPS).
