---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Compare BCC email and Message Export, the two Journey Optimizer options to support message archiving in your own systems, and learn how they differ from mirror pages and the Entity Dataset.

**Intents:**

* Choose between BCC email and Message Export to retain sent message content in your own systems.
* Identify the right capability for a requirement with the comparison table of BCC email, Message Export, mirror pages and the Entity Dataset.
* Understand why mirror pages and the Entity Dataset are not archiving options.
* Retain sent Mobile content with Message Export, or work with your SMS provider (Sinch, Infobip, or Twilio) for vendor-managed archiving.
* Find out whether a mirror page URL can be retrieved after an email is sent.

**Glossary:**

* **BCC email** *(product-specific)*: Archiving option for the Email channel that sends a blind copy of each email to the mailbox configured in the channel configuration.
* **Message Export** *(product-specific)*: Archiving option for the Email and Mobile channels that writes sent message content and related metadata to the AJO Message Export Dataset in Adobe Experience Platform for export to your own storage.
* **AJO Message Export Dataset** *(product-specific)*: The dataset in Adobe Experience Platform to which Message Export writes sent message content and related metadata.
* **Mirror page** *(product-specific)*: An online version of an email so recipients can view it in a browser.
* **Entity Dataset** *(product-specific)*: A dataset that contains non-personalized message templates and related metadata.
* **Template field**: The field of the Entity Dataset that describes the format and structure of a message, not the exact personalized content received by an individual.

**Guardrails:**

* BCC usage counts against your licensed message volume.
* With BCC email, your organization is responsible for retaining and managing the copies in the mailbox or an external archiving system.
* AJO Message Export Dataset records are retained for seven calendar days from ingestion and must be exported during that period for longer-term retention.
* Messages sent before Message Export is enabled cannot be backfilled.
* BCC email and Message Export help you retain sent content, but do not replace your organization's archival or compliance solution. Your organization is responsible for configuring external storage, managing retention and access, and assessing whether the solution meets its requirements.
* Journey Optimizer does not provide a managed archiving service for Mobile.
* Mirror pages and the Entity Dataset serve different purposes and should not be used as substitutes for archiving the exact personalized message sent to an individual.
* Mirror pages are available for 90 days after the email is sent, then expire.
* A mirror page link is generated as part of the sent email; it is not a supported post-send URL retrieval API or an archiving solution.
* Personalized data is not exported through the Template field of the Entity Dataset. Exporting the Entity Dataset can help retain templates and metadata, but is not equivalent to archiving sent messages.
* BCC email does not expose a mirror page URL or create a queryable Experience Platform field.
* Message Export does not generate a mirror page URL.

**Prerequisites and permissions:**

* Message Export requires the Message Export add-on.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform, Platform
* Canonical name: BCC email — variants: BCC, BCC archiving

**FAQ:**

* **Can I retrieve a mirror page URL after an email is sent?** Not currently, through a documented public API or an Adobe Experience Platform dataset field. The mirror page URL is generated as part of the message delivery process. To retain or inspect sent content, use Message Export or BCC archiving.
* **Is the mirror page URL available in the Entity Dataset or other tracking datasets?** No. The Entity Dataset provides message template and metadata information, but it should not be used as a source for the exact personalized content received by a recipient.
* **Can Message Export be used to reconstruct a mirror page URL?** No. Message Export provides sent message content and metadata for downstream export, archival, compliance, or customer-care use. It does not generate or return a mirror page URL.
* **Which option should I use if I need to see the exact message sent to a customer?** Use Message Export when you need structured sent-message content and metadata in an external system. Use BCC when you only need a hidden copy of an outbound email retained in a mailbox. Neither option retrieves the original mirror page URL.
* **How long are AJO Message Export Dataset records retained?** AJO Message Export Dataset records are retained for seven calendar days from ingestion and must be exported during that period for longer-term retention.

**Best practices:**

* To keep a hidden copy of outbound email messages, the recommended capability is BCC email (an archiving option).
* To export sent email or Mobile content to an external system, the recommended capability is Message Export (an archiving option).
* To display the online version of an email to the recipient, the recommended capability is the mirror page link (not an archiving option: temporary online viewing).
* To store non-personalized message templates or related metadata, the recommended capability is the Entity Dataset.

**Related pages:**

* To archive emails using BCC: [Learn how to archive emails using BCC](/help/using/configuration/archiving-support.md)
* To export message content: [Learn how to export message content](/help/using/configuration/message-export.md)
* For mirror pages: [Learn more about mirror pages](/help/using/email/message-tracking.md)
* For the Entity Dataset: [Learn more about the Entity Dataset](/help/using/data/datasets-query-examples.md)

**Personas:**

* **admin:** Can choose BCC email to send a blind copy of each email to the mailbox configured in the channel configuration. Can choose Message Export, which requires the Message Export add-on, to write sent message content and related metadata to the AJO Message Export Dataset. The page states that dataset records are retained for seven calendar days from ingestion and must be exported during that period for longer-term retention. Where: "Choose an archiving option".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Use the comparison table to identify the right option for your requirement.

+++

<!-- ai-section-version: 1 | source-hash: eb8481f7 -->
