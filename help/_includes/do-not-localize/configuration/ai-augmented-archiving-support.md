---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to configure BCC email in the channel configuration so that copies of outbound emails sent by Journey Optimizer go to a dedicated BCC address, and how to query BCC data.

**Intents:**

* Enable the BCC email option by entering an email address in the dedicated field of the channel configuration.
* Edit the AJO Secondary Recipient Feedback Event Schema so that originalRecipientAddress is set as Identity and Primary identity with a namespace.
* Access the AJO Secondary Recipient Feedback Event Dataset in Data management > Datasets > Browse.
* Run queries against BCC data with the Query Editor, from Data management > Queries > Create query.
* Reconcile a BCC copy with the corresponding sent email using the `x-message-profile-id` header.

**Glossary:**

* **BCC email** *(product-specific)*: An optional feature that sends a blind carbon copy (BCC) of an email sent by Journey Optimizer to a dedicated BCC address, to retain copies for compliance and/or archival purposes. The BCC address is not visible to other recipients of the message.
* **AJO Secondary Recipient Feedback Event Dataset** *(product-specific)*: A system dataset that stores information on BCC. Its fields are in the Adobe Journey Optimizer Schema Reference, currently listed there as AJO Email BCC Feedback Event Schema.
* **`x-message-profile-id`** *(product-specific)*: A header contained in every email message. Its value is different for each profile and is unique to each sent email and to its corresponding BCC email copy. It is also stored in the AJO Message Feedback Event Dataset (sent emails) and the AJO Secondary Recipient Feedback Event Dataset (BCC copies).
* **Journey version ID**: The ID displayed at the end of the URL in your web browser when you select a journey version from the Journey management > Journeys menu.

**Guardrails:**

* You can only define one BCC email address.
* You can specify any external address in correct format, except an email address defined on a subdomain delegated to Adobe. For example, if you delegated the marketing.luma.com subdomain to Adobe, any address like abc@marketing.luma.com is prohibited.
* BCC feature usage is counted against the number of messages you are licensed for.
* If you have purchased the Healthcare Shield add-on offering, ensure that the ISP of your BCC address supports the TLS 1.2 protocol.
* To ensure privacy compliance, BCC emails must be processed by an archiving system capable of securely storing personally identifiable information (PII).
* To manage PII in compliance with GDPR and similar regulations, you must edit the AJO Secondary Recipient Feedback Event Schema.
* Reporting as such on BCC is not available in the journey and message reports.
* Messages may be delivered to the BCC email address before the target recipients.
* BCC messages can be sent even though the original messages may have bounced.
* Do not open or click through the emails sent to the BCC address: opens and clicks are taken into account in the total opens and clicks from the send analysis, which could cause miscalculations in reports.
* Do not mark messages as spam in the BCC inbox, as it impacts all the other emails sent to this address.
* Do not click the unsubscribe link in the emails sent to the BCC address, as you immediately unsubscribe the corresponding recipients.

**Terminology:**

* Canonical name: Blind carbon copy — Acronym: BCC — variants: BCC email copy, BCC copies
* Canonical name: BCC email address — variants: BCC address
* Do not confuse: "BCC email" option (set in the channel configuration) ≠ "BCC email address" (the address that receives the copies)
* Canonical name: Personally identifiable information — Acronym: PII
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer

**FAQ:**

* **Can I define more than one BCC email address?** No. You can only define one BCC email address.
* **Can I use a BCC address on a subdomain delegated to Adobe?** No. An email address defined on a subdomain delegated to Adobe is prohibited.
* **Which emails are blind-copied once the BCC email address is configured?** All email messages based on this configuration are blind-copied to the BCC email address. However, the BCC address is picked up for sending communications following the logic described in Configure email settings.
* **Does BCC count against my licensed volume?** Yes. BCC feature usage is counted against the number of messages you are licensed for.
* **Is BCC reporting available in the journey and message reports?** No. Information is stored on the AJO Secondary Recipient Feedback Event Dataset, which you can query, for example for debugging purposes.
* **How do I match a BCC copy with the sent email?** Query the AJO Message Feedback Event Dataset and the AJO Secondary Recipient Feedback Event Dataset on the `x-message-profile-id` header.

**Examples:**

* A query that fetches all action IDs associated with a particular journey version ID within the last 2 days, from journey_step_events. The journey action ID is needed for the other BCC reporting queries.
* A query that fetches all message feedback events (especially feedback status) generated for a particular message targeted to a specific user within the last 2 days.
* A query that fetches all BCC message feedback events generated for a particular message targeted to a specific user within the last 2 days.
* A query that fetches all recipient addresses who have not received the message whereas its BCC entry exists within the last 30 days.
* Query 1 gets the BCC event stitched with the corresponding feedback event for the actual email with the campaign action details, filtered on `<x-message-profile-id>`.
* Query 2 gets the BCC event stitched with the corresponding feedback event for the actual email with the journey action details, filtered on `<x-message-profile-id>`.

**Best practices:**

* Make sure the BCC email address has enough reception capacity to store all emails sent using the current channel configuration.
* Enable BCC email only in the configurations used for critical communications that you wish to archive, and check your contract for licensed volumes.
* As messages can contain sensitive or private data, such as PII, make sure the BCC address is correct, and secure the access to messages.
* Manage the inbox used for BCC properly for space and delivery. If the inbox returns bounces, some emails may not be received and therefore fail to get archived.

**Related pages:**

* For a comparison of the archiving options in Journey Optimizer: [Get started with message archiving](/help/using/configuration/archiving-overview.md)
* To enter the BCC email address: [channel configuration](/help/using/configuration/channel-surfaces.md)
* For the logic used to pick up the BCC address when sending communications: [Configure email settings](/help/using/email/email-settings.md)
* For original messages that bounced: [bounced](/help/using/reports/suppression-list.md)
* For the reports affected by opens and clicks on BCC emails: [reports](/help/using/reports/report-gs-cja.md)
* To learn how to access datasets: [Get Started with datasets](/help/using/data/get-started-datasets.md)
* To learn more about queries: [Get Started with queries in Journey Optimizer](/help/using/data/get-started-queries.md)
* To learn more about journey versions: [Learn more about journey versions](/help/using/building-journeys/publish-journey.md)
* For the sent-emails dataset that stores the `x-message-profile-id` header: [AJO Message Feedback Event Dataset](/help/using/data/datasets-query-examples.md)

**Personas:**

* **admin:** Can enable the BCC email option by entering an email address in the dedicated field of the channel configuration. Can specify any external address in correct format, except an email address defined on a subdomain delegated to Adobe. The page states that only one BCC email address can be defined. Where: "Enable BCC email".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Enter the email address of your choice in the dedicated field of the channel configuration.
* **Success check:** When you create a new message using this configuration, the BCC email address is automatically displayed.

+++

<!-- ai-section-version: 1 | source-hash: c72d66e7 -->
