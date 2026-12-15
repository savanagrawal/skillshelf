# UK website and privacy applicability

This is a decision workflow, not a static legal opinion. Check current official guidance and commencement dates on every relevant launch/legal review. Record source URL, date checked, jurisdiction, feature trigger and unresolved facts. Do not claim legal compliance from code alone. Escalate genuinely uncertain applicability/obligations for qualified advice without blocking unrelated technical fixes.

## Map processing first

Inventory operator/business identity and location, audiences/countries, signup/guest flows, likely child access, public user content, newsletter, paid sales/subscriptions, analytics/replay, advertising/affiliates, processors, data locations and transfers. Catalogue personal data including pseudonymous presence IDs, session IDs, IP/log metadata, messages, consent records and backups. Anonymous-looking IDs are not automatically outside data protection law.

For each purpose identify lawful basis, transparency, retention/deletion, processor contracts/access, security, international-transfer arrangements and rights procedures. Assess DPIA need for high-risk processing and whether an ICO data protection fee is due. Keep breach assessment/reporting procedures, accountable ownership and support contacts; do not invent a legal deadline without checking applicability.

## Cookies, localStorage, SDKs and embeds

1. Inspect actual network/storage in a clean browser before a choice, after reject, after accept, after withdrawal and on reload. Include localStorage, pixels, fingerprinting, embedded players, CAPTCHA, presence, saved preferences and third-party scripts; a cookie-only grep is insufficient.
2. Classify each purpose under current PECR: strictly necessary or other applicable exceptions versus consent-required. An analytics exception has conditions; advertising is not exempt simply because a vendor calls it analytics. Storage exemptions do not settle UK GDPR processing obligations.
3. Where required, block the relevant scripts/storage/embeds until valid choice. Offer clear accessible acceptance/rejection without preselected optional purposes or misleading design; allow granular settings and easy withdrawal. Verify withdrawal prevents future optional access and appropriately clears controlled storage.
4. Document third-party behaviour and actual limitations. A privacy-enhanced YouTube domain does not by itself prove no consent is needed. If consent blocks playback, explain how to enable it and provide a usable alternative.
5. Do not add a banner when the documented inventory genuinely does not require consent; do not exempt everything because there is no banner today. Record the assessment and revisit new features.

Prefer disabled session replay unless there is a specific justified need. If introduced, assess lawful basis/consent, vendor configuration and retention; mask/exclude inputs, chat, account/payment views and sensitive DOM before capture. Masking is not a replacement for required consent. Verify actual payloads, not just settings.

Self-host fonts where practical and appropriately licensed; verify network requests including CSS imports. This reduces one third-party dependency, not every privacy obligation.

## Children and public conversations

Do not automatically add an 18+ checkbox, collect birth dates, or equate the UK digital-consent age with a universal signup age. Assess likely child access, relevant lawful basis and the Children's Code; select proportionate age assurance or apply appropriate protective defaults. A self-declaration alone does not establish age or satisfy every obligation. Avoid unnecessary identity-document collection.

Assess Online Safety Act scope for each user-to-user feature. Review exemptions carefully: comments/replies related to publisher content may differ from a general live chat. Assess children's access and required risk assessments, moderation/reporting/complaints, notices and records where applicable. Do not assume a small site is exempt or conclude the entire site is regulated solely because comments exist.

## Marketing and commercial features

- Newsletter/marketing: distinguish requested service messages from marketing. Check PECR consent or a genuinely applicable exception, clear sender identity, opt-out at the required points, functioning unsubscribe, prompt suppression and proof of the signup basis. A consent record must not be fabricated from ordinary site use.
- Include a legitimate business contact/address where required by the applicable regime. US CAN-SPAM has a physical postal address requirement; do not mislabel that rule as a universal UK email rule. Assess recipient targeting/jurisdiction and relevant UK company/e-commerce disclosure duties. Never publish the creator's home address without an informed choice of lawful business-contact arrangements.
- Paid subscriptions/sales only when present: check applicable consumer law, current commencement of subscription-specific rules, total price/taxes, billing period, auto-renewal/trial conversion, cancellation, refunds/cooling-off, contract confirmation and business disclosures. Present material terms prominently at signup/payment; hiding them only in terms/footer is insufficient. Do not treat a free YouTube subscription as recurring billing.
- Check sponsorship/affiliate/ad transparency, media rights and business identity/contact disclosures for the actual business model. Assess accessibility obligations separately from claiming an automated WCAG check proves statutory compliance.

## DMCA: conditional US workflow

DMCA agent registration is not a blanket UK requirement. Assess US section 512 safe-harbour relevance to hosted user content and the operator before recommending registration. Registration alone does not confer protection or replace other conditions.

If relevant and requested: identify the service provider/legal names and alternative names, select the agent and authorised contact details, publish required matching information, guide the owner through the Copyright Office electronic registration and current fee, establish notice/counter-notice handling and other applicable policies, and record the three-year renewal/update obligation. The owner approves personal details, legal statements, payment and submission. Do not register, pay or publish contact details merely because a security audit was requested.

## Official sources to recheck

- ICO storage/access technologies and exceptions: https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guidance-on-the-use-of-storage-and-access-technologies/
- ICO email marketing: https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guide-to-pecr/electronic-and-telephone-marketing/electronic-mail-marketing/
- ICO Children's Code: https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/childrens-information/childrens-code-guidance-and-resources/age-appropriate-design-a-code-of-practice-for-online-services/
- ICO fee assessment: https://ico.org.uk/for-organisations/data-protection-fee/
- Ofcom online safety provider guidance: https://www.ofcom.org.uk/online-safety
- UK legislation, including exemptions/commencement: https://www.legislation.gov.uk/ukpga/2023/50/contents
- GOV.UK online/distance selling: https://www.gov.uk/online-and-distance-selling-for-businesses
- FTC CAN-SPAM: https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business
- US Copyright Office DMCA FAQ: https://copyright.gov/dmca-directory/faq.html

These links are research starting points, not frozen conclusions. Recheck UK GDPR, DPA 2018, PECR amendments and applicable consumer/online-safety rules against actual features and audience. Distinguish legal duties, regulator guidance and optional product preferences in findings.
