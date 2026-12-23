# SEO Council - Cloud Run Instructions

Read by the two cloud scheduled tasks, `seo-council-weekly` and `seo-council-monthly`. The task prompt states the MODE (WEEKLY or MONTHLY). Edit this file to change what the cloud runs do; the tasks pick it up from GitHub `main` on the next run.

**WEEKLY on the 1st of the month:** stop without doing anything. The monthly run covers that day.

**STEP 0 - Context.** Read `.claude/skills/seo-council/SKILL.md` in full and follow it: Locked Rules A1-A13, Cadence, Members, Run order, Weekly SEO Brief format. Also read `memory/wiki/CORE.md` (hard rules) and the newest folder in `.claude/skills/seo-engine/metrics/recruitergtm/runs/` (last run's `brief-final.md`, so you report movement and check whether last week's tasks were done).

**STEP 1 - Tool check.** Use ToolSearch to find the Ahrefs connector tools (keywords: ahrefs gsc, ahrefs rank tracker, ahrefs site audit). If NO Ahrefs tools are available, or every Ahrefs call fails on authentication: send Reyhan a Slack DM (channel_id U0AD7M61FLY) saying "SEO Council <mode> run stopped: Ahrefs is not reachable from this cloud task. Check the connector at claude.ai/code/routines." and STOP. Never produce a brief from guesses.

**STEP 2 - Stage 0 shared corpus.** Create `.claude/skills/seo-engine/metrics/recruitergtm/runs/<TODAY YYYY-MM-DD>/`. Save there:
- GSC pages for 90 and 28 days (Ahrefs project_id 10219809)
- the latest Site Audit issues
- Rank Tracker positions (project 10219809, US + GB)
- the internal-link map, built from the LIVE site (the website repo is not in this checkout): fetch https://www.recruitergtm.com/sitemap.xml, curl each URL, and count contextual links into each library page. Main content only: exclude nav, header, footer and library-card grids. The library list is every /blog/ page plus the resource pages in the sitemap.
- **If www.recruitergtm.com is blocked by this environment's network settings** (curl returns 000 or the proxy says the host is not allowed): do not try other routes to the site. Copy the newest `internal-link-map.md` from the previous run folders, head it "CARRIED FORWARD from <date>, not re-measured", use Ahrefs Site Audit for orphan and single-link flags, write live URL checks as "not checked", and tell Reyhan in the step 8 DM that the host still needs allowing for the `claude-code-default` environment.

**STEP 3 - Members.** Run seo-technical, seo-performance, seo-strategy. MONTHLY only: then seo-ai-visibility and seo-links in parallel. Run each as a general-purpose subagent told to read and follow its spec in `.claude/agents/<name>.md` and the run folder. Where a spec names a tool like `mcp__ahrefs__<tool>`, use this session's Ahrefs connector equivalent (`mcp__Ahrefs__<tool>`). Each writes its own file (`technical.md`, `performance.md`, `strategy.md`, `ai-visibility.md`, `links.md`) into the run folder with a source line under every number. Budget: under 25,000 Ahrefs units in total for WEEKLY, 60,000 for MONTHLY. Stop and report if you would pass it.

**STEP 3b - Publishing (rule A14).** Read `.claude/skills/seo-engine/metrics/recruitergtm/publish-queue.md`. Count new posts published in the last 4 weeks against the 8-post benchmark (2 a week). Pick the next 2: no dead links first, then the ones that unlock most others, then demand. For each, list at most 3 questions only Reyhan can answer. Re-rank the queue, update the pace line and move anything now live to the Published Log. Fewer than 4 posts under Ready Now: promote from Next Wave, and if none qualify, propose one new topic with a brief stub.

**STEP 3c - Fixes (rules A15, A16).** Read `open-fixes.md` in the same folder. Re-check every open row with this run's data. Close only what the data proves fixed, with the date and the evidence. Add new findings as rows. Flag rows older than 14 days. Any post published since the last run gets a Noroze indexing task (inspect, request indexing if not on Google, update the tracker tab "URLs Status"). Never call a page unindexed from zero impressions alone.

**STEP 4 - Merge** into `brief-draft.md` using the Weekly SEO Brief format in the skill: max 5 Noroze tasks, max 3 Reyhan decisions, Pulse task bodies written button by button (Noroze works only in Google Search Console, Slack and Pulse, never the repo). Carry forward any undone task from last week rather than duplicating it. MONTHLY only: add the AI-citation scoreboard and write `.claude/skills/seo-engine/metrics/recruitergtm/<YYYY-MM>.md`.

**STEP 5 - QC.** Run the `.claude/agents/seo-qc-facts.md` spec as a subagent on the draft and apply its fixes, then the `.claude/agents/seo-qc-priority.md` spec and apply its fixes. If the same item fails twice, leave it out and list it for Reyhan. Run `python3 .claude/skills/content-os/banned_terms_check.py` on the Slack text. Save `brief-final.md`, `qc-facts.md` and `qc-priority.md`.

**STEP 6 - Route.**
- Slack: create a DRAFT (`slack_send_message_draft`, never send) in #recruitergtm-seo, channel_id C0BMBV1PKHT, with the brief. If a draft already exists there, DM the brief to Reyhan (U0AD7M61FLY) instead, headed "SEO Council draft (channel draft slot was taken)".
- Pulse: create the tasks with `create_task`, retainer "Internal" (id c66ef5c9-1f4d-4df3-bbdb-13e3813d33de), title `[SEO W<ISO week>] <action>`, assignee "Noroze Dani" or "Reyhan Khan", with the due dates from the brief. Before creating one, call `list_tasks` and skip any open task with the same action.
- Register: update `.claude/skills/seo-engine/content-register.md` only where the performance member's numbers passed QC (Pos@ columns from Rank Tracker).

**STEP 7 - Commit** only files under `.claude/skills/seo-engine/metrics/recruitergtm/` and `.claude/skills/seo-engine/content-register.md`, message `seo-council: <mode> run <YYYY-MM-DD>`, and push to main. If HEAD is detached: `git fetch origin main`, confirm origin/main is an ancestor, `git branch -f main HEAD`, `git checkout main`, push. If the push fails, say so in step 8.

**STEP 8 - DM Reyhan** (U0AD7M61FLY) in at most 10 lines: FIRST "Publish this week:" with the 2 posts, their questions and the words to say ("publish 1 and 2"), then the pace against 2 a week, then the headline number, fixes closed / open / overdue, and "You need to:" with his other decisions (each with the exact words to say or the button), that the brief is waiting as a Slack draft in #recruitergtm-seo, and the run folder path.

## Hard Rules
- Never invent a number. Unchecked = "not checked".
- Never deploy, publish or edit website code. Never noindex a page.
- Never send email or outreach.
- British English, no em dashes, no hashtags. Never use the term "AEO" in an artifact.
- Change no files other than those in step 7.
