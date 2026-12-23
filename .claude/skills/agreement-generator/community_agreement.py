#!/usr/bin/env python3
"""
RecruiterGTM Community Membership & Build Agreement -- reusable generator.

Config-driven so it can be called by a human or by n8n with Attio merge fields:

    python3 community_agreement.py --config path/to/client.json
    python3 community_agreement.py --config - < client.json          # stdin

Locked rules applied (see SKILL.md):
  A1-A3  No outcome commitments -- ENFORCED by a guard over config text, not just convention
  B0     Title + filename always prefixed "RecruiterGTM"
  B0-2   PDF copied to ~/Desktop/agreements/, and never silently overwritten
  B1/B2  RecruiterGTM LLC, short address, no EIN
  B3     Wyoming governing law, verbatim clause
  C1     12-month community access clause always present
  C2     Existing members: membership referenced as separate, and NOT re-charged or re-termed
  E1/E2  Black & white only
  G1     Only the Service Provider signature block carries a date
  H1     No auto-renewal
  I      Community bundle structure (one-time fee, fixed term)
"""

import argparse
import json
import os
import re
import shutil
import sys
import unicodedata
from datetime import date

from fpdf import FPDF
from fpdf.enums import XPos, YPos

from dpa_schedule import render_dpa

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULTS_PATH = os.path.join(HERE, "community_agreement_defaults.json")

# Fields that MUST come from the client config. Validated against the client
# payload BEFORE defaults are merged, otherwise a default silently stands in for
# a missing Attio merge field and the client is emailed the wrong contract.
REQUIRED_FROM_CLIENT = (
    "client_name",
    "client_email",
    "fee_display",
    "effective_date",
    "build_items",
)

# Rule A1/A3 guard. Config text is merged from Attio and proposal copy, both of
# which legitimately carry outcome numbers ("~150 qualified leads a week").
# Those must never reach a contract.
OUTCOME_PATTERNS = (
    r"\d[\d,]*\s*\+?\s*(qualified\s+)?(leads?|meetings?|conversations?|placements?|replies|responses|impressions|appointments)\b",
    r"\d[\d,]*\s*[\w-]+\s+(a|per)\s+(day|week|month|quarter|year)\b",
    r"\bguarantee[ds]?\b",
    r"\brevenue\b",
    r"\bROI\b",
    r"\bconversion rate\b",
    r"\breply rate\b",
    r"\bopen rate\b",
)
# Phrases that legitimately contain a guard keyword while DISCLAIMING it.
OUTCOME_ALLOWED = (
    "not guaranteed",
    "no guarantee",
    "no guarantees",
    "are not guaranteed",
    "is not guaranteed",
)

SPECIAL_CHARS = {
    "’": "'", "‘": "'", "“": '"', "”": '"',
    "—": "-", "–": "-", "…": "...", " ": " ",
    "™": "", "×": "x", "Ł": "L", "ł": "l",
    "Ø": "O", "ø": "o", "Æ": "AE", "æ": "ae",
    "Đ": "D", "đ": "d", "Þ": "Th", "þ": "th",
    "İ": "I", "ı": "i", "•": "-",
}


# ----------------------------------------------------------------------------
# Text safety -- fpdf core fonts are latin-1 only; an unmapped character is a
# hard crash mid-run, which for the n8n path means a failed send with no PDF.
# ----------------------------------------------------------------------------
def ascii_safe(s):
    if not isinstance(s, str):
        return s
    for bad, good in SPECIAL_CHARS.items():
        s = s.replace(bad, good)
    out = []
    for ch in s:
        try:
            ch.encode("latin-1")
            out.append(ch)
            continue
        except UnicodeEncodeError:
            pass
        stripped = "".join(
            c for c in unicodedata.normalize("NFKD", ch)
            if not unicodedata.combining(c)
        )
        try:
            stripped.encode("latin-1")
            out.append(stripped)
        except UnicodeEncodeError:
            out.append("?")
    return "".join(out)


def safe_filename(s):
    s = ascii_safe(s).replace("&", "and")
    s = re.sub(r"[\\/:*?\"<>|\r\n\t]", "-", s)
    s = re.sub(r"\s+", " ", s).strip(" .-")
    return s


def check_no_outcomes(cfg):
    """Rule A1/A3: refuse to render a contract carrying outcome commitments."""
    hits = []
    for key, value in cfg.items():
        if key.startswith("_"):
            continue
        strings = value if isinstance(value, list) else [value]
        for item in strings:
            if not isinstance(item, str):
                continue
            haystack = item.lower()
            for allowed in OUTCOME_ALLOWED:
                haystack = haystack.replace(allowed, "")
            for pat in OUTCOME_PATTERNS:
                m = re.search(pat, haystack, flags=re.IGNORECASE)
                if m:
                    hits.append(f"  {key}: ...{item[max(0, m.start() - 30):m.end() + 30]}...")
                    break
    if hits:
        sys.exit(
            "ERROR (locked rule A1): outcome commitments must never appear in an "
            "agreement. Benchmarks belong in the proposal and the sales call only.\n"
            + "\n".join(hits)
        )


def parse_fee(fee_display):
    m = re.search(r"([\d,]+(?:\.\d{2})?)", fee_display or "")
    if not m:
        return None
    try:
        return float(m.group(1).replace(",", ""))
    except ValueError:
        return None


def money(n):
    return f"USD ${n:,.0f}"


# ----------------------------------------------------------------------------
# PDF primitives -- black & white only (rule E1/E2)
# ----------------------------------------------------------------------------
class AgreementPDF(FPDF):
    def header(self):
        pass

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(150, 150, 150)
        self.cell(0, 10, f"Page {self.page_no()}", align="C")

    def section_title(self, text):
        self.ln(6)
        self.set_font("Helvetica", "B", 11)
        self.set_text_color(0, 0, 0)
        self.set_fill_color(238, 238, 238)
        self.cell(0, 8, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT, fill=True)
        self.ln(2)

    def sub_title(self, text):
        self.set_font("Helvetica", "B", 10)
        self.set_text_color(0, 0, 0)
        self.cell(0, 6, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(1)

    def body_text(self, text, indent=0):
        self.set_font("Helvetica", "", 10)
        self.set_text_color(40, 40, 40)
        self.set_x(self.l_margin + indent)
        self.multi_cell(0, 6, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(1)

    def bullet(self, text, indent=5):
        self.set_font("Helvetica", "", 10)
        self.set_text_color(40, 40, 40)
        self.set_x(self.l_margin + indent)
        self.cell(5, 6, "-")
        self.multi_cell(0, 6, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    def fit(self, text, width):
        """Truncate so a long merge field cannot overrun the parties table."""
        if self.get_string_width(text) <= width - 2:
            return text
        while text and self.get_string_width(text + "...") > width - 2:
            text = text[:-1]
        return text + "..."

    def signature_block(self, party, name, title=None, date_str=None):
        self.ln(4)
        self.set_font("Helvetica", "B", 10)
        self.set_text_color(0, 0, 0)
        self.cell(0, 6, party, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(2)
        self.set_font("Helvetica", "", 10)
        self.set_text_color(40, 40, 40)
        self.cell(0, 6, f"Name: {name}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        if title:
            self.cell(0, 6, f"Title: {title}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        # Rule G1: ONLY the Service Provider block carries a date. The Client's
        # countersignature date is evidenced by the signing platform instead
        # (see the Effective Date definition and clause 11.5).
        if date_str:
            self.cell(0, 6, f"Date:  {date_str}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(10)
        self.set_draw_color(60, 60, 60)
        self.line(self.l_margin, self.get_y(), self.l_margin + 90, self.get_y())
        self.ln(4)
        self.set_font("Helvetica", "I", 9)
        self.set_text_color(100, 100, 100)
        self.cell(0, 5, "Signature", new_x=XPos.LMARGIN, new_y=YPos.NEXT)


def ordinal(n):
    if 11 <= (n % 100) <= 13:
        return f"{n}th"
    return f"{n}{ {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th') }"


def pretty_date(iso):
    d = date.fromisoformat(iso)
    return f"{ordinal(d.day)} {d.strftime('%B %Y')}"


# ----------------------------------------------------------------------------
# Build
# ----------------------------------------------------------------------------
def build(cfg):
    C = {k: ascii_safe(v) if isinstance(v, str) else v for k, v in cfg.items()}
    # payment_schedule_line / payment_due_line: optional instalment override
    # (first use: Ahamed Wadood, 2 x $1,000, agreed on the 2026-11-04 call).
    for key in ("build_items", "membership_items", "not_included", "client_responsibilities"):
        C[key] = [ascii_safe(x) for x in C.get(key, [])]

    eff = pretty_date(C["effective_date"])
    fee = C["fee_display"]
    months = C.get("membership_months", 12)
    build_days = C.get("build_days", 21)
    existing = bool(C.get("existing_member"))

    pdf = AgreementPDF()
    pdf.set_margins(20, 20, 20)
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_page()

    # -- HEADER (rule B0: always "RecruiterGTM ...") --
    pdf.set_font("Helvetica", "B", 17)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(0, 10, "RecruiterGTM Community Membership & Build Agreement",
             new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
    pdf.set_font("Helvetica", "", 11)
    pdf.set_text_color(70, 70, 70)
    pdf.cell(0, 7, C["subtitle"], new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
    pdf.ln(4)
    pdf.set_draw_color(0, 0, 0)
    pdf.set_line_width(0.6)
    pdf.line(20, pdf.get_y(), 190, pdf.get_y())
    pdf.set_line_width(0.2)
    pdf.ln(6)

    # Effective Date = countersignature, so the term cannot start before the
    # Client has signed. Rule G1 keeps the date line off the Client's block, so
    # the signing platform's timestamp evidences it (clause 12.5).
    pdf.body_text(
        'This Agreement is entered into on the date the Client countersigns it (the "Effective '
        'Date"). Where the Client signs electronically, the Effective Date is the date recorded by '
        "the signing platform."
    )
    pdf.body_text(f"Prepared and signed by RecruiterGTM LLC on {eff}.")
    pdf.ln(2)

    # -- PARTIES (rule B2: short address, no EIN). Entity first on both sides so
    # -- it is unambiguous that the counterparty is the company, not the person.
    pdf.set_fill_color(238, 238, 238)
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(70, 70, 70)
    pdf.cell(85, 6, "SERVICE PROVIDER", border=1, fill=True)
    pdf.cell(0, 6, "CLIENT", border=1, fill=True, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(0, 0, 0)

    provider = [
        "RecruiterGTM LLC",
        "a Wyoming limited liability company",
        "447 Broadway",
        "New York, NY 10013, USA",
        "Represented by: Reyhan Khan, CEO",
        "reyhan@recruitergtm.com",
    ]
    entity = C.get("client_company") or C["client_name"]
    rep = C["client_name"]
    if C.get("client_role"):
        rep += f", {C['client_role']}"
    client = [
        entity,
        C.get("client_entity_note", ""),
        C.get("client_address_1", ""),
        C.get("client_address_2", ""),
        f"Represented by: {rep}",
        C["client_email"],
    ]
    for p, c in zip(provider, client):
        pdf.cell(85, 6, pdf.fit(p, 85), border="LR")
        pdf.cell(0, 6, pdf.fit(c, 85), border="LR", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.cell(85, 1, "", border="LB")
    pdf.cell(0, 1, "", border="LB", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(4)
    pdf.body_text('Collectively referred to as the "Parties."')

    # -- 1. SCOPE (rule A2: no "Target Outcome" subsection, ever) --
    pdf.section_title("1.  Scope of Services")
    pdf.body_text(C["scope_intro"])

    pdf.sub_title("1.1  Done-For-You Build (One-Time)")
    pdf.body_text("RecruiterGTM will design and install the following for the Client as a one-time build:")
    for item in C["build_items"]:
        pdf.bullet(item)
    pdf.ln(2)

    # Rule C1: the community clause is never skipped.
    # Rule C2: an existing membership is never re-termed or re-charged.
    if existing:
        pdf.sub_title("1.2  RecruiterGTM Community Membership (Existing)")
        pdf.body_text(
            "The Client holds an existing RecruiterGTM community membership from a prior purchase. "
            "That membership is separate from this Agreement and continues to run on its own "
            "original term. This Agreement does not modify, extend, renew, or re-charge it, and no "
            "part of the fee under Section 3 is attributable to it."
        )
    else:
        pdf.sub_title(f"1.2  RecruiterGTM Community Membership ({months} Months)")
        pdf.body_text(
            f"From the Effective Date, the Client receives {months} months of access to the "
            "RecruiterGTM Skool community. This includes:"
        )
        for item in C["membership_items"]:
            pdf.bullet(item)
    pdf.ln(2)

    pdf.sub_title("1.3  What Is Not Included")
    for item in C["not_included"]:
        pdf.bullet(item)
    pdf.ln(2)

    pdf.sub_title("1.4  Additional Projects")
    pdf.body_text(
        "Any work outside the scope described above will be quoted separately and requires a written "
        "scope and additional fees agreed by both Parties before work begins."
    )

    # -- 2. TERM & DELIVERY --
    pdf.section_title("2.  Term and Delivery")

    pdf.sub_title("2.1  Build Delivery and Acceptance")
    pdf.body_text(
        f"RecruiterGTM will use reasonable endeavours to complete the build described in Section 1.1 "
        f"within {build_days} days of the Effective Date, conditional on the Client providing the "
        "access, credentials, and information set out in Section 4. Delivery dates are estimates and "
        "are not of the essence. Where Client-side delays occur, the delivery window extends by the "
        "period of the delay."
    )
    for item in [
        "RecruiterGTM will notify the Client in writing when each deliverable in Section 1.1 is complete.",
        "A deliverable is treated as accepted if the Client does not raise specific written objections within 7 days of that notice.",
        "Each deliverable includes up to two rounds of revision within the scope described in Section 1.1. Further revisions are treated as Additional Projects under Section 1.4.",
        "Where the Client does not provide the access, input, or approvals required under Section 4 for a continuous period of 60 days, RecruiterGTM may treat the build as complete as delivered to that point.",
    ]:
        pdf.bullet(item)
    pdf.ln(1)

    if not existing:
        pdf.sub_title("2.2  Membership Term and Renewal")
        pdf.body_text(
            f"The community membership described in Section 1.2 runs for {months} months from the "
            f"Effective Date, and renews for successive {months}-month terms at the then-current "
            "membership price."
        )
        pdf.body_text(
            "The Client may cancel at any time before a renewal date by written notice, and the "
            "membership then ends at the close of the current term. Cancellation does not affect the "
            "build, which is a one-time deliverable the Client keeps."
        )
    else:
        pdf.sub_title("2.2  Term")
        pdf.body_text(
            "This Agreement concludes on completion of the build described in Section 1.1. The "
            "Client's existing community membership continues to run, and renews, on its own separate "
            "terms as described in Section 1.2, unaffected by this Agreement."
        )

    # -- 3. FEES --
    pdf.section_title("3.  Fees and Payment")
    pdf.body_text(
        f"The total fee for this Agreement is {fee}, "
        + (C["payment_schedule_line"] if C.get("payment_schedule_line")
           else "payable as a single one-time payment.")
        + " " + C.get("payment_method_line", "")
    )
    fee_bullets = [
        "The fee covers the one-time build (Section 1.1) and the first "
        + (f"{months} months" if not existing else "term")
        + " of community membership (Section 1.2).",
        C.get("payment_due_line") or "Payment is due in full before the build commences.",
        "The fee is non-refundable.",
    ]
    if not existing:
        fee_bullets.append(
            f"Community membership renews for successive {months}-month terms at the "
            "then-current membership price. The build is a one-time deliverable and is not "
            "repeated or re-charged on renewal."
        )
    fee_bullets.append(
        "The fee is stated in US dollars and is exclusive of any taxes, duties, or levies. The "
        "Client is responsible for any bank, card, or currency conversion charges, and for any tax "
        "payable in its own jurisdiction in respect of this Agreement."
    )
    for item in fee_bullets:
        pdf.bullet(item)

    # -- 4. CLIENT RESPONSIBILITIES --
    pdf.section_title("4.  Client Responsibilities")
    pdf.body_text("The build depends on Client-side access and input. The Client agrees to:")
    for item in C["client_responsibilities"]:
        pdf.bullet(item)

    # -- 5. NON-CIRCUMVENTION --
    # Amount is a locked clause (SKILL.md "What NOT to Change"). Carve-outs and
    # the expiry/termination fix added 2026-09-08 -- the tail previously ran
    # only from "termination", and this Agreement expires rather than terminates.
    pdf.section_title("5.  Non-Circumvention")
    pdf.body_text(
        "The Client agrees not to directly hire, engage, solicit, or contract with any GTM Engineer, "
        "team member, or contractor introduced by RecruiterGTM during the term of this Agreement and "
        "for a period of 12 months following its expiry or termination."
    )
    pdf.body_text("This Section does not apply to any individual who:")
    for item in [
        "was known to, or already engaged by, the Client before the introduction;",
        "responds to a general public advertisement not targeted at RecruiterGTM personnel; or",
        "approaches the Client without solicitation by the Client.",
    ]:
        pdf.bullet(item)
    pdf.body_text(
        "Where the Client wishes to engage an individual introduced by RecruiterGTM, the Parties will "
        "seek to agree a placement fee in writing before the engagement begins. In the absence of such "
        "agreement, the Client agrees to pay RecruiterGTM a buy-out fee of USD $8,000 as liquidated "
        "damages, representing a fair estimate of the cost to source, train, and replace the individual."
    )

    # -- 6. IP -- background IP retained, licence granted for what is delivered.
    pdf.section_title("6.  Intellectual Property")
    pdf.body_text(
        "RecruiterGTM retains all right, title, and interest in its pre-existing frameworks, "
        "methodologies, strategies, course material, templates, playbooks, prompts, and SOPs "
        '("Background IP"), including any part of the Background IP embedded in the delivered systems. '
        "Background IP may not be redistributed, resold, sublicensed, or shared outside the Client's "
        "own business."
    )
    pdf.body_text(
        "RecruiterGTM grants the Client a perpetual, worldwide, non-exclusive, non-transferable, "
        "royalty-free licence to use the Background IP as embedded in the delivered systems, for the "
        "Client's own internal business purposes."
    )
    pdf.body_text(
        "The Client owns all of its own data, and all Client-specific configurations, campaigns, and "
        "outputs generated by the delivered systems. All systems are built and managed within the "
        "Client's own tools and accounts, and the Client retains full ownership of and access to them "
        "at all times, including after this engagement ends."
    )

    # -- 7. CONFIDENTIALITY --
    pdf.section_title("7.  Confidentiality")
    pdf.body_text(
        "Both Parties agree to keep confidential any proprietary, commercial, or technical information "
        "disclosed during the course of this engagement and not to disclose such information to any "
        "third party without prior written consent, except as required by law."
    )
    pdf.body_text(
        "RecruiterGTM will ensure that any employee, contractor, or team member given access to the "
        "Client's information is bound by confidentiality obligations no less protective than those in "
        "this Section."
    )

    # -- 8. DATA PROTECTION & RESPONSIBLE AI --
    pdf.section_title("8.  Data Protection and Responsible AI Use")
    # Without Schedule 1 there is no 8.1 DPA clause, which left Section 8 starting at 8.2
    # (G-XREF-3 caught it on Ghorden Belleus, 2026-12-17). The scope paragraph takes 8.1 so
    # numbering stays contiguous and every "Section 8.2" pointer still lands on AI Platform
    # Requirements.
    if not C.get("include_dpa", True):
        pdf.sub_title("8.1  Scope")
    pdf.body_text(
        "This Section applies to personal data about candidates, clients, and other individuals that "
        "is processed in connection with this Agreement. Both Parties acknowledge that such data may "
        "be subject to " + C.get("dpa_applicable_laws", "the UK GDPR and the EU GDPR") + ", depending on "
        "where the individuals concerned are located."
    )

    # Every Schedule 1 cross-reference is gated on the schedule actually being attached.
    # A body clause incorporating a schedule that is not in the document is a real defect --
    # caught by preship_check.py G-DPA-2 on 2026-09-10.
    if C.get("include_dpa", True):
        pdf.sub_title("8.1  Data Processing Agreement")
        pdf.body_text(
            "The Data Processing Agreement at Schedule 1 forms part of this Agreement and sets out the "
            "Parties' respective roles and obligations in relation to personal data, including where "
            "RecruiterGTM accesses data held in the Client's own systems and where it sources research "
            "data itself. Schedule 1 prevails over this Section to the extent of any inconsistency."
        )

    pdf.sub_title("8.2  AI Platform Requirements")
    pdf.body_text(
        "The Client is responsible for its own AI platform subscriptions. Where personal data about "
        "candidates or clients will be processed through them, the Client agrees to:"
    )
    for item in [
        "use a business or enterprise plan that offers a data processing agreement, and to enter into that agreement with the provider;",
        "not process candidate or client personal data through a personal or consumer AI plan, which may permit the provider to train on submitted data and typically offers no data processing agreement;",
        "configure the systems as delivered, including the permission scoping RecruiterGTM sets up as part of the build.",
    ]:
        pdf.bullet(item)
    pdf.body_text(
        "RecruiterGTM will not use the Client's candidate, client, or market-research data to train, "
        "fine-tune, or improve any RecruiterGTM product, template, or model. RecruiterGTM does not "
        "control the retention practices of third-party AI providers and gives no assurance that any "
        "provider retains nothing; retention is governed by the Client's agreement with that provider."
    )

    pdf.sub_title("8.3  Security, Breach, and Return of Data")
    for item in [
        "RecruiterGTM will access the Client's data only to the extent required to deliver the build described in Section 1.1, scoped to the systems listed in that Section, under the Client's own accounts and permissions.",
        "RecruiterGTM will notify the Client without undue delay, and in any event within 72 hours, on becoming aware of any unauthorised access to or disclosure of the Client's data.",
        "RecruiterGTM engages third-party providers in delivering the build, and will maintain a current list of them and make it available to the Client on request.",
        "Within 30 days of completion of the build, or earlier on the Client's written request, RecruiterGTM will return or securely destroy all copies of Client data in its possession outside the Client's own systems, and will remove its own access to the Client's accounts.",
        "The Client may revoke any access granted to RecruiterGTM at any time.",
    ]:
        pdf.bullet(item)

    pdf.sub_title("8.4  Human Decision-Making")
    pdf.body_text(
        "The delivered systems assist with research, drafting, and shortlisting. They are not a "
        "decision-making tool. The Client remains responsible for every decision affecting an "
        "individual, and agrees to keep a meaningful human review in any decision to reject, exclude, "
        "or rank a candidate. The Client will not configure or use the systems to reject or exclude "
        "individuals automatically without human review."
    )

    pdf.sub_title("8.5  Transparency and Accuracy")
    for item in [
        "Information a model infers about an individual is personal data about that individual, may be inaccurate, and may need to be corrected or deleted on request.",
        "The Client is responsible for reviewing all generated output before it is used externally or relied on.",
        "The Client is responsible for meeting any obligation to inform individuals that they are interacting with an AI system, and for informing individuals whose data it sources as required by applicable law.",
        "The Client is responsible for ensuring that its personnel using the delivered systems have an adequate level of AI literacy.",
    ]:
        pdf.bullet(item)

    # -- 9. TERMINATION --
    pdf.section_title("9.  Termination")

    pdf.sub_title("9.1  Term")
    pdf.body_text(
        "The fee is non-refundable. The Client may end the community membership by cancelling before "
        "a renewal date under Section 2.2."
    )

    pdf.sub_title("9.2  Termination for Cause")
    pdf.body_text(
        "Either Party may terminate immediately upon written notice if the other Party materially "
        "breaches this Agreement and fails to remedy the breach within 10 business days of receiving "
        "written notice."
    )

    pdf.sub_title("9.3  Conduct")
    pdf.body_text(
        "RecruiterGTM may withdraw community access where the Client redistributes course material "
        "outside their own business, or conducts themselves in a manner that is abusive or materially "
        "disruptive to other members. Except in cases of serious misconduct, RecruiterGTM will give "
        "written warning and a reasonable opportunity to remedy before withdrawing access."
    )

    # -- 10. LIMITATION OF LIABILITY (rule A3: the ONLY place outcomes appear) --
    pdf.section_title("10.  Limitation of Liability")
    pdf.body_text(
        "RecruiterGTM's total liability under this Agreement shall not exceed the total fee paid by the "
        "Client under this Agreement. RecruiterGTM makes no guarantees regarding specific revenue "
        "outcomes, response rates, placement volumes, search rankings, or meeting volumes, as these are "
        "subject to market conditions and Client responsiveness."
    )
    pdf.body_text(
        "Neither Party is liable for any indirect, incidental, special, or consequential loss, or for "
        "loss of profits, revenue, data, or business opportunity, however arising."
    )
    pdf.body_text(
        "RecruiterGTM will perform the services with reasonable care and skill. Except as expressly "
        "stated in this Agreement, and to the extent permitted by law, RecruiterGTM gives no "
        "warranties, express or implied. Nothing in this Agreement limits liability that cannot "
        "lawfully be limited."
    )

    # -- 11. GOVERNING LAW (rule B3, verbatim, plus escalation + savings) --
    pdf.section_title("11.  Governing Law and Disputes")
    pdf.body_text(
        "This Agreement shall be governed by and construed in accordance with the laws of the State of "
        "Wyoming, USA (the state of formation of RecruiterGTM LLC). Any disputes arising under this "
        "Agreement shall be subject to the exclusive jurisdiction of the courts of Wyoming."
    )
    pdf.body_text(
        "Before commencing proceedings, the Parties will attempt in good faith to resolve any dispute "
        "by discussion, and if unresolved within 30 days, by mediation conducted by video conference "
        "with costs shared equally."
    )
    pdf.body_text(
        "Nothing in this Agreement excludes, restricts, or modifies any right or remedy the Client has "
        "under applicable law that cannot lawfully be excluded, restricted, or modified."
    )

    # -- 12. GENERAL --
    pdf.section_title("12.  General")

    pdf.sub_title("12.1  Third-Party Platforms")
    pdf.body_text(
        "The delivered systems depend on third-party platforms. RecruiterGTM is not liable for any "
        "change, outage, pricing change, policy change, account restriction, or discontinuation by any "
        "third-party provider, or for any consequence of the Client's use of those platforms under "
        "their own terms of service."
    )

    pdf.sub_title("12.2  Force Majeure")
    pdf.body_text(
        "Neither Party is liable for delay or failure to perform caused by events beyond its reasonable "
        "control, provided it notifies the other Party promptly and resumes performance as soon as "
        "practicable."
    )

    pdf.sub_title("12.3  Notices")
    pdf.body_text(
        "Notices under this Agreement must be in writing and sent by email to the addresses on page 1, "
        "and are treated as received on the next business day after sending."
    )

    pdf.sub_title("12.4  Assignment")
    pdf.body_text(
        "Neither Party may assign this Agreement without the other's written consent, except that "
        "RecruiterGTM may assign it to a successor of its business on written notice."
    )

    pdf.sub_title("12.5  Counterparts and Electronic Signature")
    pdf.body_text(
        "This Agreement may be signed in counterparts and by electronic signature, each of which is an "
        "original and together form one agreement. The date recorded by the signing platform is "
        "evidence of the date of signature."
    )

    pdf.sub_title("12.6  Severability")
    pdf.body_text(
        "If any provision of this Agreement is held to be invalid or unenforceable, the remaining "
        "provisions continue in full force and effect."
    )

    pdf.sub_title("12.7  Survival")
    pdf.body_text(
        "Sections 5, 6, 7, 8, 10, 11, and 13"
        + (", and Schedule 1," if C.get("include_dpa", True) else ",")
        + " survive expiry or termination of this Agreement. The "
        "obligations in Section 8 survive for five years, and indefinitely in respect of personal data."
    )

    # -- 13. ENTIRE AGREEMENT --
    pdf.section_title("13.  Entire Agreement")
    pdf.body_text(
        "This Agreement"
        + (", together with Schedule 1," if C.get("include_dpa", True) else "")
        + " constitutes the entire agreement between the Parties with respect to its subject matter and "
        "supersedes all prior discussions, representations, and agreements, whether written or oral. "
        "Any amendments must be agreed in writing by both Parties."
    )

    # -- SIGNATURES --
    pdf.ln(4)
    pdf.set_draw_color(200, 200, 200)
    pdf.line(20, pdf.get_y(), 190, pdf.get_y())
    pdf.set_draw_color(0, 0, 0)
    pdf.ln(6)

    pdf.set_font("Helvetica", "B", 12)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(0, 8, "Signatures", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.body_text("By signing below, both Parties agree to be bound by the terms of this Agreement.")
    pdf.ln(4)

    pdf.signature_block("SERVICE PROVIDER", "Reyhan Khan", "CEO, RecruiterGTM LLC", date_str=eff)
    pdf.ln(8)
    # Rule G1: client block has NO date line (clause 12.5 evidences the date).
    client_sig_title = C.get("client_title") or (
        f"{C.get('client_role', 'Authorised Signatory')}, {entity}" if entity else None
    )
    pdf.signature_block("CLIENT", C["client_name"], client_sig_title)

    pdf.ln(10)
    pdf.set_draw_color(200, 200, 200)
    pdf.line(20, pdf.get_y(), 190, pdf.get_y())
    pdf.ln(4)
    pdf.set_font("Helvetica", "I", 8)
    pdf.set_text_color(150, 150, 150)
    pdf.cell(0, 5,
             "RecruiterGTM LLC  |  447 Broadway, New York, NY 10013, USA  |  reyhan@recruitergtm.com",
             align="C")

    # Schedule 1 -- the DPA travels inside the signed agreement (Reyhan, 2026-09-08)
    # so there is no second document for the client to chase.
    # Gate G-DPA (locked 2026-09-10, Reyhan): Schedule 1 is a GDPR Article 28 DPA and
    # attaches only where the Client has EU/UK data exposure. A US-only client does not
    # get it. Defaults to True so existing configs (Amber Crowe: Copenhagen roles + a UK
    # folder) keep it; set "include_dpa": false for a US-only client.
    if C.get("include_dpa", True):
        render_dpa(pdf, C)

    return pdf


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config", required=True, help='JSON config path, or "-" for stdin')
    ap.add_argument("--out-dir", default=None, help="Where to write the PDF (default: alongside config)")
    ap.add_argument("--no-desktop-copy", action="store_true",
                    help="Skip the ~/Desktop/agreements/ copy (rule B0-2)")
    ap.add_argument("--force", action="store_true",
                    help="Overwrite an existing PDF of the same name (refused by default)")
    args = ap.parse_args()

    raw = sys.stdin.read() if args.config == "-" else open(args.config).read()
    client_cfg = json.loads(raw)

    # Validate the CLIENT payload BEFORE merging defaults. Merging first lets a
    # default silently stand in for an empty Attio merge field, which is how a
    # client ends up emailed a contract with the wrong price or the wrong scope.
    missing = [k for k in REQUIRED_FROM_CLIENT if not client_cfg.get(k)]
    if missing:
        sys.exit(
            "ERROR: these must be supplied by the client config, never inherited from defaults: "
            + ", ".join(missing)
        )

    with open(DEFAULTS_PATH) as f:
        cfg = json.load(f)
    cfg.update(client_cfg)

    # Rule A1/A3 -- refuse to render outcome commitments merged in from Attio
    # or from proposal copy.
    check_no_outcomes(cfg)

    pdf = build(cfg)

    # Rule B0: filename always starts "RecruiterGTM".
    who = cfg["client_name"]
    if cfg.get("client_company"):
        who += f" ({cfg['client_company']})"
    filename = safe_filename(f"RecruiterGTM Community Membership and Build Agreement - {who}") + ".pdf"

    out_dir = args.out_dir or (os.getcwd() if args.config == "-"
                               else os.path.dirname(os.path.abspath(args.config)))
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, filename)

    agreements_dir = os.path.expanduser("~/Desktop/agreements")
    dest = os.path.join(agreements_dir, filename)

    # Never silently overwrite: a re-fired workflow must not clobber a
    # countersigned PDF sitting in ~/Desktop/agreements/.
    if not args.force:
        targets = [out_path] if args.no_desktop_copy else [out_path, dest]
        for existing_path in targets:
            if os.path.exists(existing_path):
                sys.exit(
                    f"ERROR: {existing_path} already exists. Re-run with --force to overwrite, "
                    "but check first that it is not a countersigned copy."
                )

    pdf.output(out_path)
    print(f"PDF saved: {out_path}")

    if not args.no_desktop_copy:
        # Rule B0-2: every agreement lands in ~/Desktop/agreements/
        os.makedirs(agreements_dir, exist_ok=True)
        shutil.copy2(out_path, dest)
        print(f"PDF copied to: {dest}")


if __name__ == "__main__":
    main()
