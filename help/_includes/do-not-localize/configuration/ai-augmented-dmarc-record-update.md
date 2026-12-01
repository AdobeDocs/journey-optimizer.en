---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains why and when you set up a DMARC record for the subdomains you delegated to Adobe in Journey Optimizer, and which setup options apply to fully delegated subdomains and to subdomains set up with CNAME.

**Intents:**

* For sending subdomains fully delegated to Adobe, set up DMARC on the parent domain of the delegated subdomains in your hosting solution.
* For sending subdomains fully delegated to Adobe, set up DMARC on the delegated subdomains in the Journey Optimizer configuration user interface, with no extra work on your hosting solution.
* For sending subdomains set up with CNAME, set up DMARC on your subdomains or on the parent domain of your subdomains in your hosting solution, or on your delegated subdomains in the Journey Optimizer configuration user interface.
* For sending subdomains set up with CNAME, coordinate with your IT department so that they can perform the update for the additional entry that the CNAME setup requires in your hosting solution.
* Get answers to DMARC questions or support from your Adobe Deliverability Consultant or your Adobe representative.

**Glossary:**

* **Domain-based Message Authentication, Reporting, and Conformance (DMARC):** An email authentication method that allows domain owners to protect their domain from unauthorized use. By offering a clear policy to email providers and ISPs, it helps prevent malicious actors from sending emails claiming to be from your domain. Implementing DMARC reduces the risk of legitimate emails being marked as spam or rejected, and improves email deliverability.

**Guardrails:**

* Google and Yahoo! are both requiring a DMARC record for any domain you use to send email to them. This requirement applies starting February 1st, 2024.
* Failing to comply with this requirement from Gmail and Yahoo! is expected to result in emails landing in the spam folder or getting blocked.

**Terminology:**

* Canonical name: Domain-based Message Authentication, Reporting, and Conformance — Acronym: DMARC

**FAQ:**

* **When does the DMARC requirement from Google and Yahoo! apply?** Starting February 1st, 2024, for any domain you use to send email to them.
* **What happens if I do not comply with the DMARC requirement?** Failing to comply is expected to result in emails landing in the spam folder or getting blocked.
* **Where can I set up DMARC when my sending subdomains are fully delegated to Adobe?** On the parent domain of your delegated subdomains in your hosting solution, or on your delegated subdomains in the Journey Optimizer configuration user interface. The second option requires no extra work on your hosting solution.
* **Where can I set up DMARC when my sending subdomains are set up with CNAME?** On your subdomains or on the parent domain of your subdomains in your hosting solution, or on your delegated subdomains in the Journey Optimizer configuration user interface.
* **Does the CNAME setup require an additional entry in my hosting solution?** Yes. The CNAME setup also requires some additional entry in your hosting solution, so make sure you coordinate with your IT department so that they can perform the update.
* **Who can I contact with DMARC questions?** Your Adobe Deliverability Consultant or your Adobe representative.

**Best practices:**

* Adobe strongly recommends that you make sure you have a DMARC record set up for all the subdomains that you have delegated to Adobe in Journey Optimizer.

**Related pages:**

* For sending subdomains fully delegated to Adobe: fully delegated (configuration/delegate-subdomain.md)
* For sending subdomains set up with CNAME: CNAME (configuration/delegate-subdomain.md)
* To set up DMARC on delegated subdomains in the Journey Optimizer configuration user interface: DMARC record (configuration/dmarc-record.md)
* For the update your IT department performs in your hosting solution with a CNAME setup: DMARC record (configuration/dmarc-record.md)

**Personas:**

* **admin:** Can set up DMARC for fully delegated sending subdomains on their parent domain in the hosting solution. Can set up DMARC on fully delegated subdomains in the Journey Optimizer configuration user interface, with no extra work on the hosting solution. Can set up DMARC for subdomains set up with CNAME on the subdomains or their parent domain in the hosting solution. Can set up DMARC on subdomains set up with CNAME in the Journey Optimizer configuration user interface. Can coordinate with the IT department for the additional entry that the CNAME setup requires in the hosting solution. The page states that Google and Yahoo! are both requiring a DMARC record for any domain used to send email to them, starting February 1st, 2024. Where: "Intents".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Make sure that you have a DMARC record set up for all the subdomains that you have delegated to Adobe in Journey Optimizer.

+++

<!-- ai-section-version: 1 | source-hash: 8760f434 -->
