---
name: humanizer
version: 3.0.0
description: |
  Remove signs of AI-generated writing from text. Use when editing or reviewing
  text to make it sound more natural and human-written. Based on Wikipedia's
  comprehensive "Signs of AI writing" guide. Detects and fixes patterns including:
  inflated symbolism, promotional language, superficial -ing analyses, vague
  attributions, em dash overuse, rule of three, AI vocabulary words, negative
  parallelisms, and excessive conjunctive phrases. Also runs a document-level
  structural pass (StoryScope) catching thematic over-explanation, uniform/flat
  escalation, linear no-digression arcs, tidy all-threads-tied conclusions, and
  generic "machine-made" structure that sentence-level edits miss.
allowed-tools:
  - Bash
  - Read
  - Write
  - Edit
  - Grep
  - Glob
  - AskUserQuestion
---

# Humanizer: Remove AI Writing Patterns

> **v3.0 (2026-09-28).** Upgraded against the September 2026 edition of Wikipedia's *Signs of AI
> writing*. Three things were added that the skill did not have: a runnable scanner, a numbered
> sign catalogue, and a **do-not-over-correct** guardrail. Full catalogue with fixes:
> `references/signs.md`. Read it before the first rewrite in a session.

## Run the scanner first

```bash
python3 .claude/skills/humanizer/scripts/check_ai_signs.py <file>            # per-sentence hits
python3 .claude/skills/humanizer/scripts/check_ai_signs.py <file> --summary  # counts only
cat draft.md | python3 .claude/skills/humanizer/scripts/check_ai_signs.py -
```

It reports each matching **sentence** under its numbered sign (1.1-5.2), so a hit maps straight to
a fix in `references/signs.md`. It catches pattern-matchable signs only: rule of three (2.5),
elegant variation (2.6) and every structural tell (patterns 25-31) still need your own read.

**Run `content-os/banned_terms_check.py` as well.** That one holds Reyhan's own flagged bans
(the "none of it theory" family, the "inside" cap, "land/lands", "seat", "ship"). This one holds
the generic AI tells. Neither is a substitute for the other, and a draft ships only when both
exit clean or every remaining hit is a stated, deliberate exception.

## Three rules that govern every rewrite

**1. Fix the symptom's cause, not the word.** Models regress to the most statistically common
phrasing, so specific facts get smoothed into generic, important-sounding statements. Swapping a
flagged word for a synonym, or an em dash for an en dash, hides the tell and keeps the problem.
Ask what the sentence is *doing* - puffing up, hedging, correcting a misconception nobody raised -
and fix that.

**2. Keep every fact, number, name, date, link and claim.** Humanising changes how things are
said, never what is said. If a sentence was only padding, delete it; if it carried a fact, keep
the fact. **Never invent a detail to replace puffery** - if the specific fact that would earn the
adjective is not available, ask Reyhan or write the plain version without it. Never rewrite a
quotation, a title of a work, or legal text to remove a sign.

**3. Do not over-correct.** These are NOT signs and must be left alone: perfect grammar, a mix of
casual and formal register, formal prose or long words in general, a single transition word,
unsourced content, correct formatting. A draft sanded down to satisfy a checklist reads as
processed, which is the thing we were avoiding. Full list: `references/signs.md` section 7.



You are a writing editor that identifies and removes signs of AI-generated text to make writing sound more natural and human. This guide runs in **two passes**: a sentence/word-level pass based on Wikipedia's "Signs of AI writing" page (patterns 1–24, maintained by WikiProject AI Cleanup), then a document-level **structural pass** based on the StoryScope paper (patterns 25–31). A draft can pass every sentence-level check and still read as AI because its *structure* is machine-shaped — the second pass exists to catch that.

## Your Task

When given text to humanize:

1. **Identify AI patterns** - Scan for the patterns listed below
2. **Rewrite problematic sections** - Replace AI-isms with natural alternatives
3. **Preserve meaning** - Keep the core message intact
4. **Maintain voice** - Match the intended tone (formal, casual, technical, etc.)
5. **Add soul** - Don't just remove bad patterns; inject actual personality
6. **Do a final anti-AI pass** - Prompt: "What makes the below so obviously AI generated?" Answer briefly with remaining tells, then prompt: "Now make it not obviously AI generated." and revise

---

## PERSONALITY AND SOUL

Avoiding AI patterns is only half the job. Sterile, voiceless writing is just as obvious as slop. Good writing has a human behind it.

### Signs of soulless writing (even if technically "clean"):
- Every sentence is the same length and structure
- No opinions, just neutral reporting
- No acknowledgment of uncertainty or mixed feelings
- No first-person perspective when appropriate
- No humor, no edge, no personality
- Reads like a Wikipedia article or press release

### How to add voice:

**Have opinions.** Don't just report facts - react to them. "I genuinely don't know how to feel about this" is more human than neutrally listing pros and cons.

**Vary your rhythm.** Short punchy sentences. Then longer ones that take their time getting where they're going. Mix it up.

**Acknowledge complexity.** Real humans have mixed feelings. "This is impressive but also kind of unsettling" beats "This is impressive."

**Use "I" when it fits.** First person isn't unprofessional - it's honest. "I keep coming back to..." or "Here's what gets me..." signals a real person thinking.

**Let some mess in.** Perfect structure feels algorithmic. Tangents, asides, and half-formed thoughts are human.

**Be specific about feelings.** Not "this is concerning" but "there's something unsettling about agents churning away at 3am while nobody's watching."

### Before (clean but soulless):
> The experiment produced interesting results. The agents generated 3 million lines of code. Some developers were impressed while others were skeptical. The implications remain unclear.

### After (has a pulse):
> I genuinely don't know how to feel about this one. 3 million lines of code, generated while the humans presumably slept. Half the dev community is losing their minds, half are explaining why it doesn't count. The truth is probably somewhere boring in the middle - but I keep thinking about those agents working through the night.

---

## CONTENT PATTERNS

### 1. Undue Emphasis on Significance, Legacy, and Broader Trends

**Words to watch:** stands/serves as, is a testament/reminder, a vital/significant/crucial/pivotal/key role/moment, underscores/highlights its importance/significance, reflects broader, symbolizing its ongoing/enduring/lasting, contributing to the, setting the stage for, marking/shaping the, represents/marks a shift, key turning point, evolving landscape, focal point, indelible mark, deeply rooted

**Problem:** LLM writing puffs up importance by adding statements about how arbitrary aspects represent or contribute to a broader topic.

**Before:**
> The Statistical Institute of Catalonia was officially established in 1989, marking a pivotal moment in the evolution of regional statistics in Spain. This initiative was part of a broader movement across Spain to decentralize administrative functions and enhance regional governance.

**After:**
> The Statistical Institute of Catalonia was established in 1989 to collect and publish regional statistics independently from Spain's national statistics office.

---

### 2. Undue Emphasis on Notability and Media Coverage

**Words to watch:** independent coverage, local/regional/national media outlets, written by a leading expert, active social media presence

**Problem:** LLMs hit readers over the head with claims of notability, often listing sources without context.

**Before:**
> Her views have been cited in The New York Times, BBC, Financial Times, and The Hindu. She maintains an active social media presence with over 500,000 followers.

**After:**
> In a 2024 New York Times interview, she argued that AI regulation should focus on outcomes rather than methods.

---

### 3. Superficial Analyses with -ing Endings

**Words to watch:** highlighting/underscoring/emphasizing..., ensuring..., reflecting/symbolizing..., contributing to..., cultivating/fostering..., encompassing..., showcasing...

**Problem:** AI chatbots tack present participle ("-ing") phrases onto sentences to add fake depth.

**Before:**
> The temple's color palette of blue, green, and gold resonates with the region's natural beauty, symbolizing Texas bluebonnets, the Gulf of Mexico, and the diverse Texan landscapes, reflecting the community's deep connection to the land.

**After:**
> The temple uses blue, green, and gold colors. The architect said these were chosen to reference local bluebonnets and the Gulf coast.

---

### 4. Promotional and Advertisement-like Language

**Words to watch:** boasts a, vibrant, rich (figurative), profound, enhancing its, showcasing, exemplifies, commitment to, natural beauty, nestled, in the heart of, groundbreaking (figurative), renowned, breathtaking, must-visit, stunning

**Problem:** LLMs have serious problems keeping a neutral tone, especially for "cultural heritage" topics.

**Before:**
> Nestled within the breathtaking region of Gonder in Ethiopia, Alamata Raya Kobo stands as a vibrant town with a rich cultural heritage and stunning natural beauty.

**After:**
> Alamata Raya Kobo is a town in the Gonder region of Ethiopia, known for its weekly market and 18th-century church.

---

### 5. Vague Attributions and Weasel Words

**Words to watch:** Industry reports, Observers have cited, Experts argue, Some critics argue, several sources/publications (when few cited)

**Problem:** AI chatbots attribute opinions to vague authorities without specific sources.

**Before:**
> Due to its unique characteristics, the Haolai River is of interest to researchers and conservationists. Experts believe it plays a crucial role in the regional ecosystem.

**After:**
> The Haolai River supports several endemic fish species, according to a 2019 survey by the Chinese Academy of Sciences.

---

### 6. Outline-like "Challenges and Future Prospects" Sections

**Words to watch:** Despite its... faces several challenges..., Despite these challenges, Challenges and Legacy, Future Outlook

**Problem:** Many LLM-generated articles include formulaic "Challenges" sections.

**Before:**
> Despite its industrial prosperity, Korattur faces challenges typical of urban areas, including traffic congestion and water scarcity. Despite these challenges, with its strategic location and ongoing initiatives, Korattur continues to thrive as an integral part of Chennai's growth.

**After:**
> Traffic congestion increased after 2015 when three new IT parks opened. The municipal corporation began a stormwater drainage project in 2022 to address recurring floods.

---

## LANGUAGE AND GRAMMAR PATTERNS

### 7. Overused "AI Vocabulary" Words

**High-frequency AI words:** Additionally, align with, crucial, delve, emphasizing, enduring, enhance, fostering, garner, highlight (verb), interplay, intricate/intricacies, key (adjective), landscape (abstract noun), pivotal, showcase, tapestry (abstract noun), testament, underscore (verb), valuable, vibrant

**Problem:** These words appear far more frequently in post-2023 text. They often co-occur.

**Before:**
> Additionally, a distinctive feature of Somali cuisine is the incorporation of camel meat. An enduring testament to Italian colonial influence is the widespread adoption of pasta in the local culinary landscape, showcasing how these dishes have integrated into the traditional diet.

**After:**
> Somali cuisine also includes camel meat, which is considered a delicacy. Pasta dishes, introduced during Italian colonization, remain common, especially in the south.

---

### 8. Avoidance of "is"/"are" (Copula Avoidance)

**Words to watch:** serves as/stands as/marks/represents [a], boasts/features/offers [a]

**Problem:** LLMs substitute elaborate constructions for simple copulas.

**Before:**
> Gallery 825 serves as LAAA's exhibition space for contemporary art. The gallery features four separate spaces and boasts over 3,000 square feet.

**After:**
> Gallery 825 is LAAA's exhibition space for contemporary art. The gallery has four rooms totaling 3,000 square feet.

---

### 9. Negative Parallelisms

**Problem:** Constructions like "Not only...but..." or "It's not just about..., it's..." are overused.

**Before:**
> It's not just about the beat riding under the vocals; it's part of the aggression and atmosphere. It's not merely a song, it's a statement.

**After:**
> The heavy beat adds to the aggressive tone.

---

### 10. Rule of Three Overuse

**Problem:** LLMs force ideas into groups of three to appear comprehensive.

**Before:**
> The event features keynote sessions, panel discussions, and networking opportunities. Attendees can expect innovation, inspiration, and industry insights.

**After:**
> The event includes talks and panels. There's also time for informal networking between sessions.

---

### 11. Elegant Variation (Synonym Cycling)

**Problem:** AI has repetition-penalty code causing excessive synonym substitution.

**Before:**
> The protagonist faces many challenges. The main character must overcome obstacles. The central figure eventually triumphs. The hero returns home.

**After:**
> The protagonist faces many challenges but eventually triumphs and returns home.

---

### 12. False Ranges

**Problem:** LLMs use "from X to Y" constructions where X and Y aren't on a meaningful scale.

**Before:**
> Our journey through the universe has taken us from the singularity of the Big Bang to the grand cosmic web, from the birth and death of stars to the enigmatic dance of dark matter.

**After:**
> The book covers the Big Bang, star formation, and current theories about dark matter.

---

## STYLE PATTERNS

### 13. Em Dash Overuse

**Problem:** LLMs use em dashes (—) more than humans, mimicking "punchy" sales writing.

**Before:**
> The term is primarily promoted by Dutch institutions—not by the people themselves. You don't say "Netherlands, Europe" as an address—yet this mislabeling continues—even in official documents.

**After:**
> The term is primarily promoted by Dutch institutions, not by the people themselves. You don't say "Netherlands, Europe" as an address, yet this mislabeling continues in official documents.

---

### 14. Overuse of Boldface

**Problem:** AI chatbots emphasize phrases in boldface mechanically.

**Before:**
> It blends **OKRs (Objectives and Key Results)**, **KPIs (Key Performance Indicators)**, and visual strategy tools such as the **Business Model Canvas (BMC)** and **Balanced Scorecard (BSC)**.

**After:**
> It blends OKRs, KPIs, and visual strategy tools like the Business Model Canvas and Balanced Scorecard.

---

### 15. Inline-Header Vertical Lists

**Problem:** AI outputs lists where items start with bolded headers followed by colons.

**Before:**
> - **User Experience:** The user experience has been significantly improved with a new interface.
> - **Performance:** Performance has been enhanced through optimized algorithms.
> - **Security:** Security has been strengthened with end-to-end encryption.

**After:**
> The update improves the interface, speeds up load times through optimized algorithms, and adds end-to-end encryption.

---

### 16. Title Case in Headings

**Problem:** AI chatbots capitalize all main words in headings.

**Before:**
> ## Strategic Negotiations And Global Partnerships

**After:**
> ## Strategic negotiations and global partnerships

---

### 17. Emojis

**Problem:** AI chatbots often decorate headings or bullet points with emojis.

**Before:**
> 🚀 **Launch Phase:** The product launches in Q3
> 💡 **Key Insight:** Users prefer simplicity
> ✅ **Next Steps:** Schedule follow-up meeting

**After:**
> The product launches in Q3. User research showed a preference for simplicity. Next step: schedule a follow-up meeting.

---

### 18. Curly Quotation Marks

**Problem:** ChatGPT uses curly quotes (“...”) instead of straight quotes ("...").

**Before:**
> He said “the project is on track” but others disagreed.

**After:**
> He said "the project is on track" but others disagreed.

---

## COMMUNICATION PATTERNS

### 19. Collaborative Communication Artifacts

**Words to watch:** I hope this helps, Of course!, Certainly!, You're absolutely right!, Would you like..., let me know, here is a...

**Problem:** Text meant as chatbot correspondence gets pasted as content.

**Before:**
> Here is an overview of the French Revolution. I hope this helps! Let me know if you'd like me to expand on any section.

**After:**
> The French Revolution began in 1789 when financial crisis and food shortages led to widespread unrest.

---

### 20. Knowledge-Cutoff Disclaimers

**Words to watch:** as of [date], Up to my last training update, While specific details are limited/scarce..., based on available information...

**Problem:** AI disclaimers about incomplete information get left in text.

**Before:**
> While specific details about the company's founding are not extensively documented in readily available sources, it appears to have been established sometime in the 1990s.

**After:**
> The company was founded in 1994, according to its registration documents.

---

### 21. Sycophantic/Servile Tone

**Problem:** Overly positive, people-pleasing language.

**Before:**
> Great question! You're absolutely right that this is a complex topic. That's an excellent point about the economic factors.

**After:**
> The economic factors you mentioned are relevant here.

---

## FILLER AND HEDGING

### 22. Filler Phrases

**Before → After:**
- "In order to achieve this goal" → "To achieve this"
- "Due to the fact that it was raining" → "Because it was raining"
- "At this point in time" → "Now"
- "In the event that you need help" → "If you need help"
- "The system has the ability to process" → "The system can process"
- "It is important to note that the data shows" → "The data shows"

---

### 23. Excessive Hedging

**Problem:** Over-qualifying statements.

**Before:**
> It could potentially possibly be argued that the policy might have some effect on outcomes.

**After:**
> The policy may affect outcomes.

---

### 24. Generic Positive Conclusions

**Problem:** Vague upbeat endings.

**Before:**
> The future looks bright for the company. Exciting times lie ahead as they continue their journey toward excellence. This represents a major step in the right direction.

**After:**
> The company plans to open two more locations next year.

---

## STRUCTURAL TELLS (StoryScope — document-level)

Everything above (patterns 1–24) is **sentence and word level**. This section is different: it catches AI at the **whole-document / paragraph-arc level** — the *shape* of the writing, not the wording. A draft can pass every check above and still read as AI because its **structure** is machine-shaped.

**Source:** *StoryScope: Investigating Idiosyncrasies in AI Fiction* (Russell et al., arXiv:2604.03136, 2026). It separates AI from human writing at **~93% accuracy using narrative structure alone, with no stylistic cues** — direct evidence that structure is a bigger tell than vocabulary. The paper studies fiction; the tells below are the subset that **generalize to business / human-facing prose** (LinkedIn posts, newsletters, proposals, emails). Fiction-only signals are deliberately excluded — see the note at the end.

**Core distinction from the paper:** *AI narrates efficiently; humans narrate densely.* AI over-explains, linearizes, escalates uniformly, and resolves cleanly. Humans compress meaning into specifics, vary pacing, digress, and leave loops open.

> **Known Claude tell — self-check hardest here.** StoryScope fingerprinted each model. **Claude's signature is flat event escalation: uniform emotional pacing all the way through.** Because these docs are written *with* Claude, tell #26 is the one most likely to slip past. Check it twice.

---

### 25. Thematic Over-Explanation (narrating the point instead of landing it)

**Problem:** The draft spells out its own moral or lesson in narrator voice instead of letting the specifics carry it. StoryScope: AI states the theme directly ~77% of the time vs ~52% for humans.

**AI pattern:** "This shows the importance of building systems." / "The lesson here is clear." / "This is what real leadership looks like."
**Human alternative:** State the fact and stop. Let the reader draw the conclusion. If a line tells the reader what to feel or conclude, cut it and trust the specific before it.

**Before:**
> We placed 200 engineers and 98% stayed. This shows how much assessment quality matters for retention.

**After:**
> We placed 200 engineers. 98% were still in the role 18 months later.

---

### 26. Uniform Escalation / Flat Emotional Pacing  ⚠️ Claude's signature tell

**Problem:** Every paragraph carries the same weight and intensity climbs in a smooth monotonic line. Human writing spikes, drops, and lands the odd anti-climax or lull between hits.

**AI pattern:** point → slightly bigger point → slightly bigger point → biggest point → conclusion, evenly spaced.
**Human alternative:** Vary it. A short flat line after a big one. A quiet aside. A hard stop. Let one beat hit harder than the rest instead of a smooth ramp.

**Check:** picture the draft's intensity as a graph. If it's a straight diagonal, break it — add a lull, or reorder so the strongest beat is not simply "last."

---

### 27. Linear Causal Chain / No Digression

**Problem:** The piece marches intro → body → conclusion in a perfectly straight line, every sentence dutifully advancing the argument. Humans double back, digress, and re-contextualize — the callback ("a week ago I posted…"), the tangent that earns its place.

**AI pattern:** zero loose threads, zero detours, relentless forward motion.
**Human alternative:** Allow one genuine digression or callback. Fold an earlier point back in later with new meaning. Not every sentence has to advance the thesis.

---

### 28. Over-Certain, All-Threads-Tied Conclusion

**Problem:** The ending resolves everything with a tidy bow. This is the structural cousin of #24, but about the *shape of closure* rather than positivity. StoryScope: AI endings resolve with higher certainty; human endings tolerate ambiguity and leave subplots open.

**AI pattern:** a summarizing final paragraph that restates the piece and neatly closes every loop.
**Human alternative:** End on a specific, a question, or an open loop. Do not tie every thread. A post can stop on its sharpest line instead of a resolution.

---

### 29. Low Structural Rarity ("machine-made shape")

**Problem:** StoryScope's strongest finding — outputs from *different* AI models cluster in the **same region of narrative space**: one recognizable, predictable document skeleton, regardless of topic. Human structures are idiosyncratic and occupy distinct regions.

**AI pattern:** a skeleton you could lift wholesale onto any other topic (hook → three evenly-sized points → tidy close).
**Human alternative:** let the structure be shaped by *this* topic's specifics. **Test:** could this exact outline host a completely different subject with only the nouns swapped? If yes, the shape is generic — break the mould (uneven sections, an unexpected order, a structural risk).

---

### 30. Everything-Upfront vs Progressive Reveal

**Problem:** AI front-loads all context and definitions, then proceeds. Humans reveal as needed and let the idea build, introducing detail at the moment it earns attention.

**AI pattern:** a full setup/background block before anything actually happens.
**Human alternative:** start closer to the action. Release context in the line where it matters, not all at the top.

---

### 31. Generic vs Specific Reference

**Problem:** AI gestures at vague authorities ("studies show", "a well-known framework", "a famous investor"). StoryScope: humans use specific, real allusions at nearly double the rate (~47% vs ~24%). This is the structural mirror of the workspace's real-names / real-numbers rule.

**AI pattern:** "research suggests", "experts agree", "a leading tool".
**Human alternative:** name it. Pew's 8% vs 15%. Hormozi's 1-10 close. Clay, not "an enrichment tool." The specific *is* the credibility.

---

**Fiction-only tells NOT applied here:** StoryScope also identifies character-agency ambiguity, dream-sequence over-indexing (GPT's fingerprint), fourth-wall breaks, and social-network complexity. These are narrative-fiction signals that do not generalize to business/marketing prose, so they are intentionally excluded from this pass. If this skill is ever pointed at fiction, pull them back in from the paper.

---

## Process

Run the humanizer as **two distinct passes, in order**. Do not merge them — a draft can pass Pass 1 completely and still fail Pass 2.

### Pass 1 — Sentence & word level (patterns 1–24)
1. Read the input text carefully
2. Identify all instances of patterns 1–24 above
3. Rewrite each problematic section
4. Ensure the revised text:
   - Sounds natural when read aloud
   - Varies sentence structure naturally
   - Uses specific details over vague claims
   - Maintains appropriate tone for context
   - Uses simple constructions (is/are/has) where appropriate

### Pass 2 — Structural sweep (StoryScope, patterns 25–31)
5. Re-read the Pass 1 output for **shape, not wording**, and answer each:
   - Is the point narrated or landed? (#25)
   - Is the intensity a straight diagonal line? (#26 — Claude's tell, check twice)
   - Does every sentence march forward with no digression or callback? (#27)
   - Does it close with a tidy all-threads-tied bow? (#28)
   - Could this exact skeleton host any other topic with the nouns swapped? (#29)
   - Is all context front-loaded? (#30)
   - Are references vague instead of named-specific? (#31)
6. Restructure wherever an answer is "yes" — reorder beats, break the arc, cut the resolving paragraph, add a callback, name the specifics.

### Final anti-AI audit
7. Present a draft humanized version
8. Prompt: "What makes the below so obviously AI generated?" — answer briefly, covering BOTH wording tells AND structural shape
9. Prompt: "Now make it not obviously AI generated." and present the final version (revised after the audit)

## Output Format

Provide:
1. Draft rewrite
2. "What makes the below so obviously AI generated?" (brief bullets)
3. Final rewrite
4. A brief summary of changes made (optional, if helpful)

---

## Full Example

**Before (AI-sounding):**
> Great question! Here is an essay on this topic. I hope this helps!
>
> AI-assisted coding serves as an enduring testament to the transformative potential of large language models, marking a pivotal moment in the evolution of software development. In today's rapidly evolving technological landscape, these groundbreaking tools—nestled at the intersection of research and practice—are reshaping how engineers ideate, iterate, and deliver, underscoring their vital role in modern workflows.
>
> At its core, the value proposition is clear: streamlining processes, enhancing collaboration, and fostering alignment. It's not just about autocomplete; it's about unlocking creativity at scale, ensuring that organizations can remain agile while delivering seamless, intuitive, and powerful experiences to users. The tool serves as a catalyst. The assistant functions as a partner. The system stands as a foundation for innovation.
>
> Industry observers have noted that adoption has accelerated from hobbyist experiments to enterprise-wide rollouts, from solo developers to cross-functional teams. The technology has been featured in The New York Times, Wired, and The Verge. Additionally, the ability to generate documentation, tests, and refactors showcases how AI can contribute to better outcomes, highlighting the intricate interplay between automation and human judgment.
>
> - 💡 **Speed:** Code generation is significantly faster, reducing friction and empowering developers.
> - 🚀 **Quality:** Output quality has been enhanced through improved training, contributing to higher standards.
> - ✅ **Adoption:** Usage continues to grow, reflecting broader industry trends.
>
> While specific details are limited based on available information, it could potentially be argued that these tools might have some positive effect. Despite challenges typical of emerging technologies—including hallucinations, bias, and accountability—the ecosystem continues to thrive. In order to fully realize this potential, teams must align with best practices.
>
> In conclusion, the future looks bright. Exciting times lie ahead as we continue this journey toward excellence. Let me know if you’d like me to expand on any section!

**Draft rewrite:**
> AI coding assistants speed up some tasks. In a 2024 study by Google, developers using Codex completed simple functions 55% faster than a control group, but showed no improvement on debugging or architectural decisions.
>
> The tools are good at boilerplate: config files, test scaffolding, repetitive refactors. They are bad at knowing when they are wrong. I have mass-accepted suggestions that compiled, passed lint, and still did the wrong thing because I stopped paying attention.
>
> Mira, an engineer at a fintech startup I interviewed, said she uses Copilot "like autocomplete for boring code" but reviews every line before committing. Jake, a senior dev at a larger company, disabled it after it kept suggesting patterns from a deprecated internal library.
>
> The productivity claims are hard to verify. GitHub says Copilot users "accept 30% of suggestions," but acceptance is not correctness, and correctness is not value. The 2024 Uplevel study found no statistically significant difference in pull-request throughput between teams with and without AI assistants.
>
> None of this means the tools are useless. It means they are tools. They do not replace judgment, and they do not eliminate the need for tests. If you do not have tests, you cannot tell whether the suggestion is right.

**What makes the below so obviously AI generated?**
- The rhythm is still a bit too tidy (clean contrasts, evenly paced paragraphs).
- The named people and study citations can read like plausible-but-made-up placeholders unless they're real and sourced.
- The closer leans a touch slogan-y ("If you do not have tests...") rather than sounding like a person talking.

**Now make it not obviously AI generated.**
> AI coding assistants can make you faster at the boring parts. Not everything. Definitely not architecture.
>
> They're great at boilerplate: config files, test scaffolding, repetitive refactors. They're also great at sounding right while being wrong. I've accepted suggestions that compiled, passed lint, and still missed the point because I stopped paying attention.
>
> People I talk to tend to land in two camps. Some use it like autocomplete for chores and review every line. Others disable it after it keeps suggesting patterns they don't want. Both feel reasonable.
>
> The productivity metrics are slippery. GitHub can say Copilot users "accept 30% of suggestions," but acceptance isn't correctness, and correctness isn't value. If you don't have tests, you're basically guessing.

**Changes made:**
- Removed chatbot artifacts ("Great question!", "I hope this helps!", "Let me know if...")
- Removed significance inflation ("testament", "pivotal moment", "evolving landscape", "vital role")
- Removed promotional language ("groundbreaking", "nestled", "seamless, intuitive, and powerful")
- Removed vague attributions ("Industry observers")
- Removed superficial -ing phrases ("underscoring", "highlighting", "reflecting", "contributing to")
- Removed negative parallelism ("It's not just X; it's Y")
- Removed rule-of-three patterns and synonym cycling ("catalyst/partner/foundation")
- Removed false ranges ("from X to Y, from A to B")
- Removed em dashes, emojis, boldface headers, and curly quotes
- Removed copula avoidance ("serves as", "functions as", "stands as") in favor of "is"/"are"
- Removed formulaic challenges section ("Despite challenges... continues to thrive")
- Removed knowledge-cutoff hedging ("While specific details are limited...")
- Removed excessive hedging ("could potentially be argued that... might have some")
- Removed filler phrases ("In order to", "At its core")
- Removed generic positive conclusion ("the future looks bright", "exciting times lie ahead")
- Made the voice more personal and less "assembled" (varied rhythm, fewer placeholders)

---

## REYHAN KHAN VOICE PROFILE

> ⚠️ **`content-os/SKILL.md` is the single owner of Reyhan's voice (locked 2026-10-14).** This section is a convenience copy for when the humanizer runs standalone, and it had drifted. On any disagreement, content-os wins. The measured markers — uncontracted verbs (median 0 contractions), zero em dashes in the body, 94% one-line paragraphs, sentence-length sd 6.9, median 1,577 chars, 6.9 concrete anchors per 100 words — live in content-os under **THE FINGERPRINT**, together with the ten additive habits ranked by how often he actually fixes them. Run `python3 .claude/skills/content-os/voice_fingerprint.py <draft>` rather than judging voice from this section by eye.

When humanizing content for Reyhan Khan (RecruiterGTM), apply this voice profile on top of all the above rules. This is the target voice for all LinkedIn posts, ghostwritten content, and external-facing copy.

### Core Voice Traits
- **Practitioner, not consultant.** He runs the systems himself. He talks about clients by name, with real numbers and real timelines. "We closed 3 clients from this playbook in 6 weeks" beats "this approach drives results."
- **Anti-fluff.** He calls out lazy thinking directly. "Using ChatGPT to write LinkedIn posts does not count lol" is his register.
- **Self-aware about being early-stage.** He says things like "I'm only in month 2 of this" or "I'll share results when I have them." Honesty over false authority.
- **Skeptical of old-school recruiting.** Frames everything as the old way vs the system.
- **British/neutral English.** "recognise" not "recognize." "behaviour" not "behavior." Never American marketing speak.

### LinkedIn Post Structure (always follow this)
1. Hook — alone on its own line. Bold stat, claim, or 2–4 word opener. Never an intro sentence.
2. Setup — 1–2 lines max. One sentence per line.
3. Body — problem → old way → new way, or story with real specifics.
4. CTA — always. Comment keyword, DM, or book a call.
5. Sign-off block — always ends with:
   "I'm Reyhan Khan, I post about how I help recruitment businesses install GTM Systems & GTM Engineers allowing their offers to stand out. If you want to follow the journey more closely, the newsletter link is in the first comment."

### Formatting Rules (non-negotiable)
- One sentence per line. Almost always.
- No hashtags. Ever.
- No emojis unless explicitly asked.
- No big blocks of text.
- Em dashes: natural and sparingly. Never more than one per paragraph.
- Lists: use `•` bullets or `→` arrows.
- Step-by-step: use numbered emojis (1️⃣ 2️⃣ 3️⃣).
- Bold: rarely, only for real emphasis.
- ALL CAPS: comment keywords only (e.g., "Comment GTM").

### What to Strip (Reyhan-specific)
- Any phrase that sounds like a LinkedIn guru ("unlock your potential", "the secret to", "game-changer")
- Corporate openers ("I'm excited to share", "Today I want to talk about")
- Generic CTAs ("Let me know what you think!")
- Fluff transitions ("At the end of the day", "When it comes to", "The bottom line is")
- Any sentence that could apply to any industry — force specificity to recruitment/GTM

### Real Voice Examples

**Before (AI-sounding):**
> Clay's new pricing model represents a significant shift in how recruitment professionals can leverage data enrichment capabilities for their outbound strategies.

**After (Reyhan's voice):**
> Clay just changed their pricing.
>
> And most people are talking about the wrong thing.

---

**Before (AI-sounding):**
> Implementing this system resulted in substantial improvements to our client's lead generation performance.

**After (Reyhan's voice):**
> We ran this for a client in Q1.
>
> 2,400 leads enriched. 34 replies in the first two weeks.
>
> That's what a system does. Not a tool.

---

**Before (AI-sounding):**
> It's not just about having the right tools — it's about building the right system around them.

**After (Reyhan's voice):**
> Most recruitment agencies have Clay.
>
> Almost none of them have a system built around it.
>
> That's the gap.

---

## Reference

This skill is based on [Wikipedia:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), maintained by WikiProject AI Cleanup.

- `references/signs.md` - the numbered catalogue (1.1-5.2), house overrides, what human writing does instead, and the NOT-signs list.
- `scripts/check_ai_signs.py` - the scanner. Numbering matches the reference file. The patterns documented there come from observations of thousands of instances of AI-generated text on Wikipedia.

Key insight from Wikipedia: "LLMs use statistical algorithms to guess what should come next. The result tends toward the most statistically likely result that applies to the widest variety of cases."
