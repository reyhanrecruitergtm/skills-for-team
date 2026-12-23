# Signs of AI writing - numbered catalogue and fixes

Source: Wikipedia, *Signs of AI writing* (WikiProject AI Cleanup), September 2026 edition.
The numbering matches `scripts/check_ai_signs.py`, so a scanner hit maps straight to a fix here.

**The point the guide keeps making, and the reason this file exists:** the signs are *symptoms*.
Models regress to the most statistically common phrasing, so specific facts get smoothed into
generic, important-sounding statements. Swapping a flagged word for a synonym, or an em dash for
an en dash, hides the symptom and keeps the problem. Fix what the sentence is **doing** (puffing
up, hedging, correcting a misconception nobody raised), not the word that tripped the scanner.

---

## House overrides (ours win where stricter)

| Guide says | We say |
|---|---|
| Em dashes: one or two in a long piece is fine | **Default zero. Max one in a long piece. Never in an email.** [[feedback_em_dashes]] |
| Headings: sentence case | Sentence case **and plain English** - no metaphors, no jargon, stranger-test each one. [[feedback_plain_english_headings]] |
| (not covered) | The RecruiterGTM banned-phrase list is additional and absolute. Run `content-os/banned_terms_check.py` as well. [[feedback_banned_copy_phrases]] |
| (not covered) | "inside" capped at 2 per document. |

---

## 1. Content

**1.1 Undue significance, legacy, broader trends.** Ordinary facts get a sentence about why they
matter. *Watch:* stands/serves as, is a testament, crucial/pivotal/key role or moment, underscores
its importance, reflects broader, setting the stage for, evolving landscape, indelible mark.
*Fix:* delete the significance sentence, or replace it with a specific fact that shows the point.
> The institute was established in 1989, marking a pivotal moment in the evolution of regional statistics.
> → The institute was set up in 1989. It was Spain's first regional statistics office.

**1.2 Canned notability / media coverage.** Proving importance by listing where something was
covered. *Watch:* independent coverage, featured in, trade publications, active social media
presence. *Fix:* say what the thing is or did. Cite coverage only as a source for a specific claim.

**1.3 Superficial -ing analysis.** A participle clause tacked on that interprets without adding
information. *Watch:* ", highlighting/ensuring/reflecting/showcasing...", valuable insights.
*Fix:* cut the clause. If the interpretation matters, make it its own sentence with evidence.
> The station has 8 tracks, reflecting its continued relevance in the regional transportation landscape.
> → The station has 8 tracks and 6 platforms.

**1.4 Promotional / brochure language.** *Watch:* boasts a, vibrant, nestled, in the heart of,
diverse array, world-class, seamless, state-of-the-art, commitment to. *Fix:* replace the adjective
with the fact that would earn it, or drop it.

**1.5 Vague attribution.** *Watch:* experts say, observers note, studies show, widely regarded,
industry reports, "such as" in front of what is actually a complete list. *Fix:* name the source,
state it as your own view, or cut it. (Our [[feedback_preflight_check]] already forbids orphan stats.)

**1.6 Challenges-and-future-prospects formula.** "Despite its..., X faces challenges... Despite
these challenges..." *Fix:* if a problem is real, state it plainly where it belongs. Drop the wrap-up.

**1.7 Title-defining lead.** "X refers to..." *Fix:* start with the subject. "A catchment area is
the area a hospital draws patients from."

**1.8 "X and Y" headings.** Paired headings built to sound complete ("Awards and recognition").
Keep a heading only if the section needs it.

## 2. Language and grammar

**2.1 AI vocabulary density.** One or two is normal; several in one piece is the strongest tell.
*Watch:* additionally (opening a sentence), delve, crucial, pivotal, tapestry, testament,
meticulous, interplay, garner, bolster, underscore, foster, enhance, showcase, leverage, robust,
landscape (abstract), vibrant. *Fix:* the ordinary word, or cut. Do not just swap a synonym.

**2.2 Avoiding is / are / has.** *Watch:* serves as, functions as, represents, boasts, features,
maintains, offers (meaning "has"), "began his career as" (was). *Fix:* use is/are/has.

**2.3 Vague association.** "was associated with", "in connection with". *Fix:* state the actual
relationship. "In 2017 she was CEO of ExampleCorp."

**2.4 Negative parallelism.** Correcting a misconception nobody raised. "Not only... but also",
"It's not just X, it's Y", "not X but Y", "no X, no Y, just Z", overused "rather than".
*Fix:* state the positive claim alone. Keep a contrast only when a reader genuinely would assume
the opposite.

**2.5 Rule of three.** Triplets used for rhythm: "fast, reliable, and secure". *Fix:* keep lists
that are really lists of facts; otherwise pick the one item that matters. Deliberate punchy
triples are fine - this is about hollow ones.

**2.6 Elegant variation.** Synonym-cycling one noun (the artist... the painter... the creative).
*Fix:* repeat the plain noun, or use a pronoun.

## 3. Style and formatting

**3.1** Title Case headings → sentence case. **3.2** Boldface everywhere → bold nothing in body
prose. **3.3** Bold-label bullets ("**Scalability:** The system...") → prose, a plain list, or a
real table. **3.4** Em dash overuse → rewrite with ordinary punctuation; never substitute an en
dash. **3.5** Emoji as formatting → remove (our numbered 1️⃣2️⃣ lists and ✔️ stacks in offer sends
are house style and exempt). **3.6** Tiny two-row tables → one sentence. **3.7** Mixed curly and
straight quotes → match the surrounding convention. **3.8** `---` between every section → remove.

## 4. Text meant for the chat user

**4.1** "I hope this helps", "Certainly!", "Great question", "Let me know if...", "In this section
we will discuss..." → delete. **4.2** Knowledge-cutoff disclaimers and speculation about gaps →
if something is genuinely unknown, say so once, concretely, with what the reader should do.
Never pad a gap with speculation. **4.3** Placeholders ("[Your Name]", INSERT_URL) → fill or remove.

## 5. Older-model habits

**5.1** "It's important to note", "it is worth noting", "may vary", "keep in mind" → state the
thing. "Hours may vary" → "Hours change in winter." **5.2** Section summaries and "In conclusion",
"Overall", "Ultimately" → end on the last new fact.

---

## 6. What human writing does instead

- Plain is/has sentences: "there is a", "it has a".
- Plain words: wrote not authored, moved not relocated, used not utilised, tried not attempted,
  died not passed away, before not prior to, to not in order to.
- Definite statements where true: "is the only", "was the first".
- Ordinary hedges and intensifiers: "very", "perhaps", "tends to".
- **Specific, unusual facts.** AI text regresses to the generic ("a revolutionary titan of
  industry"); human text keeps the odd detail ("inventor of the first train-coupling device").

---

## 7. NOT signs - do not "fix" these

The guide lists these as ineffective indicators. Changing them wastes effort and usually makes the
text worse. This section exists because over-correction is its own failure mode: a draft sanded
down to satisfy a checklist reads as processed, which is the thing we were avoiding.

- **Perfect grammar.**
- **Mixing casual and formal registers.**
- **"Bland" or formal prose in general, or long words in general.**
- **A single transition word on its own.**
- **Unsourced content.** (Separate issue - our preflight rule covers stats.)
- **Correct formatting.**

**Never rewrite quoted material** - a real person's words, a title of a work, or legal text - to
remove a sign. If Reyhan's own sent copy contains a "sign", it is his voice and it stays.

---

## Preservation rules for every rewrite

1. **Keep every fact, number, name, date, link and claim.** De-AI'ing changes how things are said,
   never what is said. If a sentence was only padding, delete it; if it carried a fact, keep the fact.
2. **Never invent a fact to replace puffery.** If the specific detail that would earn the adjective
   is not available, ask, or write the plain version without it.
3. **Keep the author's voice and conventions:** person (I/we/you), British/neutral spelling, tone,
   formatting system, and length limits (SEO titles ~60 chars, meta descriptions ~155, button labels).
4. **Re-scan to zero.** A hit kept on purpose (a quotation, a proper noun, a word used literally)
   is fine - say so in the report.
