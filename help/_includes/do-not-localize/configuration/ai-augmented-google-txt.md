---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to add and update a Google TXT record on a subdomain in Journey Optimizer.

**Intents:**

* Add a Google TXT record to a subdomain by entering the verification code generated from Google Workspace in the Google txt record section of the subdomain.
* Have an added Google TXT record verified by Google by launching the verification step from Google Workspace.
* Update an existing Google TXT record of a subdomain with a new verification code.
* Verify an updated Google TXT record through Google Workspace.

**Glossary:**

* **TXT record:** A type of DNS record used to provide text information about a domain, that can be read by external sources.
* **Google TXT record:** A special Google site verification TXT record that Journey Optimizer allows you to add to your subdomain to make sure that it is verified, in order to ensure optimal deliverability and successful delivery of emails to Gmail addresses. *(product-specific)*

**Guardrails:**

* Adding a Google TXT record can only be performed once a subdomain has the Success status.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Google TXT record — variants: Google site verification TXT record, Google txt record

**FAQ:**

* **When can a Google TXT record be added to a subdomain?** Once the subdomain has the Success status.
* **Where is the Google TXT record entered?** Open the subdomain from the Channels > Email settings > Subdomains menu, then enter the verification code in the Google txt record section and select Save.
* **Where does the verification code come from?** The verification code is generated from Google Workspace.
* **Is the Google TXT record verified once it is added?** Once the TXT record is added, you need to have it verified by Google: navigate to Google Workspace, then launch the verification step.

**Related pages:**

* For more on subdomains' statuses: [Delegate a subdomain](/help/using/configuration/delegate-subdomain.md)

**Personas:**

* **admin:** Can enter the verification code generated from Google Workspace in the Google txt record section of a subdomain, then select Save. Can have the added TXT record verified by Google by launching the verification step from Google Workspace. Can update an existing Google TXT record by clearing the field, saving, reopening the subdomain and entering the new verification code. The page states that adding a Google TXT record can only be performed once a subdomain has the Success status. Where: "Add a Google TXT record".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Open the subdomain from the Channels > Email settings > Subdomains menu.

+++

<!-- ai-section-version: 1 | source-hash: 2c97cc2a -->
