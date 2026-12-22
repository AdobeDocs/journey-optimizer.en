---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page lists the fields, and the type of each field, of the AJO Message Export Dataset, which stores sent email and mobile message content in Adobe Experience Platform.

**Intents:**

* Find which fields are available in the AJO Message Export Dataset and the type of each field (for example object, string, array of strings, map, boolean, dateTime).
* Locate the email delivery metadata fields under `_experience > customerJourneyManagement > messageDeliveryMetadata > emailMetadata` (`recipient` and `sender`).
* Locate the SMS delivery metadata fields under `_experience > customerJourneyManagement > messageDeliveryMetadata > smsMetadata` (`recipient.number` and `sender.numbers`).
* Locate the rendered content fields under `_experience > customerJourneyManagement > messageRenderedContent`: `emailContent` (`html`, `subject`, `text`) and `smsContent` (`media`, `message`, `title`).
* Identify a campaign action by combining `campaignVersionID` and `campaignActionID`.

**Glossary:**

* Message Export *(product-specific)*: When Message Export is enabled on an Email or mobile channel configuration, sent message content is written to the AJO Message Export Dataset in Adobe Experience Platform.
* AJO Message Export Dataset *(product-specific)*: The exported dataset that stores sent email and mobile message content in Adobe Experience Platform.
* `campaignActionID`: A string field under `messageExecution` that holds the ID of a campaign action.

**Guardrails:**

* The action ID (`campaignActionID`) is unique only within a campaign, so the same value can appear on different action nodes and in different journeys.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Message Export — variants: Message export
* Canonical name: Mobile message — variants: mobile, SMS

**FAQ:**

* **What does the AJO Message Export Dataset store?** Sent email and mobile message content, written to the dataset in Adobe Experience Platform when Message Export is enabled on an Email or mobile channel configuration.
* **Which fields hold the rendered email content?** `messageRenderedContent > emailContent`, with the string fields `html`, `subject` and `text`.
* **Which fields hold the rendered SMS content?** `messageRenderedContent > smsContent`, with the string fields `media`, `message` and `title`.
* **How do I identify a campaign action in the exported data?** Combine `campaignVersionID` and `campaignActionID`, because the action ID is unique only within a campaign.
* **What is the type of the `timestamp` field?** dateTime.
* **What is the type of the `identityMap` field?** map; each map key holds an array of objects with the fields `authenticatedState` (string), `id` (string) and `primary` (boolean).

**Related pages:**

* For an overview of the Message Export feature, enablement steps, and supported use cases: [Message export in Journey Optimizer](/help/using/configuration/message-export.md)

**Personas:**

* **admin:** Can find the fields of the AJO Message Export Dataset and the type of each field. Can locate sent message content in this dataset when Message Export is enabled on an Email or mobile channel configuration. Can identify a campaign action by combining `campaignVersionID` and `campaignActionID`. The page states that the action ID is unique only within a campaign. Where: "Dataset fields".

**Onboarding:**

* **Level:** Experienced

+++

<!-- ai-section-version: 1 | source-hash: 84d7f79a -->
