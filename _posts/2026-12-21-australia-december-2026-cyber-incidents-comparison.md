---
layout: post
title: "Australia December 2026 cyber incidents — breach comparison table"
date: 2026-12-23
permalink: /2026-12-21/australia-december-2026-cyber-incidents-comparison
description: "Thirty-two Australian cyber incidents in December 2026, compared: what happened, the disclosed entry vector, impact, and how to prevent recurrence. Derived from the 21 December source report; attacker-claim figures labelled alleged, undisclosed vectors left as Unknown."
tags:
  - cybersecurity
  - Australia
  - data-breach
  - comparison
status: published
source: "2026-12-21-australia-december-2026-cyber-incidents-report"
---

# Cyber breaches — December 2026 (32 incidents)

<style>
/* Right-align table text: overrides the Architect theme's td { text-align: center }. */
.post-content table th,
.post-content table td {
  text-align: right;
}
</style>

December was a bad month. Woolworths, Australia Post, Bunnings, hospitals, a bank, a university, NAB — 32 incidents in total, and most of them still being explained weeks later.

The table below lines them up. For each one: what happened, how access happened if anyone actually said, and what was exposed. Where a victim never disclosed the entry vector, it stays Unknown. Attacker claims are marked as attacker claims. No guessing to fill the gaps.

**C** means the victim, a regulator, or ASX confirmed it. **A** is an attacker claim only. **U** means no primary notice turned up. The **Why** column only states a vector someone disclosed. Unknown means they didn't — I haven't inferred one from a leak site or from similar incidents. **When** is the access, detection, or disclosure date that was actually published, and says which one it is.

| # | Organisation | When | What the attack is | Impacts |
| ---: | ---: | ---: | ---: | ---: |
| **1** | Woolworths Group (BIG W, Milkrun, Everyday Rewards) | 4 Dec 2026 (second activity 8 Dec) | C — Unauthorised database access; second unauthorised activity 8 Dec | ~14m customers: name, DOB, address, email. No card/bank/password data. Online shopping and Everyday Rewards shut down; stores stayed open. Unclear if 2nd event was fresh intrusion or fallout from 1st; ASD/NO-CS/ACSC engaged, OAIC notified |
| **2** | Australia Post | Discovered 4 Dec 2026; announced 8 Dec | C — Unauthorised access / data breach | ~5m customers (name, address, email, phone, delivery notes) and ~335k staff incl. salary and superannuation. No banking/card/ID docs |
| **3** | Bunnings (Wesfarmers) | Identified 9 Dec 2026; notice 10 Dec | C — System vulnerability exploited | ~70k customers/suppliers: name, email, phone, address, orders. No passwords, DOB, cards or transactions |
| **4** | Regional Australia Bank | Identified 9 Dec 2026 | C — Cyber security incident / unauthorised access | Possibly contact details, account info and historical transactions. Core banking/app not compromised; no card/PIN/password evidence |
| **5** | Federal Attorney-General's Dept (FDR Register) | Announced 10 Dec 2026; access date unknown | C — Unauthorised access | ~2,500 practitioners: name, gender (incl. pseudonyms), email, phone, home address, DOB. Register offline 11 Dec for patching, still offline at 16 Dec update. Safety risk for family-violence histories. No client/financial data |
| **6** | Monash IVF Group | Identified 1-2 Dec 2026 | C — Social engineering + website vulnerability | Health/treatment info, contact, DOB, Medicare numbers, bank/financial details for some individuals. Alleged: 18,395 client IDs, 2,076 donor records (A, unconfirmed) |
| **7** | Cabrini Health | Announced 3 Dec 2026; access date unknown | C — Single administrative staff account compromise | Admin/business info and some admin patient-health-management info. Core patient records, clinical systems and cards not accessed. Alleged >178,500 visit logs (A, contradicted) |
| **8** | Estia Health | Announced 9 Dec 2026; access date unknown | C — External unauthorised access, contained | Extent still being established at reporting time; contained, care continued normally, ACSC/OAIC notified. Alleged ~15,000 sensitive files (A only) |
| **9** | Regis Healthcare | 1 Dec 2026 | C — Unauthorised access (ransomware A only) | Limited employee, resident and visitor data. No clinical, ID, government-ID or financial data in initial investigation; care/operations unaffected, ACSC/OAIC/law enforcement notified. Ransomware not confirmed by Regis |
| **10** | Albury Wodonga Health | Detected 1 Dec 2026; disclosed 3 Dec | C — Staff data breach (patient volume A) | Staff names, addresses, provider numbers. Patient compromise not confirmed (pathology-invoicing material under investigation); ACSC/OVIC/Health Complaints Commissioner notified, no care disruption. Alleged 162,755 pathology entries (A) |
| **11** | Latrobe Community Health | First statement 10 Dec 2026; detection date unknown | C — External unauthorised access | Data of some clients/workers published; no bank details in published data at that stage; ACSC/OAIC/Health Complaints Commissioner/OVIC notified, no care disruption |
| **12** | ForHealth Group | Aware 8 Dec 2026 | C — Single internal-account access | Some personal info incl. health information. No card/bank evidence |
| **13** | 4Cyte Pathology | Reported 9 Dec 2026 | C — Single-device compromise | Limited staff records may be affected; no evidence patient pathology results accessed. Alleged ~11,504 lab rows (A) |
| **14** | PetSure | Identified/contained 2 Dec 2026 | C — Cloud storage behind Customer Service Portal compromised | Small number of customers; very small proportion of vet claim documents; portal restored and customers contacted by 5 Dec, claims processed normally |
| **15** | Megaport / Latitude.sh | API offline 7 Dec 2026; disclosed 9 Dec (compromise start unknown) | C — Compute environment compromise | 20 physical servers accessed, 5 confirmed compromised; ~13,000 of 16,000+ customer servers reviewed; back-office DB appears accessed; API/dashboard/CLI/Terraform/VM access suspended (~0.3% Compute revenue), bare-metal servers stayed up; ACSC notified, credential/SSH-key rotation advised |
| **16** | McPherson's | Detected 9 Dec 2026 | C — IT system unauthorised access (availability) | Contained by morning of 10 Dec, restoration in progress; orders from 9 Dec could not be fulfilled. No personal-data impact disclosed; financial impact undetermined |
| **17** | 4WD Supacentre / Adventure Kings | Activity 30 Nov-9 Dec 2026; detected 7 Dec | C — E-commerce + internal IT intrusion | Names, addresses, phone, orders, gift cards; possible payment-card details at checkout in first window; old platform shut down and replaced, OAIC notified |
| **18** | Dan Murphy's (My Dan's) | Identified 2 Dec 2026 | C — Membership platform unauthorised access | <0.5% of members (<20k): name, email, phone, DOB. No payment/password data |
| **19** | Maytronics Australia | Notice 4 Dec 2026; access date unknown | C — Customer-facing system access/exfiltration | Name, email, phone, address, product/serial, purchase dates, Wi-Fi SSID (not Wi-Fi passwords); salted/hashed passwords. No card/bank data. Secondary '24 Nov' access date unverified. |
| **20** | James Cook University | Detected 24 Nov 2026 | C — Automated database queries, AI-agent pattern | Singapore students: names, contact/residential addresses, passport, ID-card and foreign ID numbers. No evidence of download |
| **21** | Crown Resorts | Update 3 Dec 2026; access date unknown | C — Third-party provider compromise (unnamed) | Customer Rewards registration / card-reprint info, globally. ~10,000 records (secondary only); AFP/ACSC notified; ID-document replacement cost, 12 months identity-theft protection and IDCARE offered |
| **22** | Boost Juice / Retail Zoo (Vibe Rewards) | Disclosed 10 Dec 2026; access date unknown | C — Third-party loyalty-provider compromise (unnamed) | ~15,000 Vibe members: name, DOB, gender, mobile, email, postcode. No passwords/financial data |
| **23** | TFE Hotels | Access 7 Dec 2026 | C — Third-party guest-experience platform access (unnamed) | Former Adina/Hannah St guests: name, contact, stay dates, booking references. No card/bank/ID. Internal systems unaffected |
| **24** | JB Hi-Fi Commercial / Education Portal | Reported 10 Dec 2026 (U) | U — Reported third-party hosting-provider activity | Reported: names, email, delivery addresses, phone, PayPal-linked emails. Count and dates unverified; no primary notice found |
| **25** | Village Roadshow Theme Parks | Access 22 Nov 2026 | C — Third-party ticketing provider accesso compromise | Ticket-purchase records: name, email, phone, sometimes gender, DOB, address, ticket barcodes. No payment/banking evidence; OAIC to be notified, compromised pass barcodes to be replaced |
| **26** | SEA LIFE Melbourne Aquarium | Operator reportedly knew 14 Nov 2026 (U) | U — Reported third-party booking-provider breach | Reported annual-pass holders: names, DOB, addresses, phones, emails, pass barcodes. No payment/passwords stated |
| **27** | Scanlan Theodore | 30 Oct 2026 | C — Supplier breach via Triple Whale (US analytics/marketing) | Customer records of AU (and US) online stores copied; est. ~44% of AU online-store records; provider could not identify affected customers; alerted 4 Nov, copying confirmed ~9 days later, customers notified 7 Dec (~5 weeks from breach) |
| **28** | DoorDash | Discovered Nov 2026; secondary window 22 Oct-25 Nov | C — International breach using AI/automated tools | AU/NZ/US/Canada users: names, email, phone, delivery addresses. No bank/card/password info; phishing warning issued, AU call centre 1800 840 316 |
| **29** | DECIEM / The Ordinary | Supplier breach 24 Nov 2026 (U); disclosed 10 Dec | U — Reported review-platform supplier Bazaarvoice breach | Reported: names, emails, order IDs/values, city/state, IP. No passwords/payment/ID per summaries |
| **30** | Mind Australia | Access confirmed 14 Dec 2026; claims 7 Dec | C — Unauthorised access confirmed; extent unverified | Services operating normally. Alleged only: Client Contact IDs, NDIS IDs, clinical files, payroll (A, not confirmed by Mind) |
| **31** | Queensland Dept of Justice | 9 Dec 2026 | C — Phishing / social engineering via Microsoft Teams | 7 staff targeted; >11,000 documents accessed (11,200 in ABC reporting) incl. Beenleigh Magistrates Court records (2022/2025/2026) and liquor/gaming material; affected device isolated. No evidence HR/payroll, BDM, Blue Card or other named databases compromised |
| **32** | NAB | ~4:45pm AEDT 9 Dec 2026 | C — DDoS availability attack (NOT a data breach) | Internet/app banking overwhelmed ~4:45pm AEDT 9 Dec, resolved same day. No evidence accounts or data compromised |

## Cross-cutting patterns

1. One account, one device. Cabrini, ForHealth, 4Cyte, QLD DoJ — all of the confirmed entries that were actually explained came down to a single compromised login. Fixing identity beats adding another firewall rule.
2. People, not exploits. Monash IVF fell to social engineering plus a web vulnerability. QLD DoJ fell to someone pretending to be IT on Teams. Voice and impersonation still work.
3. The breach was often someone else's system. Ticketing (accesso), loyalty, reviews (Bazaarvoice), analytics (Triple Whale), cloud storage (PetSure), bare-metal hosting (Latitude.sh). Several victims couldn't name the provider in their own notices. That is a disclosure failure on top of a security failure.
4. Leak-site numbers are inflated. 2027 Dataleaks' figures ran well ahead of what victims confirmed, every time. Cabrini, Regis and 4Cyte scoped tightly and contradicted the claims. Estia, Latrobe and Mind stayed vague, and the actor filled the gap.
5. AI shows up twice, as tooling. JCU (automated database queries) and DoorDash (AI/automated tools). The rest is credentials, phishing, unpatched vulnerabilities, single accounts. Old techniques.
6. Disclosure speed varied a lot. Australia Post announced after containing. Woolworths disclosed twice in four days. Scanlan Theodore took about five weeks, from 30 Oct to 7 Dec, because the breach was in a supplier.
7. Card data mostly survived. The only confirmed possible card exposure is 4WD Supacentre, in the first window. The real harm was personal data — health records, passport and ID numbers, court files.


## Lessons learned

- One staff or admin account was enough, again and again. Assume any single account will eventually be phished or talked into something.
- The attacker usually publishes first. If scoping takes two weeks, the leak site becomes the story. Say what is confirmed, what isn't, and move on.
- Your customers' data sits in loyalty, ticketing, review, analytics and cloud-storage providers you don't control. Their controls are weaker than yours, or you don't know what they are.
- Health data needs its own walls. In every healthcare case here, clinical, IVF or government ID data was reachable from an admin login. That is not protected, whatever the policy says.
- NAB had an outage, not a breach. Zero data lost, customers locked out anyway. Say which one it is. Mixing them up confuses everyone, including the regulator.
- The FDR Register was small — 2,500 practitioners — and still dangerous. Home addresses and dates of birth for people working with family-violence cases. Small system, real safety risk.


## Prevention — what to do now

**Identity first**
- Phishing-resistant MFA (passkeys / FIDO2) for all staff, admins and privileged accounts; no SMS/voice codes for anything sensitive.
- No shared/admin accounts; least-privilege, just-in-time elevation; session/screen-share controls and a hard rule: IT never asks for passwords or screen share by inbound call/Teams.
- Test the credential-revocation playbook, don't just write it. QLD DoJ and Cabrini got contained because someone acted immediately.

**Third-party / supply chain**
- Contractual security schedules (MFA, encryption, logging, breach-notification SLA in hours, not weeks) for every processor holding PII; name the provider in public notices.
- Inventory *where customer data actually lives* — loyalty, ticketing, review, analytics, cloud storage — and require sub-processor disclosure.
- Prefer processors that can identify affected records; "44% of records, we can't say whose" (Triple Whale) is an unacceptable outcome to design for.

**Data minimisation and segmentation**
- Don't collect or retain DOB, residential address, government IDs, health data in systems reachable from general/admin accounts. Tokenise/encrypt sensitive fields; separate clinical/IVF/court-record stores with their own access control and audit.
- Restrict public registers: minimise fields, rate-limit and monitor automated querying (JCU pattern), log and alert on bulk reads.

**Web / platform hygiene**
- Patch and WAF for e-commerce and membership portals (Bunnings vulnerability, Dan Murphy's, 4WD Supacentre, Maytronics hashed passwords — force reset and rotate salts on any credential exposure).
- Checkout/payment data: tokenise via a PCI-scoped gateway so the storefront never sees card numbers.

**Detection and response**
- Log everything and alert on bulk reads and unusual automated queries. Rehearse the case where the actor publishes before you have finished scoping.
- Have disclosure templates ready for ACSC, OAIC and customers before you need them. State confirmed, alleged and unknown separately, and don't repeat attacker figures without labelling them.
- DDoS resilience (anycast scrubbing, rate limiting) kept separate from breach incident plans; communicate outage vs breach explicitly.

**People**
- Social-engineering drills on impersonation (IT support, supplier, executive) — Monash IVF and QLD DoJ both confirm this is the working vector.
- Staff reporting channel with no blame; detection in several cases came from the affected organisation noticing early (Regis "almost immediately").

## References
Numbered to match the table rows. URLs reproduced verbatim from 2026-12-21-australia-december-2026-cyber-incidents-report; no URLs added that were not in the source report or the 2026-12-23 research update below.

- **1. Woolworths Group** — https://www.woolworthsgroup.com.au/au/en/our-newsroom/media-releases/latest-news/2026/woolworths-group-cyber-incident-update.html · https://www.abc.net.au/news/2026-12-08/woolworths-shuts-down-website-over-cyber-incident/107475488 · https://www.abc.net.au/news/2026-12-04/woolworths-database-hacked-cyber-criminals/107463078
- **2. Australia Post** — https://www.sbs.com.au/news/article/australia-post-cyber-attack-data-breach-what-to-know/z1y3j1qj8 · https://www.abc.net.au/news/2026-12-09/government-investigating-australia-post-reporting-cyber-attack/107478526
- **3. Bunnings (Wesfarmers)** — https://www.bunnings.com.au/media-centre/media-releases/2026/notice-regarding-bunnings-data-breach · https://www.bunnings.com.au/help-centre/bunnings-cyber-security-incident
- **4. Regional Australia Bank** — https://www.netimes.com.au/2026/12/11/regional-australia-bank-the-latest-to-be-targeted-in-wave-of-cyber-security-incidents/ · https://www.threatintel.co.nz/regional-australia-bank-investigating-cyber-security-incident-and-potential-data-breach/
- **5. Federal Attorney-General's Department (FDR Register)** — https://www.ag.gov.au/about-us/publications/family-dispute-resolution-register-cyber-security-incident-statement · https://www.abc.net.au/news/2026-12-11/australian-attorney-general-department-hit-by-cyber-attack/107489054
- **6. Monash IVF Group** — https://announcements.asx.com.au/asxpdf/20261204/pdf/077g9l9j6v30cd.pdf · https://www.abc.net.au/news/2026-12-10/monash-ivf-hacker-threatens-data-release/107484078
- **7. Cabrini Health** — https://www.cabrini.com.au/update-on-cyber-security-incident/ · https://www.cyberdaily.au/security/14599-exclusive-cabrini-health-investigating-cyber-incident-following-2027-dataleaks-hack-claims
- **8. Estia Health** — https://www.cyberdaily.au/security/14553-exclusive-estia-health-regis-healthcare-investigating-data-breaches-as-cyber-extortionist-lists-8-aussie-healthcare-providers · https://www.afr.com/markets/private-markets/aged-care-giants-estia-regis-hit-by-cyberattacks-20261209-p61l6d
- **9. Regis Healthcare** — https://www.regis.com.au/newsroom-important-message-about-a-cyber-security-incident-affecting-regis-healthcare/ · https://www.cyberdaily.au/security/14553-exclusive-estia-health-regis-healthcare-investigating-data-breaches-as-cyber-extortionist-lists-8-aussie-healthcare-providers
- **10. Albury Wodonga Health** — https://www.awh.org.au/news/cyber-security-incident-at-albury-wodonga-health/ · https://www.bordermail.com.au/story/9409290/albury-wodonga-health-confirms-staff-data-breach-in-cyber-attack/
- **11. Latrobe Community Health Service** — https://www.lchs.com.au/updates/ · https://www.ransomware.live/id/TGF0cm9iZSBDb21tdW5pdHkgSGVhbHRoIFNlcnZpY2VAMjAyNyBEYXRhbGVha3M
- **12. ForHealth Group** — https://www.forhealth.com.au/notification-of-cyber-incident/ · https://www.cyberdaily.au/security/14590-exclusive-aussie-healthcare-provider-forhealth-discloses-cyber-security-incident
- **13. 4Cyte Pathology** — https://www.cyberdaily.au/security/14556-exclusive-4cyte-pathology-investigating-data-breach-hacker-claims-lab-data-exposed
- **14. PetSure** — https://www.insurancenews.com.au/corporate/hackers-target-pet-sure-customer-portal
- **15. Megaport / Latitude.sh** — https://www.arnnet.com.au/article/4258197/megaports-latitude-sh-suffers-security-breach.html · https://aviatrix.ai/threat-research-center/bare-metal-host-latitudesh-breach-led-to-customer-server-hacks/
- **16. McPherson's** — https://www.listcorp.com/asx/mcp/mcphersons-limited/news/cyber-security-incident-3450131.html
- **17. 4WD Supacentre / Adventure Kings** — https://www.4wdsupacentre.com.au/pages/announcements · https://www.abc.net.au/news/2026-12-10/4wd-supacentre-website-hacked-exposing-customer-payment-details/107483570
- **18. Dan Murphy's** — https://www.abc.net.au/news/2026-12-03/dan-murphys-my-dans-customer-information-data-breach/107459406
- **19. Maytronics Australia** — https://www.maytronics.com.au/public-notice-dec-2026/
- **20. James Cook University** — https://www.straitstimes.com/singapore/personal-data-exposed-in-cyberattack-on-james-cook-universitys-singapore-australia-systems
- **21. Crown Resorts** — https://www.crownresorts.com.au/media-centre/announcements/security-incident-update
- **22. Boost Juice / Retail Zoo** — https://www.abc.net.au/news/2026-12-11/cyberhacks-data-breach-briefing-bunnings-woolworths/107488198 · https://tickernews.co/boost-juice-rewards-program-hacked-15000-members-affected/
- **23. TFE Hotels** — https://travelweekly.com.au/tfe-hotels-confirms-data-breach-with-hannah-st-hotel-and-adina-guests-among-those-notified/
- **24. JB Hi-Fi Commercial / Education Portal** — https://www.biz365.com.au/australian-cyber-incidents-december-2026
- **25. Village Roadshow Theme Parks** — https://www.ausleisure.com.au/news/village-roadshow-theme-parks-confirms-customer-data-exposure-in-accesso-cyber-security-incident
- **26. SEA LIFE Melbourne Aquarium** — https://ironsights.com.au/resources/insights/supplier-breach-whose-breach-is-it · https://forefrontit.com.au/australian-data-breach-tracker/
- **27. Scanlan Theodore** — https://7news.com.au/news/cyber-attack/australian-fashion-brands-hello-molly-scanlan-theodore-in-international-data-breach-after-us-tech-provider-hacked-c-23311800
- **28. DoorDash** — https://help.doordash.com/en-au/consumers/article/november-2026-security-incident
- **29. DECIEM / The Ordinary** — https://assured.au/insights/australian-breach-tracker/ · https://forefrontit.com.au/australian-data-breach-tracker/
- **30. Mind Australia** — https://www.cyberdaily.au/security/14565-mind-australia-confirms-cyber-investigation-underway-in-wake-of-ransomware-claims
- **31. Queensland Department of Justice** — https://www.justice.qld.gov.au/about-us/privacy/cyber-security-incident · https://www.abc.net.au/news/2026-12-11/qld-department-of-justice-cyber-attack/107487414
- **32. NAB** — https://www.nab.com.au/news/nab-updates/service-disruption-update · https://www.abc.net.au/news/2026-12-09/nab-online-banking-down-with-company-racing-to-restore-services/107481196

Additional reference
- Bunnings: https://www.bunnings.com.au/media-centre/media-releases/2026/notice-regarding-bunnings-data-breach
- Scanlan: https://www.scanlantheodore.com/au/customer-statement
- TFE: https://www.tfehotels.com/en/important-notice/
- QLD Justice: https://www.justice.qld.gov.au/about-us/privacy/cyber-security-incident
- DoorDash: https://help.doordash.com/en-au/consumers/article/november-2026-security-incident
- FDR: https://www.ag.gov.au/about-us/publications/family-dispute-resolution-register-cyber-security-incident-statement
- Australia Post: https://auspost.com.au/disruptions-and-updates/domestic-service-updates/cyber-security-incident
- Woolworths / Delta Tango: https://deltatangoadvisory.com/insights/2026/12/two-cents-a-head-woolworths-breach-evolving-threat-actors
- Village / accesso: https://www.ausleisure.com.au/news/village-roadshow-theme-parks-confirms-customer-data-exposure-in-accesso-cyber-security-incident

