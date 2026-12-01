---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains why to set up email sending subdomains in Adobe Journey Optimizer and compares the three configuration methods: full delegation, the CNAME method and the custom delegation method.

**Intents:**

* Understand why creating a subdomain for email journeys and campaigns helps isolate types of traffic, such as marketing versus corporate, into specific IP pools and with specific domains.
* Understand how separate subdomains help preserve the reputation of your domain and other subdomains.
* Choose between full delegation, the CNAME method and the custom delegation method for a subdomain.
* Compare how each configuration method works, who is responsible for maintaining DNS, and the level of effort of each method.
* Find where to fully delegate a subdomain to Adobe, set up a subdomain with CNAMEs, set up a custom subdomain, or migrate from CNAME to custom delegation.

**Glossary:**

* **Subdomain:** A division of your domain that can be used to isolate your brands, or various types of traffic, for example transactional messages and marketing communications.
* **Subdomain configuration:** Configuring a subsection of your domain (technically a "DNS zone") for use with Adobe Journey Optimizer. *(product-specific)*
* **Full delegation:** A method where you fully delegate your subdomains to Adobe directly from the product interface. Adobe controls and maintains all aspects of DNS that are required for delivering, rendering and tracking, and is fully responsible for managing the subdomain and all the DNS records. *(product-specific)*
* **CNAME method:** A method where you create a subdomain and use CNAMEs to point to Adobe-specific records. *(product-specific)*
* **Custom delegation method:** A method that enables you to fully own controlling and maintaining all aspects of DNS that are required for delivering, rendering and tracking messages, with full control over the certificates which are generated as part of this process. You have full responsibility for maintaining DNS. *(product-specific)*

**Guardrails:**

* You cannot use the same sending domain to send out messages from Adobe Journey Optimizer and from another product, such as Adobe Campaign or Adobe Marketo Engage.
* Adobe will not be able to assist in changing, maintaining or managing DNS for a subdomain configured through the CNAME method.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Full delegation — variants: full subdomain delegation, fully delegate a subdomain to Adobe
* Canonical name: CNAME method — variants: CNAME subdomain setup, set up a subdomain with CNAMEs
* Canonical name: Custom delegation method — variants: custom delegation, use a custom subdomain

**FAQ:**

* **Why set up subdomains?** A subdomain can isolate your brands or types of traffic, such as transactional messages and marketing communications, which helps preserve the reputation of your domain and other subdomains.
* **What happens if a shared domain gets blocked?** If you share a domain and it gets blocked or added to the deny list, it could impact your corporate mail delivery. Reputation issues or blocks on a domain specific to your email marketing communications will impact just that flow of email.
* **Can using the main domain as the 'From' address for multiple mail streams cause problems?** Yes. It could break email authentication, causing your messages to be blocked or placed in the spam folder.
* **Which configuration method has the lowest level of effort?** Full delegation has a Low level of effort, the CNAME method has a High level of effort, and the custom delegation method has a Very high level of effort.
* **What does the custom delegation method require beyond the DNS records?** You upload the SSL Certificate obtained from the Certificate Authority and complete the Feedback Loop steps by verifying domain ownership and reporting email address.
* **Who can help with questions about subdomain configuration methods?** Reach out to Adobe, or contact Customer Care to request Deliverability consulting.

**Examples:**

* For the "mybrand.com" domain, used to send both transactional and marketing communications, you can set up an "info.mybrand.com" subdomain for transactional communications (purchase confirmation, password reset) and a "marketing.mybrand.com" subdomain for prospecting emailings. If the "marketing.mybrand.com" subdomain ended up being added to the block list by Internet Service Providers due to bad deliverability, this would prevent the whole "mybrand.com" domain and the "info.mybrand.com" subdomain from being added to the block list.
* Externally-facing components, such as links and web pages to be tracked or mirror pages, include URLs which can be seen by the recipients of the emails. Subdomains can be set up so that these URLs do not indicate the underlying technical solution or hosting provider.

**Best practices:**

* The full subdomain delegation is the preferred method (recommended).
* The CNAME method is recommended if your organization's policies restrict the full subdomain delegation method.

**Related pages:**

* To delegate subdomains directly from the interface: delegate your subdomains (configuration/delegate-subdomain.md)
* To fully delegate a subdomain to Adobe: Delegate a subdomain, section "Set up a subdomain in Journey Optimizer" (configuration/delegate-subdomain.md)
* To create a subdomain using CNAMEs to point to Adobe-specific records: Delegate a subdomain, section "Set up a subdomain with CNAMEs" (configuration/delegate-subdomain.md)
* To use the custom delegation method: set up a custom subdomain (configuration/delegate-custom-subdomain.md)
* When your subdomain currently uses CNAME: migrate from CNAME to custom delegation (configuration/custom-subdomain-migration.md)
* To enhance email security and deliverability for your subdomains: set up DMARC records (configuration/dmarc-record.md)
* To ensure the successful delivery of emails to Gmail addresses: add Google TXT records (configuration/google-txt.md)
* To access the PTR records generated for your subdomains: access the PTR records (configuration/ptr-records.md)
* To group IP addresses and manage subdomain reputation: create IP pools (configuration/ip-pools.md)
* To configure subdomains for landing pages: landing pages (landing-pages/lp-subdomains.md)
* To configure subdomains for web experiences: web experiences (web/web-delegated-subdomains.md)
* To configure subdomains for mobile: mobile (mobile/mobile-subdomains.md)
* To get started with deliverability: deliverability (reports/deliverability.md)
* To manage the suppression list: manage the suppression list (configuration/manage-suppression-list.md)

**Personas:**

* **admin:** Can choose between full delegation, the CNAME method and the custom delegation method to configure a subdomain for use with Adobe Journey Optimizer. Can compare in the comparison table how each method works, the responsibility for maintaining DNS and the level of effort. The page states that you cannot use the same sending domain to send out messages from Adobe Journey Optimizer and from another product. Where: "Compare the configuration methods".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Fully delegate your subdomain to Adobe directly from the product interface, which is the preferred method.

+++

<!-- ai-section-version: 1 | source-hash: f659d515 -->
