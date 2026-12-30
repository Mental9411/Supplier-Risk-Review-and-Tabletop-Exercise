# Supplier-related personal data incident plan

**Organisation:** fictional Ghatpath Coach Lines  
**Scenario:** supplier-related exposure of passenger names and phone numbers  
**Version date:** 28 December 2026  
**Exercise document — legal review required before operational use.**

## Activation and command
Any employee or supplier who suspects exposure contacts the 24×7 incident channel. The Security Lead opens an incident record and immediately notifies the Incident Manager. The Incident Manager declares severity, appoints a scribe and convenes Security, IT Operations, Legal/Privacy, Procurement, Customer Care and Communications. One incident commander owns decisions; one spokesperson communicates externally.

## First hour
**0–15 minutes**
- Log discovery time, reporter/source, affected supplier, systems, data types, known scope and confidence. Preserve original messages, email headers, logs and supplier communications. Synchronise timestamps.
- Ask supplier to preserve relevant logs, exports, access records and backups; prohibit deletion or alteration of evidence.
- Notify executive incident owner, Legal/Privacy and Security. Open a decision log.

**15–30 minutes**
- Validate whether the sample is authentic without redistributing it. Determine data categories, approximate people/records, date range, access path and whether exposure is ongoing.
- Contain proportionately: suspend risky export/API credentials or restrict supplier access where safe; maintain ticketing/payment continuity through approved fallback. Do not destroy evidence.
- Request supplier incident commander, timeline, affected systems, containment status and next update time.

**30–60 minutes**
- Legal/Privacy determines applicable statutory and contractual notifications and deadlines, including whether the event meets CERT-In reportable incident criteria. CERT-In Directions dated 28 April 2022 require covered entities to report specified cyber incidents within six hours of noticing or being informed; CERT-In FAQ says available information may be submitted first and supplemented later.
- Under the DPDP Act/Rules, verify commencement dates for the relevant provisions on the incident date. The 2025 Rules are phased: Rules 1, 2 and 17–21 commenced on publication; Rule 4 after one year; Rules 3, 5–16, 22–23 after 18 months. Do not assume every substantive breach-notification provision is already in force on 28 December 2026. Legal counsel must map the actual effective provisions and any other applicable law.
- Prepare, but do not send until approved, a holding statement and passenger communication.

## First day
- Establish a verified incident timeline and scope; identify affected passengers and the source data; assess misuse risk.
- Decide customer communication based on verified facts, applicable law, and risk to individuals. Use plain language: what happened, what information may be involved, what Ghatpath is doing, protective steps, contact channel and next update. Avoid claiming “no impact” before evidence supports it.
- Consider law-enforcement, regulator, insurer and CERT-In engagement as advised by Legal. Maintain a record of decisions and notification rationale.
- Require supplier written incident report, root-cause analysis, containment evidence, remediation plan and independent validation.
- Monitor for misuse reports, reset exposed credentials, review API keys and access logs, and preserve evidence under legal hold.

## Passenger holding message (draft; approve before use)
“We are investigating a potential security incident involving information handled by one of our service providers. We are working with the provider and relevant specialists to establish what information was involved and whether any passenger information was accessed. We have taken steps to protect our systems and will contact affected passengers directly if our investigation confirms that their information is involved. For assistance, contact [verified support channel]. We will provide an update by [date/time].”

## Decision rights
| Decision | Accountable role | Consulted roles |
|---|---|---|
| Declare incident / severity | Incident Manager | Security, IT, Legal |
| Containment affecting service | Incident Manager | Security, IT Operations, Business owner |
| Evidence preservation | Security Lead | Supplier, Legal |
| Statutory reporting assessment/submission | Legal/Privacy Lead | Security, Incident Manager |
| Passenger notification | Executive Incident Owner | Legal, Customer Care, Communications |
| Media statement | Designated spokesperson | Executive owner, Legal |

## Legal and regulatory references (checked 28 December 2026)
1. CERT-In Directions No. 20(3)/2022-CERT-In, 28 April 2022: specified cyber incidents must be reported within six hours. Official PDF: https://www.cert-in.org.in/PDF/CERT-In_Directions_70B_28.04.2022.pdf
2. CERT-In FAQ, May 2022, Q30–31: report within six hours; information available at the time may be submitted and supplemented later; third-party-hosted data incidents are within scope. https://www.cert-in.org.in/PDF/FAQs_on_CyberSecurityDirections_May2022.pdf
3. Digital Personal Data Protection Rules, 2025, G.S.R. 846(E), Gazette notification dated 13 November 2025: phased commencement as described above. Official Gazette copy hosted by MeitY: https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf
4. DPDP Act commencement notification, G.S.R. 843(E), 13 November 2025: provisions are brought into force in phases. Official eGazette: https://egazette.gov.in/WriteReadData/2025/267647.pdf

**Legal caution:** This is a training plan, not a legal opinion. The DPDP Act's main substantive obligations are subject to phased commencement; on 28 December 2026, the 18-month tranche from 13 November 2025 is not yet fully commenced. Check the latest Gazette notifications and counsel's advice at the time of an actual incident. CERT-In applicability and any other sectoral/contractual duties must be assessed separately.
