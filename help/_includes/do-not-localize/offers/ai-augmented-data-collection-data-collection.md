---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how offer decisioning feedback for the legacy Decision Management capability is collected in Adobe Experience Platform for each event type, and how to suppress feedback events when testing an implementation.

**Intents:**

* Understand what collected offer decisioning feedback can be used for: composing Decision management reports, using frequency capping rules, and building AI models that can be used as a ranking method.
* Find out which Decision management feedback is captured automatically (decision events are automatically sent to Adobe Experience Platform for all channels; emails authored by Journey Optimizer automatically track impressions and clicks) and which channels require impressions and clicks data to be sent into Adobe Experience Platform as an experience event.
* Send in feedback data by creating a dataset to collect events and, for each event type, defining an experience event that will be sent into Adobe Experience Platform.
* Send feedback on custom events tied to an offer into Adobe Experience Platform according to your own preferences.
* Suppress feedback events with the `dryRun` flag when testing an implementation.

**Glossary:**

* **Decision event** *(product-specific)*: The information related to a decision that is automatically sent to Adobe Experience Platform for all channels each time Decision management makes a decision.
* **Impression event**: In Decision management, the event when an offer is displayed to a user.
* **Click event**: In Decision management, the event when a user clicks or interacts with an offer.
* **Custom events**: Events tied to an offer whose feedback can be sent into Adobe Experience Platform according to your own preferences.
* **`dryRun` flag** *(product-specific)*: A flag added into the XDM event `data` block in a client implementation that suppresses feedback events and prevents them from being captured for reporting and frequency capping counters.

**Guardrails:**

* The `dryRun` flag is intended for testing purposes only. Make sure to remove it before going live: leaving it active in production silently suppresses all feedback data and prevents frequency capping counters from being incremented.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Experience Data Model — Acronym: XDM
* Canonical name: Decision Management — variants: Decision management, legacy Decision Management capability
* Do not confuse: "Decision Management" (the legacy capability this page covers) ≠ "Decisioning" (the new capability, which has its own Data collection page)

**FAQ:**

* **Are decision events sent to Adobe Experience Platform automatically?** Yes. Each time Decision management makes a decision, information related to that decision event is automatically sent to Adobe Experience Platform for all channels.
* **Do emails authored by Journey Optimizer track impressions and clicks?** Yes. Emails authored by Journey Optimizer automatically track impressions and clicks.
* **Which channels require impressions and clicks data to be sent in as an experience event?** Most channels, including web pages using the Adobe Experience Platform Web SDK to render offers, mobile apps using the Adobe Experience Platform Mobile SDK to render offers, kiosks, and messages sent through third-party applications.
* **How can I tell whether feedback must be sent in as experience events?** Channels that use a decisioning API request to receive offers need feedback sent in as an experience event. If the offer needs instructions on how to render, you can assume that you should send in feedback as experience events.
* **What do I need to send in feedback data?** You need to create a dataset to collect events and, for each event type, define an experience event that will be sent into Adobe Experience Platform.
* **How can I suppress feedback events when testing my implementation?** Add the `dryRun` flag, set to `true`, under `__adobe` > `ajo` in the XDM event `data` block of your client implementation.

**Examples:**

* Custom events: if an offer has multiple buttons such as Interested and Not interested, you may want to send in those events separately, but these can also be sent in as experience events.
* Suppressing feedback events: the XDM event `data` block contains `"__adobe": { "ajo": { "dryRun": true } }`.

**Related pages:**

* If you are using the new Decisioning capability: [Data collection](/help/using/experience-decisioning/data-collection/data-collection.md)
* If you are not sure which capability you are using: [Learn about Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* To compose reports from the collected data and for decision events: [Decision management reports](/help/using/offers/reports/get-started-events.md)
* To use frequency capping rules: [frequency capping](/help/using/offers/offer-library/add-constraints.md)
* To build AI models that can be used as a ranking method: [AI models](/help/using/offers/ranking/create-ranking-strategies.md)
* To create a dataset where the experience events will be collected: [Create a dataset to collect events](/help/using/offers/data-collection/create-dataset.md)
* To define experience events to send in feedback data: [Configure events capture](/help/using/offers/data-collection/schema-requirement.md)

**Personas:**

* **marketer:** Can use collected offer decisioning feedback for composing Decision management reports, using frequency capping rules, and building AI models that can be used as a ranking method. Where: "Understanding data collection".
* **developer:** Can add the `dryRun` flag into the XDM event `data` block of a client implementation to suppress feedback events when testing the implementation. The page states that leaving the `dryRun` flag active in production will silently suppress all feedback data and prevent frequency capping counters from being incremented. Where: "Suppress feedback events".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Create a dataset to collect events.

+++

<!-- ai-section-version: 1 | source-hash: ac3a3f04 -->
