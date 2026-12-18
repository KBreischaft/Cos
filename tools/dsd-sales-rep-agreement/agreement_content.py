# -*- coding: utf-8 -*-
"""
Wording for the Desert Sky Design Independent Sales Representative Agreement.

Edit the wording here; build.py renders it in the Desert Sky Design contract look.
Sections 8 to 11 and 13 come from the Company's Non-Compete, Non-Disclosure, and
Non-Solicitation Agreement (latest version supplied by Kyle, 2026-12-16), unchanged
except for "Recipient" -> "Representative" and section numbers.

Block types:
  ("h3", "Heading")                       section heading
  ("cl", "2.1", "Title.", "Text")         numbered clause, bold title (title may be "")
  ("p", "Text")                           plain paragraph (indented with clauses)
  ("ul", ["item", ...])                   bullet list (kept with the clause above it)
  ("table", ["col", ...], [[...], ...])   table
  ("initials", "Text")                    acknowledgment with a Representative initials line
  ("exhibit", "EXHIBIT A", "Title")       starts an exhibit on a new page
  ("sig",)                                signature block
  ("receipt",)                            signed-copy receipt block (A.R.S. 44-1798.01(B))
**bold** is allowed inside text.
"""

REP_NAME = "Michelle Burrola"
TITLE = "Independent Sales Representative Agreement"

# Commission ladder: (low, high or None, rate, label). The rate for the tier the
# Initial Staging Fee falls in applies to the WHOLE fee (Section 3.3).
# Thresholds sit at $X,500 so the Company's standard $X,750 price points land inside a
# tier, never just below one (Kyle, 2026-12-16).
TIERS = [
    (0, 4999.99, 0.05, "Under $5,000 (approved exceptions only, Section 3.4)"),
    (5000, 6499.99, 0.07, "$5,000.00 to $6,499.99"),
    (6500, 8499.99, 0.08, "$6,500.00 to $8,499.99"),
    (8500, 10499.99, 0.10, "$8,500.00 to $10,499.99"),
    (10500, 13499.99, 0.12, "$10,500.00 to $13,499.99"),
    (13500, 16499.99, 0.15, "$13,500.00 to $16,499.99"),
    (16500, None, 0.20, "$16,500.00 and above"),
]
DIBS_ROWS = [[t, "________"] for t in [
    "(a) That the contractor is not insured under the contracting party’s health insurance coverage or workers’ "
    "compensation insurance coverage.",
    "(b) That the contracting party does not restrict the contractor’s ability to perform services for or through "
    "other parties and the contractor is authorized to accept work from and perform work for other businesses and "
    "individuals besides the contracting party.",
    "(c) That the contractor has the right to accept or decline requests for services by or through the "
    "contracting party.",
    "(d) That the contracting party expects that the contractor provides services for other parties.",
    "(e) That the contractor is not economically dependent on the services performed for or in connection with "
    "the contracting party.",
    "(f) That the contracting party does not dictate the performance, methods or process the contractor uses to "
    "perform services.",
    "(g) That the contracting party has the right to impose quality standards or a deadline for completion of "
    "services performed, or both, but the contractor is authorized to determine the days worked and the time "
    "periods of work.",
    "(h) That the contractor will be paid by or through the contracting party based on the work the contractor is "
    "contracted to perform and that the contracting party is not providing the contractor with a regular salary or "
    "any minimum, regular payment.",
    "(i) That the contractor is responsible for providing and maintaining all tools and equipment required to "
    "perform the services performed.",
    "(j) That the contractor is responsible for all expenses incurred by the contractor in performing the services.",
]]
CONSULT_FEE = 165
PRESENTATION_FEE = 100
LONG_EVENT_FEE = 150
EXAMPLE_FEES = [5750, 6750, 7750, 8750, 9750, 10750, 11750, 12750, 13750, 14750, 15750, 16750]


def rate_for(fee):
    for lo, hi, r, _ in TIERS:
        if fee >= lo and (hi is None or fee <= hi):
            return r
    raise ValueError(fee)


def money(n):
    from decimal import Decimal, ROUND_HALF_UP
    n = Decimal(str(n)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return f"${n:,.0f}" if n == n.to_integral_value() else f"${n:,.2f}"


def tier_rows():
    return [[label, f"{int(round(r * 100))}%"] for _, _, r, label in TIERS]


def example_rows():
    rows = []
    for f in EXAMPLE_FEES:
        r = rate_for(f)
        c = f * r
        rows.append([money(f), f"{int(round(r * 100))}%", money(c), money(c + CONSULT_FEE)])
    return rows


BLOCKS = [
    ("p", "This Independent Sales Representative Agreement (“Agreement”) is entered into as of the "
          "date signed below (the “Effective Date”), by and between DESERT SKY DESIGN AZ, LLC, an Arizona "
          "limited liability company with its principal office at 7061 North Camino Martin Suite 150, Tucson, "
          "Arizona 85741 (“Company”), and the undersigned individual (“Representative”)."),
    ("p", "The Company and Representative are collectively referred to as the “Parties.”"),

    # 1
    ("h3", "1. Purpose"),
    ("p", "The Company has developed substantial goodwill, client relationships, vendor networks, confidential "
          "business methods, and proprietary information relating to luxury home staging and interior design "
          "services. The Company engages Representative to develop new staging business for the Company, and "
          "Representative acknowledges that they will have access to such information in the course of that "
          "engagement. This Agreement sets out how Representative is engaged and compensated, and is intended to "
          "protect the Company’s legitimate business interests."),

    # 2
    ("h3", "2. Engagement and Independent Contractor Status"),
    ("cl", "2.1", "Services.", "Representative will identify and develop prospective clients for the Company’s "
     "home staging services, including homeowners, sellers, real estate agents and teams, builders, and investors; "
     "complete Previews as described in Section 3.6; deliver agent presentations as "
     "described in Section 3.7; and support prospective clients until they sign a Company staging agreement."),
    ("cl", "2.2", "Independent Contractor.", "Representative is an independent contractor, not an employee, "
     "partner, or agent of the Company. Representative controls the manner, means, hours, and location of their "
     "work, may decline any request for services, provides their own vehicle, phone, and equipment, and is not entitled to wages, overtime, benefits, "
     "or expense reimbursement except as this Agreement states. Representative will provide a completed IRS Form "
     "W-9 and is responsible for all of their own taxes. The Company will issue IRS Form 1099 as required by law. "
     "The Company does not supervise or control how Representative performs the services. The requirements in "
     "Sections 3.6, 3.7, and 4 describe the deliverables the Company needs to accept work and calculate "
     "compensation; they do not govern how or when Representative works. Representative is not entitled to "
     "workers’ compensation benefits from the Company."),
    ("cl", "2.3", "Declaration of Independent Business Status.", "At signing, Representative will also sign a "
     "Declaration of Independent Business Status under A.R.S. § 23-1601 in the form attached as Exhibit D."),
    ("cl", "2.4", "No Authority to Bind.", "Only the Company sets prices, approves any price adjustment, accepts or "
     "declines an engagement, and signs staging agreements. Representative may not quote a price the Company has "
     "not approved in writing, promise any term, discount, date, or result, or sign anything on the Company’s "
     "behalf."),
    ("cl", "2.5", "Direct Competitors.", "During the term of this Agreement, Representative will not sell, "
     "promote, or refer the services of any home staging or interior design business that competes directly with "
     "the Company. Representative is free to do any other work, including design work for businesses that do not "
     "compete directly with the Company, such as closet, cabinet, or organizing companies."),
    ("cl", "2.6", "Insurance.", "Representative will maintain automobile insurance on any vehicle used for "
     "Company business and will provide proof of coverage on request. Representative is responsible for their own "
     "vehicle, travel, and personal property."),

    # 3
    ("h3", "3. Compensation"),
    ("cl", "3.1", "Overview.", "Representative earns three types of compensation, and only these: (a) a commission "
     "on each Qualifying Staging Agreement, (b) a Consultation Fee, and (c) an Agent Presentation Fee. Each is "
     "defined below. There is no salary, draw, or retainer."),
    ("cl", "3.2", "Qualifying Staging Agreement; Initial Staging Fee.", "A “Qualifying Staging Agreement” is a "
     "staging agreement the Company signs for a property on which Representative is the primary point of contact "
     "(Section 4.3) and whose client or agent is not a House Account (Section 4). The “Initial Staging Fee” is the "
     "total fee for the initial staging term stated in that agreement, after any price adjustment the Company "
     "approves. It excludes sales tax, extension and renewal fees, damage and cleaning charges, reimbursable costs, "
     "furniture or inventory sales, and design or renovation services, unless the Company agrees otherwise in "
     "writing. Representative does not need to complete a Preview to earn a commission."),
    ("cl", "3.3", "Commission Rate.", "The commission is a percentage of the Initial Staging Fee, set by the tier "
     "the Initial Staging Fee falls in, as shown in Exhibit A. The rate for that tier applies to the entire Initial "
     "Staging Fee, not only to the portion above the tier’s starting amount."),
    ("table", ["Initial Staging Fee", "Commission rate"], "TIERS"),
    ("cl", "3.4", "Minimum Staging Fee.", "The Company’s minimum Initial Staging Fee is $5,000. The Company may, "
     "in its sole discretion and in writing, approve a lower fee for strategic reasons. An approved agreement below "
     "$5,000 earns a commission of 5%."),
    ("cl", "3.5", "Changes in Scope.", "If the Company and the client sign a change to the Initial Staging Fee before "
     "installation, the commission is recalculated on the revised fee, including the tier. Changes after "
     "installation do not change the commission."),
    ("cl", "3.6", "Consultation Fee.", f"Representative earns a Consultation Fee of {money(CONSULT_FEE)} for each "
     "completed Preview. A “Preview” means holding the necessary calls and meetings with the prospective client "
     "(the homeowner, seller, buyer, or their agent), going to the residence, and completing the preview of the "
     "residence using the Company app, “DSD Studio,” or another process the Company has approved in advance, "
     "including taking measurements and capturing videos and photos of all areas inside and outside the residence. "
     "The Consultation Fee is inclusive of all time, travel time, and travel-related costs. A Consultation Fee is "
     "earned only when all of the following are true:"),
    ("ul", [
        "the property’s client or agent is not a House Account, or, if it is a House Account, the Company asked "
        "Representative in advance to complete the Preview;",
        "the Preview was logged in the Company’s client system before it took place;",
        "the complete Preview, with all measurements, photos, and videos, is uploaded to DSD Studio within one (1) "
        "business day after the visit; and",
        "no Consultation Fee has already been paid for the same property in the prior twelve (12) months.",
    ]),
    ("p", "The Consultation Fee is earned whether or not the client signs a staging agreement, and is in addition to "
          "any commission."),
    ("cl", "3.7", "Agent Presentation Fee.", f"Representative earns an Agent Presentation Fee of "
     f"{money(PRESENTATION_FEE)} for each presentation or lunch and learn at a real estate office that is scheduled "
     "and approved by the Company in advance, lasts at least twenty (20) minutes, and is attended by at least two (2) "
     "real estate agents other than Representative. Any approved event longer than ninety (90) minutes is paid at a "
     f"fixed {money(LONG_EVENT_FEE)} instead. Representative will log the attendees’ names and contact details in "
     "the Company’s client system within two (2) business days. These fees are inclusive of all time, travel "
     "time, and travel-related costs. The Company pays for Company marketing collateral and for meals, snacks, and "
     "sponsorships it approves in writing in advance."),
    ("cl", "3.8", "When Compensation Is Earned and Paid.", "A commission is earned when the Company receives payment "
     "in full of the Initial Staging Fee. Consultation and Agent Presentation Fees are earned when the requirements "
     "above are met. The Company pays all earned compensation by electronic transfer by the fifteenth (15th) day of "
     "the month after it is earned, with a statement listing each item. If a client pays only part of the Initial "
     "Staging Fee and the Company writes off, waives, or settles the balance, the commission is earned on the "
     "amount actually received and paid on the next regular payment date. The Company will not delay, "
     "restructure, rebill, or re-document a staging agreement, or end this Agreement, for the purpose of avoiding "
     "or reducing a commission."),
    ("cl", "3.9", "Refunds.", "If the Company refunds all or part of an Initial Staging Fee, the commission on the "
     "refunded amount is reversed. The Company may deduct a reversed commission from Representative’s next "
     "payments, and will show each deduction on the statement. Consultation and Agent Presentation Fees are not "
     "reversed."),
    ("cl", "3.10", "Statement Review.", "Representative may question any statement in writing within sixty (60) days "
     "after receiving it, and the Company will make the related records available for review. The Parties will "
     "resolve any difference promptly and in good faith."),
    ("cl", "3.11", "Expenses.", "Representative pays their own expenses. The Company reimburses only expenses it "
     "approves in writing before they are incurred."),
    ("cl", "3.12", "Changes to Compensation.", "The Company may change the commission rates, tiers, "
     "Consultation Fee, or Agent Presentation Fee by giving Representative a revised Exhibit A at least sixty (60) "
     "days before the change takes effect, delivered under Section 15.5. Representative will sign a receipt for "
     "each revised Exhibit A; the change takes effect on its stated date whether or not the receipt is signed. A "
     "change applies to staging agreements signed, and to Previews and presentations completed, on or after the "
     "date it takes effect, except that a deal in progress keeps the prior rates. A deal is in progress if, before "
     "the change took effect, Representative completed the Preview for the property or the Company sent the client "
     "a staging proposal, and the client signs the staging agreement within ninety (90) days after the change "
     "took effect. A change never reduces compensation on a staging agreement signed, or on work completed, before "
     "the change took effect."),

    # 4
    ("h3", "4. Accounts"),
    ("p", "Every client and agent is an account of the Company. This Section decides when Representative is paid "
          "on an account."),
    ("cl", "4.1", "House Accounts.", "A “House Account” is any real estate agent, brokerage team, builder, "
     "investor, homeowner, or other client with whom the Company has done business in the twelve (12) months before "
     "Representative first logs them in the Company’s client system. “Done business” means the Company signed a "
     "staging, design, or other services agreement with that person, or with a client for a property that person "
     "listed or referred. No commission or Agent Presentation Fee is paid on a House Account. A Consultation Fee is paid on a House "
     "Account only for a Preview the Company asked Representative in advance to complete (Section 3.6). "
     "Exhibit B lists the House Accounts known at signing; any account meeting this definition is a House Account "
     "whether or not it is listed."),
    ("cl", "4.2", "Representative’s Accounts.", "Any agent or client that is not a House Account when "
     "Representative first logs it in the Company’s client system is a “Representative’s Account.” This includes "
     "agents and clients the Company worked with more than twelve (12) months earlier and has won back. If more "
     "than one person logs the same account, the first entry in the client system controls. A Representative’s "
     "Account stays with Representative for twenty-four (24) months from the date the Company signs its first "
     "staging agreement with that account. After that, it becomes a House Account."),
    ("cl", "4.3", "Primary Point of Contact.", "Representative earns commission on a Representative’s Account "
     "only for a property on which Representative is the primary point of contact. That means Representative leads "
     "the Company’s communication with the client or agent about that property through the signing of the staging "
     "agreement, as recorded in the Company’s client system. If someone else at the Company is the primary point of "
     "contact for a property, no commission is paid to Representative on that property."),

    # 5
    ("h3", "5. Standards of Conduct"),
    ("cl", "5.1", "Brand and Materials.", "Representative will present the Company accurately and professionally, use "
     "only marketing materials, price information, and messaging the Company has approved, and follow the Company’s "
     "brand guidelines."),
    ("cl", "5.2", "Client Homes.", "Representative will treat every residence with care, enter only with the owner’s "
     "or listing agent’s authorization, follow lockbox and showing rules, and keep photographs and videos to the "
     "property itself, without people, personal documents, or other private information."),
    ("cl", "5.3", "Client System.", "Representative will log accounts, Previews, and presentations in the "
     "Company’s client system as Sections 3.6, 3.7, and 4 require, so the Company can confirm House Account status "
     "and calculate compensation."),
    ("cl", "5.4", "Compliance with Law.", "Representative will comply with all laws that apply to their outreach, "
     "including telemarketing, do-not-call, text messaging, email, and privacy laws, and will honor every opt-out "
     "request. Representative will not use automatic dialers, prerecorded or artificial voice messages, or mass "
     "or automated text messaging without the Company’s prior written approval."),

    # 6
    ("h3", "6. Recording of Calls and Meetings"),
    ("cl", "6.1", "Recording Expected.", "Representative acknowledges that the Company expects Representative to record "
     "calls, virtual meetings, and in-person consultations with prospective clients and agents, using recording and "
     "note-taking tools the Company approves, including AI note-taking tools, and to save those recordings to the "
     "Company’s systems."),
    ("cl", "6.2", "Representative’s Consent.", "Representative consents to the Company recording, transcribing, and "
     "storing any call, virtual meeting, or in-person meeting in which Representative takes part with the Company, or "
     "on the Company’s behalf, for the whole term of this Agreement, without separate notice each time. The Company "
     "may use these recordings for quality, training, client service, compliance, verifying compensation, and "
     "resolving disputes."),
    ("cl", "6.3", "Consent of Others.", "Representative is responsible for following the recording laws that apply to "
     "each conversation. When any participant is outside Arizona, or the law requires the consent of everyone in the "
     "conversation, Representative will tell all participants at the start that the conversation is being recorded "
     "and obtain their consent before recording."),
    ("cl", "6.4", "Ownership of Recordings.", "All recordings, transcripts, and notes made for Company business are the "
     "Company’s property and Confidential Information, and Section 11.4 applies to them when this Agreement "
     "ends."),
    ("initials", "Representative has read this Section 6, has had the opportunity to ask questions about it, and "
                 "understands that calls and meetings are and will be recorded as described. Representative will "
                 "not later claim to have been unaware that calls and meetings were being recorded."),

    # 7 (Non-Disclosure, base section 2)
    ("h3", "7. Non-Disclosure of Confidential Information"),
    ("cl", "7.1", "Definition.", "“Confidential Information” includes, without limitation, all business "
     "information relating to the Company’s operations, clients, pricing, vendor relationships, staging methods, "
     "design processes, marketing strategies, financial arrangements, contracts, and other proprietary data, whether "
     "oral, written, or electronic. Confidential Information does not include information that (a) is or becomes "
     "public through no fault of Representative, (b) Representative knew before the engagement without a duty of "
     "confidence, or (c) Representative receives from a third party who may lawfully disclose it."),
    ("cl", "7.2", "Obligations.", "Representative shall not, during or after their engagement, disclose, use, copy, or "
     "permit the disclosure or use of any Confidential Information except as expressly authorized by the Company."),
    ("cl", "7.3", "Duration.", "These obligations last during the engagement and for three (3) years after it "
     "ends, except that obligations for the Company’s trade secrets, including non-public client and prospect lists, "
     "pricing models, and vendor terms, last for as long as the information remains a trade secret under applicable "
     "law."),
    ("cl", "7.4", "Protected Disclosures.", "Nothing in this Agreement prohibits Representative from reporting "
     "possible violations of law to a government agency. Under 18 U.S.C. § 1833(b), an individual is immune from "
     "liability under any federal or state trade secret law for disclosing a trade secret (a) in confidence to a "
     "government official or an attorney solely for the purpose of reporting or investigating a suspected violation "
     "of law, or (b) in a complaint or other document filed under seal in a lawsuit or other proceeding."),

    # 8 (Non-Compete, base section 3)
    ("h3", "8. Non-Compete"),
    ("cl", "8.1", "Restriction.", "For twelve (12) months after this Agreement ends, Representative will not, "
     "directly or indirectly, (a) act as a sales representative, business development representative, or referral "
     "source for, or (b) own, operate, be employed by, consult for, or otherwise provide services in any other role "
     "to, any business engaged primarily in home staging that serves properties located in the Restricted Area."),
    ("cl", "8.2", "Restricted Area.", "This restriction always applies in Pima County, Arizona (the Tucson "
     "metropolitan area). It also applies in Maricopa County, Arizona (the Phoenix metropolitan area), but only if "
     "the Company staged at least one property in Maricopa County during the twelve (12) months before this "
     "Agreement ended. If the Company did not, the restriction is limited to Pima County. On Representative’s "
     "written request, the Company will confirm in writing within five (5) business days which counties apply."),
    ("cl", "8.3", "Separate Restrictions.", "Clauses (a) and (b) of Section 8.1, and each county in Section 8.2, "
     "are separate restrictions. If a court finds any of them unenforceable, it may strike that restriction and "
     "enforce the rest."),

    # 9 (Non-Solicitation, base section 4)
    ("h3", "9. Non-Solicitation"),
    ("cl", "9.1", "Clients and Agents.", "For eighteen (18) months after this Agreement ends, Representative will "
     "not, on behalf of any home staging business other than the Company, solicit home staging business from "
     "(a) any Representative’s Account, or any client or real estate agent with whom Representative communicated "
     "about Company business; or (b) any other client or real estate agent the Company did business with during the "
     "twelve (12) months before this Agreement ended. The Company will give Representative a list of the clients "
     "and agents covered by (b) on request."),
    ("cl", "9.2", "Staff.", "For eighteen (18) months after this Agreement ends, Representative will not solicit or "
     "recruit any person who is, or was during the prior six (6) months, an employee or contractor of the Company "
     "to leave the Company or to provide home staging services to a competitor. General advertisements not "
     "directed at Company personnel are not solicitation."),
    ("cl", "9.3", "Vendors.", "For eighteen (18) months after this Agreement ends, Representative will not induce any "
     "vendor or supplier of the Company to stop or reduce doing business with the Company."),
    ("cl", "9.4", "Separate Restrictions.", "Sections 9.1(a), 9.1(b), 9.2, and 9.3 are separate restrictions. If a "
     "court finds any of them unenforceable, it may strike that restriction and enforce the rest."),

    ("initials", "Representative acknowledges that the restrictions in Sections 7 through 9 are fair and "
     "reasonable in time, area, and scope; that they are supported by the compensation, leads, relationships, and "
     "Confidential Information Representative receives under this Agreement; and that Representative has had the "
     "opportunity to review them with an advisor of Representative’s choice before signing."),

    # 10 (Ownership, base section 5, plus client data)
    ("h3", "10. Ownership of Work Product and Social Media Content"),
    ("cl", "10.1", "Company Ownership.", "Representative hereby assigns to the Company all right, title, and "
     "interest, including copyright, in all photographs, videos, previews, designs, layouts, notes, prospect and "
     "client lists, and other work product Representative creates for Company business, effective on creation. "
     "This includes property previews, photographs and videos captured in DSD Studio, and all records in the "
     "Company’s client system. Representative will sign any document reasonably needed to confirm this "
     "assignment."),
    ("cl", "10.2", "Social Media Content.", "Representative may, with the Company’s permission, take and post "
     "photographs or content related to work performed for the Company on their personal or professional social "
     "media accounts. Any such posts must prominently tag or otherwise credit Desert Sky Design in a manner that is "
     "reasonably visible to viewers."),
    ("cl", "10.3", "Inquiries and Leads.", "If any third party solicits, inquires about, or seeks staging or design "
     "services as a result of such postings, Representative shall immediately and exclusively direct such inquiries "
     "to the Company. Representative shall not accept or pursue such opportunities on their own behalf or on behalf "
     "of another business."),
    ("cl", "10.4", "Use After Engagement Ends.", "Upon termination of Representative’s engagement with the Company, "
     "Representative shall not continue to post, republish, or otherwise use photographs, designs, or other content "
     "created during their engagement without the Company’s prior written consent. Any previously published "
     "content may remain live, provided it continues to prominently credit Desert Sky Design, and Representative "
     "does not represent the work as their own or as connected with another business."),

    # 11
    ("h3", "11. Term and Termination"),
    ("cl", "11.1", "Term.", "This Agreement begins on the Effective Date and continues until either Party ends it."),
    ("cl", "11.2", "Termination.", "Either Party may end this Agreement for any reason with fourteen (14) days’ "
     "written notice. The Company may end it immediately by written notice for a breach of Sections 6 through 10, or "
     "for conduct by Representative that a reasonable person would find dishonest, unlawful, or abusive toward a "
     "client, agent, or Company personnel."),
    ("cl", "11.3", "Compensation After Termination.", "(a) The Company will pay all compensation earned through "
     "the termination date within thirty (30) days after termination. (b) For any Qualifying Staging Agreement "
     "signed before the termination date, the commission is earned when the Company receives payment in full, even "
     "if that happens after termination, and is paid within fourteen (14) days after the Company receives it. "
     "(c) Representative also earns commission on any Qualifying Staging Agreement signed within thirty (30) days "
     "after termination for a property on which Representative was the primary point of contact before "
     "termination, paid within fourteen (14) days after the Company receives payment in full. (d) Except as stated "
     "in (a) through (c), no compensation is earned after termination."),
    ("cl", "11.4", "Return of Property and Information.", "Within ten (10) calendar days after this Agreement ends, "
     "whichever Party ends it and for whatever reason, Representative will:"),
    ("ul", [
        "return all Company property and materials, including marketing collateral, signage, keys, access devices, "
        "and lockbox codes;",
        "give the Company any recordings, photographs, videos, notes, and prospect or client information made for "
        "Company business that are not already in the Company’s systems;",
        "permanently delete all Confidential Information, including those items, from every personal device, email, "
        "cloud storage, and other account Representative controls;",
        "stop using the Company’s client system, DSD Studio, and all Company accounts; and",
        "confirm in writing to the Company that each of these steps is complete.",
    ]),
    ("p", "Content Representative published on social media with the Company’s permission may stay posted as "
          "Section 10.4 allows."),

    # 12
    ("h3", "12. Responsibility for Claims"),
    ("cl", "12.1", "Representative’s Responsibility.", "Representative will indemnify and hold the Company harmless "
     "from claims, losses, and reasonable attorney’s fees caused by Representative’s negligence, "
     "misrepresentations, violation of law (including recording and telemarketing laws), or use of a vehicle."),
    ("cl", "12.2", "Company’s Responsibility.", "The Company is responsible for its staging services, including "
     "installation and removal, and will indemnify and hold Representative harmless from claims, losses, and "
     "reasonable attorney’s fees caused by them."),

    # 13 (Remedies, base section 6)
    ("h3", "13. Remedies"),
    ("p", "Representative acknowledges that any breach of Sections 7 through 10 of this Agreement will cause "
          "irreparable harm to the Company. Accordingly, the Company shall be entitled to seek:"),
    ("ul", ["Injunctive relief (immediate court order to stop violation),",
            "Recovery of actual damages,",
            "Reasonable attorney’s fees and costs incurred in enforcing this Agreement."]),
    ("p", "Nothing in this Agreement limits any right or remedy Representative has under A.R.S. §§ 44-1798 "
          "through 44-1798.05."),

    # 14
    ("h3", "14. Governing Law & Venue"),
    ("p", "This Agreement shall be governed by and construed in accordance with the laws of the State of Arizona. "
          "Venue for any dispute shall be in the state or federal courts located in Pima County, Arizona."),
    ("p", "Before either Party files a lawsuit over a dispute under this Agreement, the Parties will try in good "
          "faith to resolve it for thirty (30) days after one Party gives the other written notice of the dispute, "
          "and may use a mediator if both agree. This step does not apply to a request for injunctive relief, and "
          "it does not change when any payment is due."),

    # 15
    ("h3", "15. Miscellaneous"),
    ("cl", "15.1", "Entire Agreement.", "This Agreement, including its Exhibits, constitutes the full understanding of "
     "the Parties and supersedes all prior discussions and proposals."),
    ("cl", "15.2", "Amendments.", "This Agreement may only be amended in writing signed by both Parties, except that "
     "the Company may change compensation under Section 3.12 and update the House Account list in Exhibit B under "
     "Section 4.1 without an amendment."),
    ("cl", "15.3", "Severability.", "If any provision is found unenforceable, the remainder shall remain in full force "
     "and effect."),
    ("cl", "15.4", "Assignment.", "Representative may not assign this Agreement. The Company may assign it to a "
     "successor to its business."),
    ("cl", "15.5", "Notices.", "Notices must be in writing and sent by email to the addresses below the signatures, or "
     "to a new address a Party provides by notice."),
    ("cl", "15.6", "Signed Copy and Receipt.", "The Company will give Representative a copy of this Agreement signed by "
     "both Parties, and Representative will sign the receipt in Exhibit C, as A.R.S. § 44-1798.01 requires."),
    ("cl", "15.7", "Electronic Signatures.", "Electronic signatures and copies are as valid as originals."),
    ("cl", "15.8", "Survival.", "Sections 3.8 through 3.10, 6.4, and 7 through 15 survive termination."),

    # 16
    ("h3", "16. Execution"),
    ("p", "By signing below, Representative acknowledges that they have read, understood, and voluntarily agreed to "
          "the terms of this Agreement."),
    ("sig",),

    # Exhibits
    ("exhibit", "EXHIBIT A", "Commission Schedule and Examples"),
    ("p", "The rate for the tier the Initial Staging Fee falls in applies to the entire Initial Staging Fee "
          "(Section 3.3)."),
    ("table", ["Initial Staging Fee", "Commission rate"], "TIERS"),
    ("p", "**Examples.** These are the Company’s standard price points. The last column adds one "
          "Consultation Fee, earned only if Representative also completed the Preview (Section 3.6)."),
    ("table", ["Initial Staging Fee", "Rate", "Commission", "With Consultation Fee"], "EXAMPLES"),

    ("exhibit", "EXHIBIT B", "House Accounts"),
    ("p", "The following agents, teams, builders, investors, and clients are House Accounts as of the Effective Date "
          "(Section 4.1). An account that meets the House Account definition is a House Account whether or not it "
          "appears here."),
    ("table", ["Name", "Brokerage or company", "Most recent engagement"], "BLANK8"),

    ("exhibit", "EXHIBIT C", "Receipt of Signed Agreement"),
    ("p", "Representative acknowledges receiving a copy of this Independent Sales Representative Agreement, "
          "including Exhibits A, B, and D, signed by both Parties."),
    ("receipt",),

    ("exhibit", "EXHIBIT D", "Declaration of Independent Business Status"),
    ("p", f"This declaration of independent business status is made by {REP_NAME} (contractor) in relation to "
          "services performed by the contractor for or in connection with Desert Sky Design AZ, LLC (contracting "
          "party). The contractor states and declares the following:"),
    ("p", "1. The contractor acknowledges that the contractor operates the contractor’s own independent business "
          "and is providing services for or in connection with the contracting party as an independent contractor."),
    ("p", "2. The contractor acknowledges that the contractor is not an employee of the contracting party and the "
          "services rendered for or in connection with the contracting party do not establish any right to "
          "unemployment benefits or any other right arising from an employment relationship."),
    ("p", "3. The contractor is responsible for all tax liability associated with payments received from or through "
          "the contracting party and the contracting party will not withhold any taxes from payments to the "
          "contractor."),
    ("p", "4. The contractor is responsible for obtaining and maintaining any required registration, licenses or "
          "other authorization necessary for the services rendered by the contractor."),
    ("p", "5. The contractor acknowledges at least six of the following (contractor initials each that applies):"),
    ("table", ["Statement", "Initials"], DIBS_ROWS),
    ("p", "6. The contractor acknowledges that the terms set forth in this declaration apply to the contractor, the "
          "contractor’s employees and the contractor’s independent contractors."),
    ("p", "Contractor signature: ______________________________"),
    ("p", "Date: ______________________"),
]
