#!/usr/bin/env python3
"""
Schedule 1 -- Data Processing Agreement.

Shared module. Any RecruiterGTM agreement generator can append this schedule so
the DPA travels inside the signed agreement rather than as a second document
nobody chases:

    from dpa_schedule import render_dpa
    render_dpa(pdf, cfg)

Structured against the mandatory content of GDPR Article 28(3).

TWO PARTS ON PURPOSE:
  Part A -- RecruiterGTM as PROCESSOR for personal data already held in the
            Client's own systems. This part is settled.
  Part B -- RecruiterGTM as an INDEPENDENT CONTROLLER for research it sources
            itself (TAM and market-map builds), because we choose the sources,
            vendors and criteria. Per Hamza's compliance research, that is
            likely our role rather than the Client's.

Part B deliberately states the role WITHOUT promising a specific Article 14
notification method. Reyhan has not decided between notifying, relying on the
disproportionate-effort exemption, or importing less, and a promise we might not
keep is worse than acknowledging the role. Counsel confirms the mechanism.

Standard Contractual Clauses are referenced, not reproduced. The SCC form is
prescribed and module selection is a legal call -- do not paraphrase it here.
"""

from fpdf.enums import XPos, YPos


# Jurisdiction is NEVER defaulted. This module was written for an Australian
# client (Amber Crowe, CCInternational Pty Ltd) and the hardcoded "Australia"
# rode into a UK client's signed agreement on 2026-09-27 (Darren Simmons, EISG).
# A missing key must stop the build, not quietly inherit the last client's country.
_REQUIRED = {
    "dpa_client_establishment":
        'Where the CLIENT is established, as a bare noun phrase that follows '
        '"the Client is established in" -- e.g. "the United Kingdom", "Australia".',
    "dpa_applicable_laws":
        'The data protection laws that apply, as a list that follows "including" '
        '-- e.g. "the UK GDPR and the EU GDPR", '
        '"the Australian Privacy Act 1988, the UK GDPR, and the EU GDPR".',
}


def _cfg(C, key):
    v = (C or {}).get(key)
    if not v or not str(v).strip():
        raise ValueError(
            "dpa_schedule: missing required config key '%s'.\n  %s\n"
            "Set it per client. It is deliberately not defaulted." % (key, _REQUIRED[key])
        )
    return str(v).strip()



def render_dpa(pdf, C):
    """Append Schedule 1 to an already-built agreement PDF."""
    # Which GDPR regime(s) the definitions and transfer clause cite. Optional, and the
    # default reproduces the original wording exactly, so existing clients are unchanged.
    # An EU-only client (e.g. the Netherlands) sets "the EU GDPR" so no UK law is cited.
    gdpr = (C or {}).get("dpa_gdpr_regimes") or "the UK GDPR and the EU GDPR"
    gdpr_or = gdpr.replace(" and ", " or ")
    transfer_tools = ("the applicable Standard Contractual Clauses or UK International Data "
                      "Transfer Agreement") if "UK" in gdpr else "the applicable Standard Contractual Clauses"
    pdf.add_page()

    pdf.set_font("Helvetica", "B", 15)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(0, 10, "Schedule 1 - Data Processing Agreement",
             new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(70, 70, 70)
    pdf.cell(0, 6, "Forms part of, and is governed by, the Agreement to which it is attached",
             new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
    pdf.ln(3)
    pdf.set_draw_color(0, 0, 0)
    pdf.set_line_width(0.6)
    pdf.line(20, pdf.get_y(), 190, pdf.get_y())
    pdf.set_line_width(0.2)
    pdf.ln(5)

    pdf.body_text(
        "This Schedule sets out how the Parties handle personal data processed in connection with the "
        "Agreement. It applies to the extent that data protection law applies to that processing, "
        "including " + _cfg(C, "dpa_applicable_laws") + ". Where this Schedule "
        "conflicts with the body of the Agreement, this Schedule prevails in respect of personal data."
    )

    # -- 1. DEFINITIONS --
    pdf.section_title("1.  Definitions")
    for item in [
        '"Personal Data" means any information relating to an identified or identifiable natural person that is processed under the Agreement, including candidate and client contact records, CVs, and information inferred by an AI system about a person.',
        '"Processing", "Controller", "Processor", "Data Subject", and "Personal Data Breach" carry the meanings given in ' + gdpr + '.',
        '"Client Systems Data" means Personal Data already held in the Client\'s own systems (including its ATS, inbox, and stored records) that RecruiterGTM accesses to deliver the build.',
        '"Sourced Research Data" means Personal Data that RecruiterGTM itself identifies, collects, or enriches from external sources when producing a market map, target list, or similar research output.',
    ]:
        pdf.bullet(item)

    # -- 2. ROLES --
    pdf.section_title("2.  Roles of the Parties")
    pdf.body_text(
        "The Parties acknowledge that their roles differ depending on the data concerned."
    )
    pdf.sub_title("2.1  Client Systems Data - RecruiterGTM as Processor")
    pdf.body_text(
        "The Client is the Controller of Client Systems Data. RecruiterGTM acts as Processor and "
        "processes that data only to deliver the build described in the Agreement. Part A of this "
        "Schedule applies."
    )
    pdf.sub_title("2.2  Sourced Research Data - RecruiterGTM as Independent Controller")
    pdf.body_text(
        "Where RecruiterGTM determines the sources, selection criteria, and data providers used to "
        "produce research outputs, RecruiterGTM acts as an independent Controller in respect of that "
        "collection and is responsible for its own obligations as Controller. The Client becomes a "
        "Controller of that data once it is delivered to the Client and the Client decides how to use "
        "it. Part B of this Schedule applies. Neither Party acts as the other's Processor in respect "
        "of Sourced Research Data, and the Parties are not joint Controllers."
    )

    # -- PART A --
    pdf.section_title("Part A - RecruiterGTM as Processor")

    pdf.sub_title("3.  Subject Matter, Duration, Nature and Purpose")
    pdf.body_text(
        "The subject matter is the delivery of the build described in Section 1.1 of the Agreement. "
        "Processing lasts from the Effective Date until completion of the build and the return or "
        "deletion of data under clause 10. The nature and purpose of processing is the configuration, "
        "connection, migration, organisation, and testing of the Client's systems, and the generation "
        "of research, drafting, and shortlisting outputs for the Client's own review and use."
    )
    pdf.body_text("The categories of Personal Data and Data Subjects are set out in Annex A.")

    pdf.sub_title("4.  Processing on Documented Instructions")
    for item in [
        "RecruiterGTM processes Client Systems Data only on the Client's documented instructions, including in relation to transfers, unless required otherwise by law, in which case RecruiterGTM will inform the Client before processing unless the law prohibits it.",
        "The Agreement, together with this Schedule, constitutes the Client's initial documented instructions.",
        "RecruiterGTM will inform the Client if, in its opinion, an instruction infringes applicable data protection law.",
        "RecruiterGTM will not sell Client Systems Data, and will not use it to train, fine-tune, or improve any RecruiterGTM product, template, or model.",
    ]:
        pdf.bullet(item)

    pdf.sub_title("5.  Confidentiality of Personnel")
    pdf.body_text(
        "RecruiterGTM ensures that any person authorised to process Client Systems Data is bound by an "
        "obligation of confidentiality no less protective than the Agreement, is subject to appropriate "
        "access controls, and processes the data only as necessary to perform their role."
    )

    pdf.sub_title("6.  Security")
    pdf.body_text(
        "RecruiterGTM implements appropriate technical and organisational measures to protect Client "
        "Systems Data against unauthorised or unlawful processing and against accidental loss, "
        "destruction, or damage. Those measures are described in Annex B."
    )

    pdf.sub_title("7.  Sub-processors")
    for item in [
        "The Client gives RecruiterGTM general authorisation to engage sub-processors for the purposes described in this Schedule.",
        "RecruiterGTM maintains a current list of sub-processors and makes it available to the Client on request. RecruiterGTM will give the Client reasonable notice of any intended addition or replacement, and the Client may object on reasonable data protection grounds.",
        "RecruiterGTM imposes on each sub-processor data protection obligations no less protective than those in this Schedule, and remains liable to the Client for the performance of each sub-processor's obligations.",
    ]:
        pdf.bullet(item)

    pdf.sub_title("8.  Assistance with Data Subject Rights")
    pdf.body_text(
        "Taking into account the nature of the processing, RecruiterGTM assists the Client by "
        "appropriate technical and organisational measures, insofar as possible, in fulfilling the "
        "Client's obligation to respond to requests to exercise Data Subject rights, including access, "
        "rectification, erasure, restriction, portability, and objection. RecruiterGTM will notify the "
        "Client without undue delay if it receives such a request directly, and will not respond to it "
        "except on the Client's instructions or as required by law."
    )

    pdf.sub_title("9.  Personal Data Breach and Impact Assessments")
    for item in [
        "RecruiterGTM notifies the Client without undue delay, and in any event within 72 hours, after becoming aware of a Personal Data Breach affecting Client Systems Data, and provides the information reasonably available to it to allow the Client to meet its own notification obligations.",
        "RecruiterGTM provides reasonable assistance to the Client with data protection impact assessments and any prior consultation with a supervisory authority, taking into account the nature of the processing and the information available to RecruiterGTM.",
    ]:
        pdf.bullet(item)

    pdf.sub_title("10.  Deletion or Return")
    pdf.body_text(
        "Within 30 days of completion of the build, or earlier on the Client's written request, "
        "RecruiterGTM will at the Client's choice return or securely delete all Client Systems Data in "
        "its possession outside the Client's own systems, including copies held by sub-processors, and "
        "will remove its own access to the Client's accounts. RecruiterGTM may retain data where "
        "required by law, in which case this Schedule continues to apply to it."
    )

    pdf.sub_title("11.  Information and Audit")
    pdf.body_text(
        "RecruiterGTM makes available to the Client the information reasonably necessary to demonstrate "
        "compliance with this Schedule, and allows for and contributes to audits, including inspections, "
        "conducted by the Client or an auditor it mandates. Audits take place on reasonable prior "
        "notice, no more than once in any 12-month period unless required by a supervisory authority or "
        "following a Personal Data Breach, during business hours, and without unreasonable disruption."
    )

    pdf.sub_title("12.  International Transfers")
    pdf.body_text(
        "RecruiterGTM LLC is established in the United States and the Client is established in "
        + _cfg(C, "dpa_client_establishment") + ", so processing under the Agreement involves transfers "
        "of Personal Data across borders. Where Personal Data is subject to " + gdpr_or + ", "
        "the Parties will put in "
        "place an appropriate transfer mechanism before such data is transferred, including "
        + transfer_tools + ", which on "
        "execution form part of this Schedule. RecruiterGTM applies the measures in Annex B to data in "
        "transit and at rest."
    )

    # -- PART B --
    pdf.section_title("Part B - RecruiterGTM as Independent Controller")
    pdf.sub_title("13.  Sourced Research Data")
    for item in [
        "RecruiterGTM is responsible for its own obligations as Controller in respect of the collection of Sourced Research Data, including establishing a lawful basis for that collection and meeting the applicable transparency obligations owed to Data Subjects.",
        "RecruiterGTM will maintain a record of the sources and providers used, and will make a description of them available to the Client on request.",
        "RecruiterGTM will not knowingly include special category data in a research output.",
        "Once Sourced Research Data is delivered, the Client is a Controller in its own right and is responsible for its own use of that data, including any outreach it conducts and any transparency obligation arising from that outreach.",
        "Each Party is responsible for responding to Data Subject requests relating to its own processing, and will notify the other Party without undue delay of any request that concerns the other Party's processing.",
    ]:
        pdf.bullet(item)

    pdf.sub_title("14.  Automated Decision-Making")
    pdf.body_text(
        "The systems delivered under the Agreement produce research, drafting, and shortlisting outputs. "
        "They do not make decisions about individuals. The Client is responsible for every decision "
        "affecting a Data Subject and maintains a meaningful human review in any decision to reject, "
        "exclude, or rank a candidate, as set out in Section 8.4 of the Agreement."
    )

    # -- ANNEX A --
    pdf.section_title("Annex A - Description of Processing")
    for label, value in [
        ("Categories of Data Subject", C.get("dpa_data_subjects", "Candidates, prospective candidates, client contacts, and prospective client contacts.")),
        ("Categories of Personal Data", C.get("dpa_data_categories", "Name, contact details, employment history, CV content, professional profile and public profile information, correspondence, and information inferred by an AI system about a person.")),
        ("Special Category Data", "None is requested or required. The Client should not upload special category data other than where strictly necessary, and will inform RecruiterGTM if it does."),
        ("Frequency of Processing", "Continuous for the duration of the build; intermittent thereafter for support requests."),
        ("Duration", C.get("dpa_retention", "For the duration of the build, then return or deletion within 30 days under clause 10.")),
        ("Purpose", "Delivery of the build described in Section 1.1 of the Agreement."),
    ]:
        pdf.sub_title(label)
        pdf.body_text(value)

    # -- ANNEX B --
    pdf.section_title("Annex B - Technical and Organisational Measures")
    for item in [
        "Systems are built and operated within the Client's own accounts and tenancies, under the Client's own permissions, so the Client retains the ability to revoke RecruiterGTM's access at any time.",
        "Access is limited to personnel who need it to deliver the build, and is granted on a least-privilege basis and removed on completion or on a change of personnel.",
        "AI platforms used to process Personal Data must be on a business or enterprise plan with a data processing agreement in place, and must not train on submitted content by default, as required by Section 8.2 of the Agreement.",
        "Credentials and access tokens are held in access-controlled storage and are never shared over plain text channels.",
        "Working copies of Client data held outside the Client's systems are kept to the minimum required and deleted under clause 10.",
        "Personnel with access are bound by written confidentiality obligations.",
        "Personal Data Breaches are notified to the Client within 72 hours of RecruiterGTM becoming aware of them.",
    ]:
        pdf.bullet(item)

    # -- ANNEX C --
    pdf.section_title("Annex C - Sub-processors")
    pdf.body_text(
        C.get(
            "dpa_subprocessor_note",
            "RecruiterGTM engages third-party providers for hosting, AI processing, data enrichment, "
            "and outreach delivery. A current list naming each sub-processor and the categories of data "
            "it receives is maintained by RecruiterGTM and provided to the Client on request, and on "
            "each change under clause 7.",
        )
    )
