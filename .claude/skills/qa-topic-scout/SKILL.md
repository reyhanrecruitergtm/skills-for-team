# Q&A Topic Scout Skill

Pitch **at least 5 discussion-ready Q&A topics** for the Wednesday community call (4:30 PM UK), mapped to the 5 RecruiterGTM pillars. Reyhan picks one and hands it to `/qa-deck-generator`.

**The Wednesday call is the brainstorming call.** Komal's Friday Outbound Mastery session covers tools, builds and copy. Wednesday is where members compare what is working in their own firms. A Wednesday topic is only good if the whole room can add to it, not just Reyhan.

## How to Invoke
- **Scheduled:** Wednesdays 8:00 AM Europe/London via the `schedule` skill (cron: `0 8 * * 3`, tz `Europe/London`)
- **Manual:** `/qa-topic-scout` any time (e.g. to re-run with a steer: `/qa-topic-scout focus on sourcing`)
- **Quarter mode:** `/qa-topic-scout quarter` builds the 8-10 topic bank members vote on for the coming quarter (Section I)

---

## Why this skill changed (2026-12-02)

The old version researched news per pillar and pitched teach-style topics. Member feedback said that is not what the call is for:
- **Paul Lingle (17 Nov, 1:1 with Komal):** calls are most valuable as peer learning, comparing approaches that work and discussing challenges openly. Wants: tech trends, how LinkedIn outreach is changing, practical non-technical copywriting.
- **John (relayed by Reyhan, 18 Nov Q&A 03:17):** skips the call when the topic is not of interest to him.
- **Reyhan (18 Nov Q&A 03:27):** members approve the top 3-5 topics for each quarter. **03:40:** the last few sessions were interactive and worked.
- **The best-attended recent topics were member requests:** pricing models (asked 21 Oct, ran 28 Oct + 4 Nov), social recruiting (Tara + Özgür asked 18 Nov, ran 25 Nov).

So ideas now come from three places first (members, mentors, the calendar). The pillar news sweep only supplies the "why now" for topics already shortlisted.

---

## Audience (changed 2026-12-02, Reyhan)

**The room is mostly solo recruiters and very small teams where the member is the main decision maker** (matches CORE → [[feedback_audience_solo_recruiters]]). What drives them:
1. **Filling more positions**
2. **Getting more deals in**
3. **Using Claude and AI to save time**: writing content, filling positions, daily operations, managing their team or VA

Every topic must speak to at least one of the three, in their words. This replaces the 2026-09-14 "pitch for executive search firms" framing for the Wednesday call: exec search founders are in the room, but they are not the default reader. Never big-firm framing (no "desk", divisions, partner meetings, "your consultants").

## Locked Rules

### A. Output contract
- A1. **Minimum 5 topics per run.** Every topic maps to exactly one of the 5 pillars; across the 5+ topics, cover at least 3 different pillars.
- A2. Each topic carries a **strategy** (a repeatable play members can implement), not news commentary. Test: "could a member action this in their firm next week?"
- A3. Topics must be NEW to the community. Check `~/Desktop/Community-Decks/weekly-qa/` folder names and `content/linkedin-posts.md` before pitching. Never re-pitch a topic covered in the last 8 weeks. A follow-up that a member explicitly asked for is allowed; say so on the card.
- A4. Save the full topics doc to `~/Desktop/Community-Decks/weekly-qa/topics/YYYY-MM-DD-topics.md` AND send the summary as a Slack DM.
- A5. **The Room Test (2026-12-02).** Every topic must pass: "can every member in the room answer the room question from their own firm in under 2 minutes?" If only Reyhan can talk about it, it is a Friday build session or a YouTube video, not a Wednesday topic. Cut it.
- A6. **Source mix.** Of the 5+ topics: at least 2 come from member feedback (Lane 0 / the Request Ledger), at least 2 come from the Mentor lane (Lane 7), and at least 1 is seasonal (Lane 8). One topic can count for two sources.
- A7. **Titles follow the CORE headings rule:** plain-English Title Case noun phrases, no metaphors, no trailing full stop. The provocation lives in the room question, never in the title.

### B. The 5 pillars (topic categories, from `memory/wiki/references/reference_recruitergtm_5_pillars.md`)
1. **AI Layer:** Claude Ops Manager, skill libraries, MCP integrations, AI-native workflows
2. **Multichannel Outbound:** email + LinkedIn + voice, intent playbooks, copy, reply handling
3. **Content + Authority:** LinkedIn presence, ContentGPS, drafting, repurposing, Beehiiv newsletter (newsletter moved here 2026-07-16)
4. **ATS + Database:** ATS hygiene, segmentation, capture pages, re-engagement of past candidates and clients
5. **Productization:** offer structure, pricing, retained/fractional/subscription models

### C. Research lanes
Run Lanes 0, 7 and 8 first. They generate the ideas. Run the pillar lanes (1-6) only to find the "why now" for topics already shortlisted, not as a blind sweep. Use the `research` agent (Haiku) for web lanes; keep the whole run inside ~15 min.

**Lane 0: Member feedback mining (mandatory, always first)**
1. **Wednesday Q&A recordings (Fireflies).** They sit on meet link `xjc-zmxy-yap` but are recorded under `reyhan@`, `komal@` or `operations@` and are often auto-titled by topic (e.g. "Recruiting AI Privacy and Security Review", "Pulse Recruit Launch and Growth Strategy"), so never search by the title "Q&A". Pull Wednesdays 16:30 UK by date with `fireflies_get_transcripts` (`fromDate`/`toDate`) for each of the last 4 weeks. Read the **first 5 minutes** (format feedback, timing) and the **last 10 minutes** ("any questions", "next session", what members ask for). Summaries miss these; read the transcript.
2. **Komal's member 1:1s** (organizer `komal@`, member name in the title). Look for what members say about the calls, the course and what they want next.
3. **Skool** questions and comments, if browser access is available.
4. **Talent Community Q&A** (Tuesdays, Noroze, meet `uwo-dgmk-wcb`). Different audience (GTMEs and offshore talent). Use only as data and anecdotes (e.g. what copy is getting replies), never as a demand signal for agency owners.
5. **The Request Ledger** (Section H): open requests are the first candidates.
Output of Lane 0: new requests appended to the ledger, verbatim, with source links.

**Lane 7: Mentor lane (mandatory)**
- Read `references/mentors/` (James Caan, Matt Gray x2, Alex Hormozi, Gary Vaynerchuk, Neil Patel, Mark Cuban, Russell Brunson; Max Perzon is in `memory/wiki/references/reference_mentor_library.md`) and Mo Adris (`memory/wiki/projects/project_adris_mentor_partnership.md`).
- Then find what they are teaching **now** (last 30-60 days) via the `research` agent. Productivity, focus, planning and using AI to do more with a small team are priority themes.
- Each mentor topic carries a **Borrowed from** line (mentor, framework, link + date) and a **Recruitment translation** (what the idea looks like for a 1-10 person search firm). Credit the mentor by name on the slide; never present a mentor's framework as ours.
- Mo Adris is a mentor partner: teach only what he says publicly and credit him. Flag to Reyhan before using his paid material.
- Also check `decisions/coaching-diary.md`: when Reyhan is applying a mentor idea to his own business right now, that is the strongest worked example for the room.

**Lane 8: Seasonal lane (mandatory)**
What the next 30 days do to a search firm: budget season, holiday slowdown, January job-search spike, Q1 kick-off, bonus season, year-end planning. One line per seasonal force, with a source.

**Pillar lanes (why-now only, run for shortlisted topics)**
1. **AI Layer:** Claude/Anthropic releases, MCP news, AI agent workflows for recruiting
2. **Outbound:** deliverability, LinkedIn limits, Clay/Instantly/HeyReach releases, intent-signal tactics
3. **Content:** LinkedIn algorithm + creator tactics (cross-check `content-os/algorithm-playbook.md` and flag contradictions)
4. **ATS + Database:** ATS vendor news (Recruiterflow, Loxo, Bullhorn, Stardex, Recruit CRM), re-engagement tactics
5. **Productization:** search-firm business models, retained/fractional pricing, productized service case studies
6. **Trends:** recruitment market reports (AESC, ManpowerGroup, KPMG/REC), GTM voices (Clay, 30MPC)

Our own delivery data (anonymised) is a valid why-now: patterns across retainer accounts, e.g. "lead magnets got 20+ replies but few meetings". Never name a client in a community session without their permission.

### D. Topic card format (each of the 5+)
```
## N. [Title Case noun phrase, plain English]
- Pillar: [one of the 5]
- Idea source: [Member request (who, when, link) / Mentor / Seasonal / Our delivery data]
- Borrowed from: [mentor + framework + link/date] → Recruitment translation: [one line]   (Mentor-lane topics only)
- Why now: [the trigger, source + date, one line]
- The room question: [the ONE open question every member answers from their own firm; full interrogative form]
- What members bring: [the pre-work line for the Skool announcement, e.g. "Bring your 3 most-used outreach messages"]
- Session shape: [Teach X min / Share round X min / Hot seat X min / Commitments X min, or Debate format]
- Hot-seat candidates: [1-2 named members whose situation fits, from Lane 0. Reyhan asks them before the call]
- The play to teach: [2-3 bullets, the strategy Reyhan frames before the share round]
- Polls: [max 2, back to back, answered out loud, per qa-deck-generator A2b/A2c]
- Giveaway + action item: [per qa-deck-generator A9]
- Repurpose: [blog title for Noroze + LinkedIn hook line]
```

### E. Ranking + recommendation
- E1. Rank 1-N. Score in this order: **named member demand** (a member asked for it > inferred pain) → **room test strength** (how many in the room can contribute) → teachability → why-now strength → repurposing value.
- E2. End with one line: "My pick: #N because …". Reyhan decides, the skill recommends.
- E3. When no topic has named member demand, say so plainly and offer the top 3 as a Skool poll (draft only, Reyhan posts).

### F. Delivery
- F1. Slack DM to Reyhan, channel_id `U0AD7M61FLY` (self-DM, same as morning-brief). Use `mcp__slack__slack_post_message` (or `mcp__claude_ai_Slack__slack_send_message`).
- F2. DM format: "🎯 Wednesday Q&A: topic pitches" header, then per topic: number, title, pillar, idea source, room question. Full cards live in the saved file; link the path. End with the recommendation + "Reply with a number and I'll brief /qa-deck-generator."
- F3. Never auto-generate the deck. Topic selection is Reyhan's call. Once he picks, the next output is the slide topic list + Skool post for his approval (`qa-deck-generator` → STOP gate at the top of that skill), never the deck. Build only after he approves both in words (Reyhan, 2026-12-02).
- F4. When Reyhan runs the skill live in a session, the chat reply is the delivery; still save the file and send the DM.

### G. Context to load before researching (mandatory)
1. `memory/wiki/references/reference_recruitergtm_5_pillars.md`: pillar definitions
2. `~/Desktop/Community-Decks/weekly-qa/`: folder names = topics already covered
3. `~/Desktop/Community-Decks/weekly-qa/topics/request-ledger.md`: open member requests
4. `content/linkedin-posts.md`: recent post angles (avoid duplication, spot pre-validated winners)
5. `.claude/skills/content-os/algorithm-playbook.md`: content-lane topics must align
6. `.claude/skills/community-os/SKILL.md`: member journey/checkpoints, so topics fit where members are
7. `references/mentors/` + `decisions/coaching-diary.md` (newest 2 entries): Lane 7 inputs

### H. The Member Request Ledger
- File: `~/Desktop/Community-Decks/weekly-qa/topics/request-ledger.md`. One row per request: date, member, the request verbatim, source (call + timestamp link, or Skool link), status (`open` / `used YYYY-MM-DD` / `parked: reason`).
- Every run appends new requests from Lane 0 and marks any topic that was used.
- A request open for 4+ weeks gets flagged at the top of the topics doc.

### I. Quarter mode (`/qa-topic-scout quarter`)
- Run in the last 2-3 weeks of a quarter. Build 8-10 candidate topics (same card format, shorter) from the ledger, the mentor lane and the next quarter's seasonal forces.
- Draft a Skool poll ("Pick the 3 topics you most want next quarter") for Reyhan to post. Never post it.
- Once voted, the top 3-5 become the quarter's spine; weekly runs then pitch variations on them plus anything urgent.

---

## Process (per run)

1. Load context (Section G).
2. Lane 0 (members) → Lane 7 (mentors) → Lane 8 (seasonal). Update the Request Ledger.
3. Draft 6-8 candidates. Apply the Room Test (A5) and source mix (A6). Cut to the strongest 5+.
4. Run the pillar lanes for the why-now of the survivors only.
5. Write topic cards (Section D), rank them (Section E).
6. Save `~/Desktop/Community-Decks/weekly-qa/topics/YYYY-MM-DD-topics.md`.
7. Send the Slack DM (Section F).

## What NOT to do
- No news-roundup topics ("What happened in AI this week"). Strategies only.
- No pure teach or tool demos on Wednesdays. Those go to the Friday session (A5).
- No topics requiring tools the community doesn't use (check `memory/wiki/references/reference_tool_stack.md`; Instantly + HeyReach + Clay + Claude Code are the defaults; Apollo and Perplexity are retired).
- Talent placement is a public offer again (reversed 2026-07-15, see CORE). A placement topic is allowed if it passes the Room Test; if it pitches our placement offer, it needs sample candidates with video intros (CORE).
- Don't invent stats. Every "why now" needs a real source.
- Don't name a client, or quote a member's numbers, without their permission.
