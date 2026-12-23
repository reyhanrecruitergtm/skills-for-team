# Agreement Generator Skill

Generate PDF service agreements for RecruiterGTM: managed pilots and retainers (Daniel Cheetham template) and community bundle sales (rule I, `community_agreement.py`).

---

## Locked Rules

### A. No outcome commitments inside the agreement
- A1. NEVER add target conversation counts, placement counts, meeting volumes, or revenue figures to any section of a signed agreement. Benchmarks (5-10 DM convos/mo, 30-50 candidate convos/mo, 50k-100k impressions/mo) live in proposals and sales conversations ONLY.
- A2. Section 1 (Scope) lists ONLY: 1.1 What Is Included · 1.2 Community Access · 1.3 What Is Not Included · 1.4 Additional Projects. No "Target Outcome" subsection. Ever.
- A3. The ONLY place outcome language appears in the contract is Section 8 (Limitation of Liability), which DISCLAIMS guarantees ("RecruiterGTM makes no guarantees regarding specific revenue outcomes, response rates, or meeting volumes…").
- A4. Sole exception: client explicitly asks for a benchmark in the contract AND Reyhan confirms for that specific deal. Justin Daleo's "5 qualified conversations/month" in Section 2.2 was an exception — never copy into other agreements. If another client asks, flag to Reyhan before adding.
- A5. **An approved A4 exception goes through the gate by name, never by rewording (added 2026-12-11, Jordan Schafer).** Pass `outcome_approved="<who asked, who confirmed, when>"` to `run_or_die()`; G-OUTCOME-1 then prints the clause as `W-OUTCOME-APPROVED` instead of failing. Never dodge the regex by spelling the number out or renaming the heading.

### B. Legal entity
- B1. Use RecruiterGTM LLC, 447 Broadway, NY 10013. **WYOMING governing law** (state of formation). Old entity (The Ops Agent Lda.) is retired — never use on new agreements.
- B0. **Agreement naming (locked 2026-07-02).** Every agreement title AND PDF filename starts with **"RecruiterGTM"**, never a bare "GTM". E.g. "RecruiterGTM Talent Placement Agreement - [Client]", "RecruiterGTM Engine Management Service Agreement". Applies to both the on-page header title and the saved filename. Rename any "GTM ..." title/filename to "RecruiterGTM ...".
- B0-2. **Save location (locked 2026-07-02).** Every agreement PDF copies to **`~/Desktop/agreements/`** — the canonical home for ALL agreements. This is the exception to the general `~/Desktop/Clients/<client>/` deliverable rule; agreements do NOT go in per-client Desktop folders. Keep the source generator script in `projects/<client>/`.
- B2. **Client service agreements use the SHORT address and NO EIN.** The SERVICE PROVIDER block reads only "RecruiterGTM LLC / 447 Broadway / New York, NY 10013, USA / Represented by: Reyhan Khan, CEO / reyhan@recruitergtm.com". Do NOT add "2nd Floor, 3452" suite detail. Do NOT add EIN 35-2960233. The full address + EIN are reserved for invoices, the officer employment contract, and banking/KYC docs — never on client-facing service agreements. (Locked 2026-06-01.)
- B3. **Governing law is Wyoming (locked 2026-06-04).** RecruiterGTM LLC is a Wyoming-formed LLC (filed 2026-04-30). All new agreements use Wyoming governing law and Wyoming court jurisdiction. NY is the mailing address only. Do NOT use New York governing law on any new agreement. Standard clause: *"This Agreement shall be governed by and construed in accordance with the laws of the State of Wyoming, USA (the state of formation of RecruiterGTM LLC). Any disputes arising under this Agreement shall be subject to the exclusive jurisdiction of the courts of Wyoming."*

### C. Community access clause
- C1. Every pilot and retainer agreement MUST include the 12-month community access clause. **Pilot clients get the STANDARD community service** -- the same list a community-bundle buyer gets: both weekly Q&As (Wednesday strategy + Friday GTM systems implementation), and **every community member discount and offer applies to them** (Reyhan, 2026-10-31). Never skip.
- C1a. **Never hand-type the community bullets.** Every generator renders them from `community_clause.community_items()`, which reads `community_agreement_defaults.json` -> `membership_items`, the ONE list for every agreement type. Change the community offer there and every agreement follows. `preship_check.py` G-COMM-2 (both Q&A days) and G-COMM-3 (discounts line) fail the PDF otherwise. Why: the pilot clause was copied from an old reference note and shipped Sean McDermott a single generic Q&A line and no discounts line.
- C1b. **The discounts line always names offshore talent hiring and in-person mastermind events (locked 2026-11-06, Reyhan).** Clients can use community discounts on both, on every agreement type. The wording lives in `membership_items`; `preship_check.py` G-COMM-4 fails a pilot or retainer PDF without it. Never state a discount percentage in an agreement.
- C2. **Existing community members (locked 2026-08-05, Reyhan — Youri Pinard agreement):** when the client already holds a community membership from a prior purchase, Section 1.2 references that membership as SEPARATE, running on its own original 12-month term, and states the agreement "does not modify, extend, or renew" it. Never restate the 12 months as starting from the agreement's Effective Date — that silently renews a membership they already paid for.

### D. Standard deliverables — cross-check before shipping (locked 2026-06-04)
- D1. **Before finalizing Section 1.1 "What Is Included" for ANY OutboundOS or SourcingOS agreement, cross-check `/memory/reference_standard_deliverables.md`.** Every locked deliverable in that file must appear in the agreement. No exceptions.
- D2. **SourcingOS-specific reminder:** the deliverables list MUST include **"4 evergreen role pipelines running in parallel"** (one funnel per repeatable open role). Always **4**. After listing the 4 roles, ALWAYS add that they can be swapped for any other roles at the client's preference during the engagement. Non-negotiable and was missed once already — never skip again.
- D3. **OutboundOS-specific reminder:** the deliverables list MUST include **4 custom intent playbooks (signal-triggered sequences)** plus value-first copywriting per playbook. Always say **4** — never "3-4" or any range. Don't compress these into one line.
- D5. **Never name individual Claude skills (locked 2026-11-06, Reyhan).** The Claude deliverable in Section 1.1 is always: "Claude Ops Manager installed with 5 core skill files, MCP connections, and a collaborative installation and coaching call." Never copy a proposal's named skills list into an agreement. Why: Ahamed Wadood's draft listed five named skills from his proposal, which committed us to one specific build. Same rule as proposal-generator C2c-skills.
- D4. **Why locked:** Reyhan flagged 2026-06-04 that the 4 SourcingOS role pipelines were missed in Mo Adris's agreement. The standard deliverables memory file is the canonical source — always check it before locking Section 1.1.

### I. Community members get an agreement too (locked 2026-09-07, expanded 2026-09-08)
- I1. **Every community-bundle sale gets a written agreement.** Until 2026-09-07 we only papered pilots, retainers, placements, partnerships, and contractors -- community members got nothing. Anyone buying the community bundle now receives a **RecruiterGTM Community Membership & Build Agreement** before they pay.
- I2. **Never use the pilot template for a community sale.** A community bundle is a ONE-TIME fee covering a one-time build plus a fixed membership term. No 90-day pilot, no monthly retainer, no month-to-month extension, no recurring billing.
- I3. **Liability caps at the total fee paid**, not "3 months fees" -- there are no monthly fees to count.
- I4. **Generator is config-driven, never copy-paste.** `python3 .claude/skills/agreement-generator/community_agreement.py --config <client>.json`. Accepts `--config -` (stdin) so n8n can pipe Attio merge fields in. Do NOT fork a per-client copy.
- I5. **Client config lives in `projects/<client>/`**; the PDF still copies to `~/Desktop/agreements/` per B0-2. The generator **refuses to overwrite** an existing PDF without `--force` -- a re-fired workflow must never clobber a countersigned copy.
- I6. **Set `existing_member: true`** when the buyer already holds a membership. This branches Sections 1.2, 2.2 and 3 together, so the agreement never re-terms or re-charges a membership they already paid for (C2).
- I7. **`fee_display` and `build_items` MUST come from the client config.** They are deliberately absent from `community_agreement_defaults.json` so an empty Attio merge field fails loudly instead of silently shipping the standard $4,000 price or a scope the client never bought. The generator validates the client payload BEFORE merging defaults.
- I8. **Rule A is enforced in code, not by convention.** `check_no_outcomes()` scans every config string for lead/meeting/placement counts, per-week and per-month rates, "guarantee", "revenue", and "ROI", and exits non-zero. This exists because the merge path runs from proposal copy (which legitimately says "~150 qualified leads a week") straight into a contract. Never disable it; fix the config instead.
- I9. **Price the discount in the config, not the template.** Standard bundle is $4,000 one-time (decisions/log.md 2026-08-15). A discount is a `fee_display` override with the reason in that client's `_comment`. First use: Amber Crowe at $3,500. **Check a matching payment link exists before sending** -- the standard community checkout is $4,000, so a discounted deal needs its own link or the contract and the payment surface disagree.
- I14. **The community deal is: 12 months of community + support, plus a DFY build that comes with it. Membership renews for successive 12-month terms; the client cancels before a renewal date if they want. That is the whole commercial structure** (Reyhan, 2026-09-08, emphatically). The build is one-time and is never repeated or re-charged on renewal; a client who cancels keeps it.
- I14b. **NO refund mechanics. NO fee allocation. Do not add either.** "The fee is non-refundable" is the entire refund position. A QC pass will flag that Section 9 promises no remedy and that the fee is not apportioned between build and membership -- that is deliberate, not a defect. **Adding a refund promise or a build/membership split is a COMMERCIAL decision and is never a drafting fix.** This was got wrong once: a QC recommendation was accepted into a batch labelled "mechanical fixes", which put an uninstructed refund regime and an invented 60/40 allocation into a client contract. If a QC gate raises it again, bring it to Reyhan; do not implement it.
- I14c. **Rule H1 (no auto-renewal) governs PILOTS AND RETAINERS, not this.** The community membership does renew. H1 exists to stop a 90-day pilot silently rolling into a longer paid engagement; an annual membership that renews with a free cancel window is a different product and a different intent.
- I10. **Course description comes from `community-os/SKILL.md` B1, never from proposal copy.** Canon is **5 stages (RecruiterOS, OperatorOS, OutboundOS, TrackingOS, ContentOS), "40+ lessons"** -- never an exact module count, and SourcingOS is NOT a stage. The proposal HTML says "5 pillars, 25 modules"; that is wrong for a contract and was caught in QC on the first build.
- I11. **Section 8 (Data Protection and Responsible AI Use) is mandatory** and covers: business/enterprise AI plan required with a DPA, never a personal plan · we do not train on client data · sub-processor list on request · 72-hour breach notice · return or destroy within 30 days · meaningful human review in any decision about a person · client owns the AI-transparency and data-subject notification duties · **never promise zero retention** (enterprise-only, and prompts are retained 30 days even under ZDR since June 2026). Based on Hamza's EU compliance research, 2026-09-08.
- I12. **Schedule 1 is the DPA and it ships INSIDE the agreement — but ONLY for a client with EU/UK data exposure (scoped 2026-09-10, Reyhan: "This is not a EU client, we don't need data processing section").** Set `include_dpa: false` for a US-only client; the generator then drops the schedule AND every body cross-reference to it (8.1, 12.7 Survival, 13 Entire Agreement) — a clause incorporating a schedule that is not in the document is a real defect, caught by `preship_check.py` G-DPA-2. Amber Crowe keeps it (Copenhagen roles + a UK folder); Falzarano and Curtin do not. Where the DPA is dropped, the **Claude Team/Enterprise requirement still stays** as a commercial term in Client Responsibilities — it is what keeps candidate records out of a training set, which is not a GDPR question. Original rule: (Reyhan, 2026-09-08 -- "make sure it's part of our agreements"). Rendered by the shared `dpa_schedule.py` module so pilots and retainers can `from dpa_schedule import render_dpa` and append the same one. Structured against the mandatory content of GDPR Article 28(3): subject matter/duration, documented instructions, personnel confidentiality, security, sub-processors, data-subject-rights assistance, breach + DPIA assistance, deletion/return, audit, transfers, plus Annexes A (processing description), B (security measures), C (sub-processors).
- I12b. **The DPA has TWO parts on purpose.** Part A = RecruiterGTM as **Processor** for data already in the client's systems (settled). Part B = RecruiterGTM as **independent Controller** for research we source ourselves (TAM / market map), because we choose the sources, vendors and criteria -- per Hamza's research that is likely our role, not the client's. Never paper the client as controller of data we sourced; it is inaccurate and dumps an Article 14 burden on them that is probably ours.
- I12c. **Part B states the controller ROLE but promises no specific Article 14 method.** Reyhan has not chosen between notifying, relying on the disproportionate-effort exemption, or importing less. A promise we might not keep is worse than acknowledging the role. Do not add a notification commitment until that decision is made.
- I12d. **Never reproduce the Standard Contractual Clauses.** Clause 12 references them; the SCC form is prescribed and module selection is a legal call. Same for the UK IDTA.
- I13. **A2's subsection names do not apply to this type.** Section 1 here is 1.1 Done-For-You Build · 1.2 Community Membership · 1.3 What Is Not Included · 1.4 Additional Projects. Structurally compliant with A2 (four subsections, no Target Outcome).

### H. Pilot ends at day 90 and the way forward is agreed together (locked 2026-12-02, Reyhan)
**Scope: pilots and retainers.** Community bundle agreements renew annually (rule I14/I14c). The Lite Retainer has its own structure (H5).
- H1. **Every pilot ends at day 90 and does not renew automatically.** Section 2.2 "End of Pilot: Way Forward Agreed Together" states the 90-day pilot is the full extent of the Client's commitment, does not renew automatically, and the Client pays the three monthly payments and no further service fees under this Agreement. Reyhan, 2026-12-02 (Analog Solutions): "We will decide mutually in the last 2 weeks of the pilot about the engagement after 90 days... I want this to be the standard going forward for all agreements unless I say differently." **Reference wording: `projects/analog-solutions/generate_analog_solutions_agreement.py`.**
- H1a. **The decision window is the final 14 days, day 76 to day 90, with both dates written in.** The Parties agree the way forward together in that window.
- H1b. **A day-85 review call is contractual**, in Section 2.2 and in the Month 3 phasing in Section 2.1 ("Review call on or around day 85 covering performance and the way forward").
- H1c. **Section 2.2 names the three post-pilot options, every time:** (1) continuing the managed engagement with RecruiterGTM at a discounted monthly fee; (2) hiring an in-house team member through RecruiterGTM to run the system; (3) the Client running the system themselves, with RecruiterGTM's support through the RecruiterGTM community set out in Section 1.2. **Never write the discount amount or percentage** -- it is set at the day-85 call.
- H1d. **Any continuation is by written agreement of both Parties.** Where none is agreed, the engagement concludes at day 90, no further payment is charged, and everything built stays in the Client's own accounts.
- H2. **Carry it through the rest of the agreement:** fee banner "USD $X per month for 3 months -- charged every 30 days" · 3.1 the link charges the second and third payments only · 3.4 "No payment is charged beyond the three monthly payments above unless the Parties agree a continuation in writing, as set out in Section 2.2" · 6.3 handover at the end of the pilot · 8.2 the engagement concludes at day 90 without either Party giving notice and does not renew automatically. **The 90 days stay a fixed commitment (8.1).**
- H3. **Month to month is now the exception, only on Reyhan's say-so for a named client.** Pass `month_to_month_approved="<who asked, when>"` to `run_or_die()` and the gate checks the month-to-month + 14 days' notice structure instead. Never choose it yourself. History: the 2026-09-18 default (rolling month-to-month, opt-out day 76-90, 14 days' notice, first used for Dan Curtin) was retired on 2026-12-02; it had replaced the 2026-08-29 opt-in, which replaced "90 days -> 6 months auto-renew". Generators built under the 2026-09-18 default carry `month_to_month_approved` so they still regenerate. Eddie Halkett, Vince Dorazio and Troy Wood pre-date the named options and pass the legacy `no_renewal_approved`; never use that flag on a new agreement.
- H4. **No notice period appears in a standard pilot** -- there is nothing to give notice on. Notice periods exist only on a month-to-month exception (14 days) or the Lite Retainer (30 days).
- H5. **OutboundOS Lite Retainer (new offer, 2026-10-31, Reyhan; first client Patrick Henn / UniqOne, USD $1,000/mo).** Lead refresh across the client's existing live campaigns + one monthly review call. NO reply handling, Slack channel, weekly calls, new campaigns or copy. Month to month from day one, no minimum term, **30 days' written notice** either side. Template: `projects/patrick-henn/generate_patrick_henn_lite_agreement.py`. A notice period other than 14 days is gated, not waived: pass `notice_days=30, notice_reason="<who agreed, when>"` to `run_or_die()`; that switches the gate to the month-to-month structure, G-RENEW-1 checks for 30 days and G-RENEW-3 fails any leftover "14 days".

### G. Signature-block dates (locked 2026-08-29, Reyhan)
- G1. **Only the Service Provider (Reyhan / RecruiterGTM LLC) signature block carries a date**, populated with the date the agreement is prepared/sent (today's date). **Client signature blocks have NO date field** — remove the "Date:" line entirely from every client block, leaving Name / Title / Signature only. Never leave a blank "Date: ____" line on the client side.

### F. Approval gate BEFORE building the PDF (locked 2026-08-28, Reyhan)
- F1. **NEVER generate/save the agreement PDF first.** For any agreement, present the deliverables + key terms (scope, pricing, dates, ramp) **in chat as text FIRST** and wait for Reyhan's explicit approval. Only after he approves do you run the generator and save the PDF. Applies even when a proposal already exists and terms look settled.
- F2. Do not run the generator script, write to `~/Desktop/agreements/`, or create any client-facing agreement file until F1 approval is given. Drafting the Python generator is fine to prep, but do not execute/output the PDF pre-approval.
- F3. **Redrafting from the other side's feedback: answer only what either party actually raised (locked 2026-11-26, Reyhan).** Don't invent mechanics nobody asked for (approval workflows, carve-outs for hypothetical edge cases) or put "what if" questions to Reyhan about them. Use the simplest wording that captures what the two of them said. Why: on the Mo Adris v2, a carve-out for community-wide promotions turned into a debate about whether Reyhan needed Mo's approval inside his own community. Mo never raised it.

### J. Pre-ship gates — run the script, never the memory (locked 2026-09-10)

**`python3 .claude/skills/agreement-generator/preship_check.py "<agreement.pdf>" --type pilot|community [--eu]`**

Runs against the **generated PDF, not the generator source** — every defect found on 2026-09-10 was visible only in the rendered output. Exit 0 = clear to send. Exit 1 = listed failures, do not send. Same principle as content-os `banned_terms_check.py`: the pass is earned by running it, never asserted from memory.

Gates enforced:

| Gate | Checks |
|---|---|
| `G-ENTITY-1..5` | Filename prefixed "RecruiterGTM" · Wyoming law present · New York law absent · "Ops Agent" never appears · no EIN or suite detail on a client-facing agreement |
| `G-SIG-1..3` | Exactly one `Date:` field, Service Provider only · client block undated · client `Title:` is the person's **role**, never a bare company name |
| `G-SCOPE-1` | No `Week-N` / `Month-N` prefix inside Section 1.1 |
| `G-VENDOR-1` | No outreach/sending platform named anywhere |
| `G-DEP-1` | Any dated milestone carries a Client-dependency clause |
| `G-AI-1` | No agreement requires a Claude Pro/Max plan |
| `G-DPA-1/2` | Schedule 1 present iff `--eu` |
| `G-OUTCOME-1` | No lead/meeting/placement counts, no guarantee, no ROI (A1–A3), with the permitted disclaimers carved out |
| `G-XREF-1/2/3`, `W-XREF-AIM` | Every `Section N.N` pointer resolves to a clause that exists · sub-clause numbering is contiguous · a `Notwithstanding Section X` actually aims at a restrictive clause · prints the full pointer-to-clause map for eyeballing |
| `G-RENEW-1/2/4/5`, `G-COMM-1`, `G-NONCIRC-1`, `G-LIAB-1` | Type-specific (pilot): does not renew automatically, no month-to-month, the three post-pilot options named, day-85 review (rule H; `--month-to-month-approved` or `--notice-days` switch to the month-to-month checks) + 12-month community + $8,000 buy-out; liability capped at total fee paid (community) |

The rules behind the gates that were not already written down:

- J1. **Section 1.1 carries SCOPE, not SCHEDULE.** Never a `Week-1` / `Month-2` prefix on a deliverable — pinning a one-off session to a named week turns a slipped diary date into a scope breach. Phasing belongs in Section 2.1. **Cadence words stay** (weekly reporting call, overnight brief, same-day SLA): frequency is part of what is delivered, a weekly call is a different deliverable from a monthly one.
- J2. **Enrichment vendors stay, outreach platforms never appear.** The enrichment stack (Apify, Prospeo, Clay, Exa, Apollo) is named per D1. Sending platforms (Instantly, HeyReach, Dripify, SourceWhale, Warmup Inbox, HyperTide, Lemlist) are **never** named in an agreement — the platform choice can change mid-engagement, and naming one binds us to it. Those belong in the proposal and the tech stack analysis.
- J3. **Client `Title:` is the person's role, never the company.** "Nitruc, Inc." in a Title field is wrong; "Founder, Nitruc, Inc." is right. If the role is not confirmed anywhere we hold, **omit the Title line entirely** — the Parties table already names the company. Never guess a title.
- J4. **Every dated milestone needs a Client-dependency clause.** Any agreement promising a date ("launched by the end of week 4") states that the timeline assumes the Client provides access, input and approvals in a reasonable period, and that milestones move by the length of any delay while the fee continues. The community template had this; the pilot template did not, so every date read as an unconditional promise.
- J5. **Never require a Claude Pro or Max plan where client personal data is connected.** Those are personal plans: opt-out training, no DPA. Team or Enterprise only. Re-verify tiers and prices against `reference_claude_plans_for_clients.md` before quoting — never from memory.
- J6. **Cross-document consistency before sending.** Anything promised on the pricing card or proposal going out with the agreement must appear in Section 1.1, and vice versa. Falzarano's card promised niche discovery while his agreement did not list it, caught only by reading both side by side.
- J11. **Restructure the bodies, renumber the pointers.** Every `Section N.N` cross-reference must resolve to a clause that exists in the SAME rendered PDF. Enforced by `G-XREF-1/2/3`, which also fails on a numbering gap (the signature of a half-done renumber) and prints every pointer next to the clause it resolves to, because a reference can exist and still aim at the wrong clause. **Why locked:** Jeff Beutel's agreement (sent 2026-09-28) referenced Sections 2.3, 2.4 and 2.5. The superseded 3-option version had 2.1-2.5 (What Every Option Includes · Engagement Options · How the Options Differ · Build Phasing · End of Term); the single-option rebuild collapsed section 2 to 2.1-2.2 and absorbed Build Phasing into 2.1 and the extension clause into 2.2, but the prose pointers were never renumbered. He also found `Notwithstanding Section 3.4` where the clause being overridden was 3.3 No Refunds — an existence check alone would have passed that, which is why `W-XREF-AIM` and the printed map exist. **The client found both, we did not** — the same failure mode as J8. A sweep of all 71 agreements on 2026-09-30 found one other live defect: Darren Simmons (sent 2026-09-27) carries DPA-schedule pointers to body Sections 8.2 and 8.4 that do not exist in his agreement, which is the J8 shared-module class of bug showing up a second time in the same document.
- J10. **A bespoke clause is not drift until the call says otherwise.** Before flagging or removing a clause that appears in only one agreement, check that client's transcript. Jeff Beutel's Section 5 was nearly removed as an uninstructed refund regime; the call showed Reyhan had promised it verbatim.
- J9. **Every client fact is DECLARED, and every generator gates its own output.** Two mechanics, both mandatory on any new agreement: (1) copy `client_facts.template.json` into the client's project folder as `client_facts.json` and fill in country, statutes, ATS and currency before generating; gate **G-FACT-1** scans the rendered PDF against `client_facts_vocab.json` and fails on any term you did not declare, because an undeclared fact is a fact inherited from someone else's agreement. (2) End the generator with `from preship_check import run_or_die` / `run_or_die(out_path, "<type>", eu=..., facts=...)` — a PDF that fails is **deleted**, so a defective agreement never sits on disk waiting to be attached. A gate you have to remember to run is the failure mode it exists to prevent.
- J8. **A shared module never carries one client's jurisdiction.** `dpa_schedule.py` was authored for an Australian client and hardcoded "the Client is established in Australia" plus the Australian Privacy Act. It rode verbatim into a UK client's signed agreement (Darren Simmons / EISG, sent 2026-09-27) — **the client found it, we did not**. `dpa_client_establishment` and `dpa_applicable_laws` are now REQUIRED per-client config: the module raises rather than defaulting, because a silent default is what shipped the error. Gate `G-DPA-3` cross-checks the DPA's stated establishment against the party block. Any text that names a country, a statute or a currency is per-client — read it in the rendered PDF before sending, never assume the module is neutral.
- J7. **The payment rail exists before the agreement goes out.** Check `reference_checkout_links.md` for a link at the exact agreed price. A discounted deal needs its own link or the contract and the checkout disagree (extends I9).

### E. Visual theme — black & white only (locked 2026-07-22)
- E1. Agreements are strictly black & white. Section headings, title, and divider rules are BLACK — never the brand violet (#8A00FF) or any other accent color. Body text black/dark grey only.
- E2. This applies to every agreement output (PDF, docx, HTML print source) — client service agreements, officer/employment agreements, talent placement agreements, all of them. Brand color stays in proposals, decks, and marketing docs; never in agreements.

### K. Talent placement agreements follow Reyhan's standard template (locked 2026-10-31, Reyhan)
- K1. **Every talent placement agreement (recruiter, sourcer, GTM Engineer, Ops VA) uses the standard placement template.** Clause text lives in `placement_template.md`; the reference build is `projects/rachel-biggs/generate_rachel_biggs_placement_agreement.py`. Copy that generator and change only the deal facts. Never build one from the pilot template or from an older one-off (Theodora, Giles, Yael).
- K2. **Section order is fixed:** 1 Scope (1.1 Placement · 1.2 Search Process & Timeline · 1.3 Training · 1.4 90 Days of 1:1 Coaching & Support · 1.5 Community Access · 1.6 What Is Not Included · 1.7 Additional Projects) · 2 Replacement Guarantee (2.1 60-Day · 2.2 Exclusions) · 3 Fees and Payment Terms (3.1 Fee · 3.2 Payment Terms · 3.3 Late Payments · 3.4 Monthly Compensation) · 4 Client Responsibilities · 5 Relationship of Parties · 6 Non-Circumvention · 7 Confidentiality · 8 Term & Termination · 9 Limitation of Liability · 10 Governing Law · 11 Entire Agreement.
- K3. **Coaching for the placed resource is 90 days of 1:1 coaching**, not 6 months (Reyhan, 2026-10-31; the 6-month support in the July agreements is retired). The agreement term ends when the 90 days complete.
- K4. **The replacement guarantee always carries the exclusions list** (client misconduct · no guidance/access/onboarding · workforce or budget cuts · scope change beyond the original role) **and the one-replacement cap.** Never ship a guarantee without them.
- K5. **Training is role-specific with no fixed tool list** ("RecruiterGTM recruitment systems and the AI / Claude layer" for recruiters). The template's Clay/n8n/Apify list is for GTM Engineer / Ops placements only.
- K6. **Placed resources always get 12 months of community access**, and the **$8,000 / 12-month non-circumvention** stays in (Reyhan kept both on top of the template, 2026-10-31).
- K7. **Deposits use the universal $1,000 Whop link** (`reference_checkout_links.md`), balance due when the candidate signs with the client. Upfront-in-full is the template default; deposit + balance is the usual deal override.
- K8. **The template's legacy wording is always modernised:** The Ops Agent Lda. → RecruiterGTM LLC (B1) · Portugal law → Wyoming (B3) · "ROA" → RecruiterGTM · client block has no Date line (G1).
- K9. **Preship has no `placement` type yet; run `--type community`** (enforces total-fee liability cap, $8,000 buy-out, 12-month community). Never number a heading "N.N Placement …" except "Placement Fee"; G-OUTCOME-1 reads it as a placement count. Use "Search Process & Timeline".

---

## How to Invoke

"Generate agreement for [client name]" or "Build contract for [client]" → `/agreement-generator`

---

## Standard Agreement Template

Every agreement follows the Daniel Cheetham template structure:

### Header
- Title: "RecruiterGTM Engine Management Service Agreement" (always prefix "RecruiterGTM", never a bare "GTM" — see B0)
- Subtitle: "90-Day Managed Pilot - [Service(s)]"
- Effective Date + Service Commencement Date

### Parties Table
- SERVICE PROVIDER: **RecruiterGTM LLC**, 447 Broadway, New York, NY 10013, USA, Reyhan Khan, CEO, reyhan@recruitergtm.com
  - (Legacy entity "The Ops Agent Lda. (Portugal)" is RETIRED as of May 2026 — never use on new agreements. See `memory/reference_legal_entity.md`.)
- CLIENT: [Name], [Company], [Address if known], [Email]

### Section 1: Scope of Services
1.1 What Is Included:
- Adapt based on service(s): OutboundOS, SourcingOS, ContentOS, or combination
- Standard deliverables from memory (reference_standard_deliverables.md)
- Always include: ICP mapping, intent playbooks, value-first copywriting, multichannel outreach, A/B testing, GTM Engineer, Slack channel, weekly reporting call, monthly performance review

1.2 RecruiterGTM Community Access (ALWAYS INCLUDE):
- 12 months Skool community access, standard community service
- Bullets = `community_clause.community_items()` (rule C1a). Do not list them here or type them into a generator.

1.3 What Is Not Included:
- Response handling, follow-up conversations, meeting booking from initial replies

1.4 Additional Projects:
- Separate written scope + additional fees for out-of-scope work

### Section 2: Engagement Structure
2.1 90-Day Managed Pilot (Months 1-3):
- Month 1: Research, Build & First Launch
- Month 2: Optimisation & Split Testing
- Month 3: Validation & Scaling

2.2 End of Pilot: Way Forward Agreed Together (per Rule H):
- The 90-day term is the full extent of the Client's commitment; does not renew automatically
- Parties agree the way forward together in the final 14 days (day 76 to day 90, dates written in)
- Day-85 review call covering performance and the three options: discounted retainer, in-house hire through RecruiterGTM, or the Client runs it with community support
- Any continuation by written agreement of both Parties; otherwise it concludes at day 90 with no further charge

### Section 3: Fees and Payment
- Monthly retainer based on services:
  - 1 system: $2,500/month
  - 2 systems: $4,000/month
  - 3 systems (full engine): $5,000-$6,500/month (varies by client)
- Three payments, charged every 30 days; nothing after the third unless a continuation is agreed in writing
- 5% late fee after 7 days
- Non-refundable once commenced

### Section 4: Non-Circumvention
- 12 months post-termination
- Buy-out fee: USD $8,000

### Section 5: Intellectual Property
- Frameworks = RecruiterGTM IP
- Everything built in client accounts = client owned
- Full ownership and access at all times

### Section 6: Confidentiality
- Standard mutual NDA clause

### Section 7: Termination
- 90-day pilot = fixed commitment
- End of pilot = concludes at day 90 without notice; continuation only by written agreement (rule H1d)
- Termination for cause = 10 business days to remedy

### Section 8: Limitation of Liability
- Capped at 3 months fees
- No guarantees on revenue, response rates, or meetings

### Section 9: Governing Law
- **State of Wyoming, USA** (RecruiterGTM LLC is a Wyoming-formed LLC, filed 2026-04-30). NY 447 Broadway is mailing address only. Use the locked B3 clause verbatim.

### Section 10: Entire Agreement
- Standard clause

### Signatures
- Service Provider: Reyhan Khan, CEO, date = agreement date
- Client: [Name], [Company], date = blank

---

## Pricing Reference

| Services | Monthly Rate |
|----------|-------------|
| 1 system (OutboundOS OR SourcingOS OR ContentOS) | $2,500/month |
| 2 systems | $4,000/month |
| 3 systems (full engine) | $5,000-$6,500/month |

Currency: USD unless client is European (then EUR)

### VIP Tier (Skool — Paid in Full)

- **$7,497 USD paid in full upfront via Skool VIP tier checkout** — an alternative to the monthly retainer for 1-system OutboundOS pilots.
- Replaces monthly billing entirely. No recurring charge.
- Buyer benefit: weekly 1:1 strategic calls with Reyhan for the full 12 weeks (vs. monthly review on standard tier).
- All other deliverables identical to the standard 90-day OutboundOS pilot.
- Confirm with Reyhan whether the client agreed VIP tier before applying this pricing — it is not the default.
- First VIP tier agreement: Adrian Muñoz (ALAC HR Solutions), 26 May 2026 — see `projects/adrian-munoz/`.

**When VIP applies, agreement structural differences:**
- Section 3 becomes one-time payment via Skool (not monthly), non-refundable after Service Commencement Date.
- Section 2 drops auto-renewal — pilot ends at 90 days; continuation requires mutual written agreement at standard monthly rate.
- Section 8 (Limitation of Liability) caps at the program fee paid (not 3 months fees).

---

## Generation Process

1. Copy the template Python script from Daniel Cheetham's agreement
2. Swap client name, company, email, address
3. Update subtitle with service(s)
4. Update scope section 1.1 with relevant deliverables
5. Update monthly retainer amount
6. Update signature block
7. Run Python script to generate PDF
8. Copy to ~/Desktop/

---

## What NOT to Change

- Non-circumvention clause (always 12 months, $8k buy-out)
- Community access clause (always 12 months, always included)
- Governing law (always State of Wyoming — RecruiterGTM LLC is Wyoming-formed, filed 2026-04-30)
- Limitation of liability (always 3 months fees)
- IP ownership structure (frameworks = ours, builds = theirs)
- Renewal structure: 90-day fixed pilot that does not renew; the way forward is agreed together in the final 14 days, with the three options named (Rule H). Month to month only on Reyhan's say-so for a named client; never "90 days → 6 months auto-renew".

---

## Template Location

Master template (pilots/retainers): `projects/generate_daniel_cheetham_agreement.py`
Community bundle sales: `.claude/skills/agreement-generator/community_agreement.py` + `community_agreement_defaults.json` (see rule I)
All agreements stored in: `projects/` and copied to `~/Desktop/`
