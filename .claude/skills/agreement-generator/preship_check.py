#!/usr/bin/env python3
"""
Pre-ship gate for RecruiterGTM agreements.

Runs against the GENERATED PDF, not the generator source, because every defect
found on 2026-09-10 was visible only in the rendered output. Exit 0 = clear to
send. Exit 1 = gates failed, listed.

    python3 preship_check.py "<agreement.pdf>" --type pilot
    python3 preship_check.py "<agreement.pdf>" --type community --eu

--eu        client has EU/UK data exposure, so Schedule 1 (DPA) is REQUIRED.
            Omit for a US-only client, where the DPA must be ABSENT (G6).
"""
import argparse, os, re, sys, zlib


def pdf_text(path):
    d = open(path, "rb").read()
    out = []
    for m in re.finditer(rb"stream\r?\n", d):
        s = m.end()
        e = d.find(b"endstream", s)
        try:
            out.append(zlib.decompress(d[s:e]).decode("latin-1"))
        except Exception:
            pass
    raw = "".join(out)
    txt = " ".join(re.findall(r"\((.*?)\)\s*Tj", raw))
    txt = txt.replace("\\(", "(").replace("\\)", ")")
    return re.sub(r"\s*Page \d+\s*", " ", txt)


# Outreach/sending platforms: a platform choice changes, an agreement should not
# bind it. Enrichment vendors are deliberately NOT here -- rule D1 keeps those.
OUTREACH_PLATFORMS = ("Instantly", "HeyReach", "Dripify", "SourceWhale",
                      "Warmup Inbox", "HyperTide", "Lemlist", "Expandi", "Zapmail")

FAILS, WARNS = [], []


def gate(ok, code, msg):
    if not ok:
        FAILS.append("%s  %s" % (code, msg))


def warn(cond, code, msg):
    if cond:
        WARNS.append("%s  %s" % (code, msg))


# --- G-XREF : internal cross-reference integrity ---------------------------
# Root cause, Jeff Beutel 2026-09-29 -- the CLIENT found it, we did not. The
# 3-option agreement carried 2.1-2.5. The single-option rebuild collapsed
# section 2 to 2.1-2.2, absorbing Build Phasing (old 2.4) and the Extension
# clause (old 2.5), but the prose cross-references still pointed at 2.3, 2.4
# and 2.5. Restructure the bodies, renumber the pointers. A reference to a
# clause that does not exist is a real defect in a document someone signs.
RESTRICTIVE = ("no refunds", "limitation", "liability", "termination",
               "confidential", "non-circumvention", "non-solicit", "exclusion")


def _headings(t):
    """Numbered sub-clause headings that actually exist, as {number: title}."""
    out = {}
    for m in re.finditer(r"(?<![.\d])(\d{1,2}\.\d{1,2})\s+([A-Z0-9][A-Za-z0-9 ,&/'()-]{3,70})", t):
        pre = t[max(0, m.start() - 14):m.start()].lower().rstrip()
        if pre.endswith(("section", "clause", "schedule", "annex", "sections")):
            continue                      # that is a reference, not a heading
        out.setdefault(m.group(1), m.group(2).strip())
    return out


def _refs(t):
    """Every 'Section N.N' / 'Section N' pointer in the prose, with context."""
    return [(m.group(1), t[max(0, m.start() - 95):m.start()].strip())
            for m in re.finditer(r"[Ss]ection\s+(\d{1,2}(?:\.\d{1,2})?)", t)]


def _top_headings(t):
    """Top-level section headings, as {number: title}."""
    out = {}
    for m in re.finditer(r"(?<![.\d,])(\d{1,2})\.\s+([A-Z][A-Za-z0-9 ,&/'()-]{3,60}|\d[A-Za-z0-9 ,&/'()-]{3,60})", t):
        pre = t[max(0, m.start() - 14):m.start()].lower().rstrip()
        if pre.endswith(("section", "clause", "schedule", "annex", "sections")):
            continue
        out.setdefault(m.group(1), m.group(2).strip())
    return out


def check_xrefs(t):
    heads = _headings(t)
    topmap = _top_headings(t)
    tops = set(n.split(".")[0] for n in heads) | set(topmap)
    seen = {}
    for ref, ctx in _refs(t):
        if ref in seen:
            continue
        seen[ref] = heads.get(ref) or topmap.get(ref, "")
        if "." in ref:
            gate(ref in heads, "G-XREF-1",
                 'Cross-reference to "Section %s" but no such clause exists. '
                 'Renumber the pointer or delete the sentence. Context: "...%s"'
                 % (ref, ctx[-70:]))
        else:
            gate(ref in tops, "G-XREF-2",
                 'Cross-reference to "Section %s" but no such top-level section exists.' % ref)

    # A "Notwithstanding Section X" must override a RESTRICTIVE clause. If it
    # points elsewhere the reference resolves but aims at the wrong clause,
    # which no existence check catches. Jeff also found 5.4 -> 3.4 not 3.3.
    for m in re.finditer(r"[Nn]otwithstanding\s+Section\s+(\d{1,2}\.\d{1,2})", t):
        tgt = m.group(1)
        title = heads.get(tgt, "")
        warn(bool(title) and not any(k in title.lower() for k in RESTRICTIVE),
             "W-XREF-AIM",
             '"Notwithstanding Section %s" points at "%s", which is not a '
             'restrictive clause. Confirm that is the clause being overridden.'
             % (tgt, title[:45]))

    # A numbering gap inside a section is the signature of a half-done renumber.
    for top in sorted(tops):
        subs = sorted(int(n.split(".")[1]) for n in heads if n.split(".")[0] == top)
        if subs and subs != list(range(1, len(subs) + 1)):
            gate(False, "G-XREF-3",
                 "Section %s sub-clauses are not contiguous (%s). A gap means a "
                 "renumber was left half-done." % (top, ", ".join("%s.%d" % (top, n) for n in subs)))
    return heads, seen


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf")
    ap.add_argument("--type", choices=["pilot", "community"], required=True)
    ap.add_argument("--eu", action="store_true")
    ap.add_argument("--facts", help="Path to this client's client_facts.json (declares country, statutes, ATS, currency). Required once the agreement names any of them.")
    ap.add_argument("--month-to-month-approved", metavar="REASON",
                    help="Client-specific exception to rule H1 (2026-12-02 standard: the pilot ends at "
                         "day 90 and the way forward is agreed together). THIS pilot rolls into a "
                         "month-to-month engagement instead. Takes a reason naming who asked for it and "
                         "when. The gate then checks the month-to-month + notice structure. Never pass "
                         "this on your own judgement: the post-pilot structure is a commercial decision "
                         "and only Reyhan makes it. Agreements built under the 2026-09-18 month-to-month "
                         "default pass it so they still regenerate.")
    ap.add_argument("--no-renewal-approved", metavar="REASON",
                    help="LEGACY (pre-2026-12-02). No-renewal is now the default, so this is only for "
                         "agreements drafted before the three post-pilot options became standard "
                         "(Eddie Halkett, Vince Dorazio, Troy Wood). It skips G-RENEW-4/5 (options + "
                         "day-85 review named). Never pass it on a new agreement.")
    ap.add_argument("--notice-days", type=int, default=14, metavar="N",
                    help="Month-to-month notice period in days. Default 14. Any value other than 14 "
                         "REQUIRES --notice-reason naming who agreed it and when, implies a "
                         "month-to-month structure (e.g. the Lite Retainer, rule H5), and G-RENEW-1 "
                         "then checks for N days instead of 14.")
    ap.add_argument("--notice-reason", metavar="REASON")
    ap.add_argument("--outcome-approved", metavar="REASON",
                    help="Rule A4 exception: the client asked for an outcome commitment in writing "
                         "AND Reyhan confirmed it for this deal. G-OUTCOME-1 then prints each match "
                         "as a W-OUTCOME-APPROVED warning instead of failing. Takes a reason naming who "
                         "asked, who confirmed, and when. Never pass it on your own judgement.")
    a = ap.parse_args()
    if a.notice_days != 14 and not a.notice_reason:
        print("FAIL  G-NOTICE-0: --notice-days %d needs --notice-reason (who agreed it, when)." % a.notice_days)
        sys.exit(1)

    t = pdf_text(a.pdf)
    base = os.path.basename(a.pdf)

    # --- B0 / B1 / B2 / B3 : entity + law -------------------------------------
    gate(base.startswith("RecruiterGTM"), "G-ENTITY-1",
         'Filename must start with "RecruiterGTM" (rule B0). Got: %s' % base)
    gate("State of Wyoming" in t, "G-ENTITY-2",
         "Wyoming governing-law clause missing (rule B3).")
    gate(not re.search(r"laws of the State of New York", t), "G-ENTITY-3",
         "New York governing law found. Wyoming only (rule B3).")
    gate("Ops Agent" not in t, "G-ENTITY-4",
         '"The Ops Agent" is not a real entity and must never appear (CORE).')
    gate("35-2960233" not in t and "2nd Floor" not in t, "G-ENTITY-5",
         "EIN / suite detail must not appear on a client service agreement (rule B2).")

    # --- G3 : signature blocks -------------------------------------------------
    dates = re.findall(r"Date:\s*\S[^S]{0,40}", t)
    gate(len(dates) == 1, "G-SIG-1",
         "Exactly one Date: field expected (Service Provider only, rule G1). Found %d." % len(dates))
    m = re.search(r"CLIENT\s+Name:\s*(.{0,80}?)\s+Signature", t)
    if m:
        gate("Date:" not in m.group(1), "G-SIG-2",
             "Client signature block carries a date. Remove it (rule G1).")
        tm = re.search(r"Title:\s*([^N]{0,60})", m.group(1))
        if tm:
            title = tm.group(1).strip()
            company_only = (re.search(r"\b(Inc|LLC|Ltd|Limited|Pty|GmbH|Corp)\b\.?\s*$", title)
                            and "," not in title)
            gate(not company_only,
                 "G-SIG-3",
                 'Client Title field holds a company name ("%s"). Title is the person\'s ROLE; '
                 "omit it entirely if the role is not confirmed -- never guess." % title)

    # --- G1 : scope vs schedule ------------------------------------------------
    i, j = t.find("1.1"), t.find("1.2")
    if i != -1 and j != -1:
        scope = t[i:j]
        hits = re.findall(r"(?:Week|Month)[\s-]*\d", scope)
        gate(not hits, "G-SCOPE-1",
             "Section 1.1 carries a schedule prefix %s. Scope only -- phasing lives in 2.1. "
             "Cadence words (weekly call, overnight brief) are fine." % hits)

    # --- G2 : vendor naming ----------------------------------------------------
    named = [p for p in OUTREACH_PLATFORMS if p in t]
    gate(not named, "G-VENDOR-1",
         "Outreach platform(s) named: %s. Never bind a sending platform in an agreement -- "
         "they belong in the tech stack analysis." % named)

    # --- G4 : dated milestones need a Client-dependency carve-out --------------
    dated = re.search(r"by the end of week \d|within \d+ days of|by day \d+", t, re.I)
    dep = re.search(r"assumes the Client provides|does not provide the access", t)
    gate(not dated or dep, "G-DEP-1",
         "Agreement commits to a dated milestone with no Client-dependency clause. "
         "Add one, or a slipped client diary becomes our breach.")

    # --- G5 : AI plan tier -----------------------------------------------------
    if re.search(r"Claude|AI Ops Manager", t):
        gate(not re.search(r"(hold|maintain)[^.]{0,80}Claude (Pro|Max)", t, re.I), "G-AI-1",
             "Agreement requires a Claude Pro/Max plan. Those are personal plans with no DPA and "
             "opt-out training. Client data requires Team or Enterprise "
             "(reference_claude_plans_for_clients.md).")

    # --- G6 : DPA scoping ------------------------------------------------------
    has_dpa = "Schedule 1" in t and "Data Processing" in t
    if a.eu:
        gate(has_dpa, "G-DPA-1", "EU/UK exposure declared but Schedule 1 (DPA) is missing (rule I12).")
    else:
        gate(not has_dpa, "G-DPA-2",
             "Schedule 1 (DPA) present on a client with no EU/UK exposure. Drop it, or pass --eu.")

    # --- G-DPA-3 : the DPA's jurisdiction must match the client in the party block ---
    # Shipped 2026-09-28. The DPA module was authored for an Australian client and the
    # hardcoded "the Client is established in Australia" rode into a UK client's signed
    # agreement (Darren Simmons, EISG). The client caught it, not us.
    if has_dpa:
        m = re.search(r"the Client is established in ([A-Za-z ]+?),", t)
        if m:
            named = m.group(1).strip()
            # Country/jurisdiction words that appear in the client party block or the
            # "registered in ..." line are the truth; the DPA must not contradict them.
            head = t[:4000]
            COUNTRIES = {
                "Australia": ("Australia", "Pty Ltd"),
                "the United Kingdom": ("UK", "United Kingdom", "England and Wales", "Ltd", "Limited"),
                "the United States": ("USA", "United States"),
                "Canada": ("Canada",),
                "Ireland": ("Ireland",),
                "Germany": ("Germany", "GmbH"),
                "the Netherlands": ("Netherlands", "B.V."),
            }
            markers = COUNTRIES.get(named)
            gate(markers is not None, "G-DPA-3",
                 "DPA names an unrecognised client establishment: %r. Add it to preship_check "
                 "COUNTRIES and confirm it matches the party block." % named)
            if markers:
                gate(any(k in head for k in markers), "G-DPA-3",
                     "DPA says the Client is established in %s, but the party block shows no %s. "
                     "Set dpa_client_establishment + dpa_applicable_laws for THIS client."
                     % (named, " / ".join(markers)))
        else:
            warn(True, "G-DPA-3", "DPA present but the international-transfers clause names no "
                 "client establishment -- confirm clause 12 rendered.")

    # --- G-FACT-1 : no UNDECLARED client-specific fact ------------------------
    # The general form of the 2026-09-28 defect. Any country, statute, ATS or
    # currency in the rendered PDF must be declared for THIS client in its
    # client_facts.json. A fact nobody declared is a fact inherited from someone
    # else's agreement. This is the gate that would have stopped "Australia".
    import json as _json
    _vocab_p = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "client_facts_vocab.json")
    try:
        _vocab = _json.load(open(_vocab_p))
    except Exception as e:
        warn(True, "G-FACT-1", "Could not load client_facts_vocab.json (%s); fact gate skipped." % e)
        _vocab = None

    if _vocab:
        declared = set()
        if a.facts:
            try:
                fd = _json.load(open(a.facts))
                for v in fd.values():
                    if isinstance(v, str):
                        declared.add(v)
                    elif isinstance(v, (list, tuple)):
                        declared.update(str(x) for x in v)
            except Exception as e:
                gate(False, "G-FACT-1", "Could not read --facts file %s (%s)." % (a.facts, e))
        declared = set(d.strip() for d in declared if str(d).strip())
        norm = lambda x: re.sub(r"^the ", "", x).strip()
        declared_n = set(norm(d) for d in declared)

        found = []
        for cat, terms in _vocab.items():
            if cat.startswith("_"):
                continue
            for term in terms:
                bare = norm(term)
                if re.search(r"\b%s\b" % re.escape(bare), t) and bare not in declared_n:
                    found.append("%s=%s" % (cat, term))

        if found and not a.facts:
            gate(False, "G-FACT-1",
                 "Agreement names client-specific facts but no --facts file was supplied: %s. "
                 "Create client_facts.json for this client and re-run." % ", ".join(found[:8]))
        elif found:
            gate(False, "G-FACT-1",
                 "UNDECLARED client fact(s) in the PDF, likely inherited from another client's "
                 "agreement: %s. Either declare them in %s or remove them."
                 % (", ".join(found[:8]), os.path.basename(a.facts)))

    # --- A1-A3 : no outcome commitments ---------------------------------------
    # Rule A3 carve-out: strip the Limitation of Liability disclaimer before scanning.
    scan = re.sub(r"RecruiterGTM makes no guarantees regarding[^.]*\.", " ", t)
    scan = re.sub(r"[^.]*\b(?:are|is) not guaranteed[^.]*\.", " ", scan)
    # Placement agreements: a "replacement guarantee" is the contractual remedy, not an outcome
    # promise, and a numbered "3.1 Placement Fee" heading is not a placement count.
    scan = re.sub(r"\breplacement guarantee\b", " ", scan, flags=re.I)
    scan = re.sub(r"\d+(?:\.\d+)?\s+(?:One-Time\s+)?Placement Fee\b", " ", scan, flags=re.I)
    for pat, label in (
        (r"\d[\d,]*\s*\+?\s*(?:qualified\s+)?(?:leads?|meetings?|conversations?|placements?|replies)",
         "a lead/meeting/placement count"),
        (r"(?<!no )\bguarantee[sd]?\b(?! regarding specific revenue)", "a guarantee"),
        (r"\bROI\b", "ROI"),
    ):
        mm = re.search(pat, scan, re.I)
        msg = ('Outcome commitment found (%s): "...%s..." Benchmarks live in proposals, never a '
               "contract (rules A1-A3)." % (label, scan[max(0, mm.start() - 40):mm.end() + 40]) if mm else "")
        if mm and a.outcome_approved:
            # Rule A4: client asked + Reyhan confirmed for this deal. Stays visible, does not fail.
            warn(True, "W-OUTCOME-APPROVED", "%s Approved exception: %s" % (msg, a.outcome_approved))
        else:
            gate(not mm, "G-OUTCOME-1", msg)

    heads, xrefs = check_xrefs(t)

    # --- type-specific ---------------------------------------------------------
    if a.type == "pilot":
        if a.month_to_month_approved or a.notice_days != 14:
            # Exception to rule H1 (Reyhan's say-so for a specific client), the Lite Retainer
            # (H5, month to month from day one), or an agreement built under the 2026-09-18
            # month-to-month default. The gate still bites -- it checks that structure instead.
            nd = "%d days" % a.notice_days
            print("  month-to-month structure by instruction: %s\n"
                  % (a.month_to_month_approved or a.notice_reason))
            gate("month-to-month" in t and nd in t, "G-RENEW-1",
                 "Rolling month-to-month engagement with %s' notice missing." % nd)
            if a.notice_days != 14:
                gate("14 days" not in t, "G-RENEW-3",
                     "Notice period set to %s but the agreement still says 14 days somewhere." % nd)
            gate(re.search(r"does not renew automatically|does not automatically renew",
                           t, re.I) is None, "G-RENEW-2",
                 'Found "does not renew automatically" in a month-to-month agreement. The two '
                 "structures contradict each other -- finish the conversion.")
        else:
            # Rule H1 (2026-12-02, Reyhan): the pilot ends at day 90, does not renew, and the way
            # forward is agreed together in the final 14 days, with the three options named.
            gate(re.search(r"does not renew automatically|does not automatically renew|"
                           r"No Automatic Renewal", t, re.I) is not None, "G-RENEW-1",
                 "The agreement never states plainly that the pilot does not renew automatically "
                 "(rule H1).")
            gate("month-to-month" not in t, "G-RENEW-2",
                 'Found "month-to-month" continuation language. The standard pilot ends at day 90 '
                 "(rule H1); month to month is an exception that needs --month-to-month-approved.")
            if a.no_renewal_approved:
                print("  legacy no-renewal agreement (options not named): %s\n" % a.no_renewal_approved)
            else:
                gate("discounted monthly fee" in t and "in-house" in t and "themselves" in t,
                     "G-RENEW-4",
                     "Section 2.2 must name the three post-pilot options: continuing at a discounted "
                     "monthly fee, an in-house hire through RecruiterGTM, or the Client running it "
                     "themselves with community support (rule H1c).")
                gate("day 85" in t, "G-RENEW-5",
                     "The day-85 review call is missing (rule H1b).")
        gate("12 months" in t, "G-COMM-1", "12-month community access clause missing (rule C1).")
        # G-COMM-2 (2026-10-31): pilot clients get the STANDARD community service.
        # The clause comes from community_clause.community_items(), never hand-typed.
        # Sean McDermott's went out with one generic Q&A line and no discount line.
        gate("Wednesday" in t and "Friday" in t, "G-COMM-2",
             "Community clause must name BOTH weekly Q&A calls (Wednesday + Friday). Build it from "
             "community_clause.community_items() (rule C1).")
        gate("discounts and offers" in t, "G-COMM-3",
             "Community clause is missing the member discounts line. Build it from "
             "community_clause.community_items() (rule C1).")
        # G-COMM-4 (2026-11-06): the discounts line names both member discounts.
        gate("offshore talent" in t and "mastermind" in t, "G-COMM-4",
             "Community clause must name the member discounts on offshore talent hiring and "
             "in-person mastermind events. Build it from community_clause.community_items() "
             "(rule C1b).")
        gate("8,000" in t, "G-NONCIRC-1", "Non-circumvention buy-out of USD $8,000 missing (rule 4).")
        warn("6 month" in t or "six month" in t,
             "W-RENEW", 'Found "6 month" -- the old auto-renew structure is retired (rule H3).')
        warn(a.notice_days != 30 and ("30 days' written notice" in t or "30 days written notice" in t),
             "W-NOTICE", "Found a 30-day notice period -- pilots use 14 days (rule H4).")
    else:
        gate("8,000" in t, "G-NONCIRC-1", "Non-circumvention buy-out of USD $8,000 missing.")
        gate(re.search(r"total fee paid|total fees paid under this Agreement", t) is not None,
             "G-LIAB-1", "Community liability must cap at the TOTAL FEE PAID, not 3 months (rule I3).")
        warn("month-to-month" in t, "W-COMM",
             'Community bundle should have no month-to-month extension (rule I2).')

    print("Pre-ship gate: %s" % base)
    print("  type=%s  eu=%s  extracted=%d chars\n" % (a.type, a.eu, len(t)))
    if xrefs:
        print("  cross-references (pointer -> clause it resolves to):")
        for r in sorted(xrefs, key=lambda x: [int(i) for i in x.split(".")]):
            print("      Section %-5s -> %s" % (r, xrefs[r] or "*** NO SUCH CLAUSE ***"))
        print("")
    for w in WARNS:
        print("  WARN  " + w)
    if FAILS:
        print("\nFAILED %d gate(s):\n" % len(FAILS))
        for f in FAILS:
            print("  FAIL  " + f)
        print("\nDo NOT send. Fix the generator, regenerate, re-run.")
        sys.exit(1)
    print("  All gates passed. Clear to send once the payment rail is confirmed.")
    sys.exit(0)


def run_or_die(pdf_path, type_, eu=False, facts=None, no_renewal_approved=None,
               notice_days=14, notice_reason=None, month_to_month_approved=None,
               outcome_approved=None):
    """Importable form, so a GENERATOR can gate its own output.

    A gate you have to remember to run is the failure mode it exists to prevent
    (the 2026-09-10 log says so in as many words, and the Darren Simmons defect
    on 2026-09-28 proved it). Call this at the end of every generator: a PDF that
    fails is DELETED, so a defective agreement never sits on disk waiting to be
    attached to an email.
    """
    import subprocess
    argv = [sys.executable, os.path.abspath(__file__), pdf_path, "--type", type_]
    if eu:
        argv.append("--eu")
    if facts:
        argv += ["--facts", facts]
    if no_renewal_approved:
        argv += ["--no-renewal-approved", no_renewal_approved]
    if month_to_month_approved:
        argv += ["--month-to-month-approved", month_to_month_approved]
    if notice_days != 14:
        argv += ["--notice-days", str(notice_days), "--notice-reason", notice_reason or ""]
    if outcome_approved:
        argv += ["--outcome-approved", outcome_approved]
    r = subprocess.run(argv)
    if r.returncode != 0:
        try:
            os.remove(pdf_path)
            print("\nDELETED %s -- it failed the pre-ship gate and must not be sent." % pdf_path)
        except OSError:
            pass
        sys.exit(r.returncode)
    return True


if __name__ == "__main__":
    main()
