---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Explains how decisioning feedback on decision, impression, click and custom events is collected in Adobe Experience Platform, to power decisioning reports, capping rules and AI ranking models.

**Intents:**

* Understand that collected offer decisioning feedback, including which offers are displayed and how users interact with them, can be used for composing Decisioning reports, using capping rules and building AI models that can be used as a ranking method.
* Identify the channels that require impressions and clicks data to be sent into Adobe Experience Platform as an experience event, including web pages using the Adobe Experience Platform Web SDK to render offers, mobile apps using the Adobe Experience Platform Mobile SDK to render offers, kiosks and messages sent through third-party applications.
* Determine whether a channel needs feedback sent in as an experience event: channels that use a decisioning API request to receive offers need feedback sent in as an experience event, and if the offer needs instructions on how to render, you can assume that you should send in feedback as experience events.
* Send in feedback data by creating a dataset to collect events and, for each event type, defining an experience event that will be sent into Adobe Experience Platform.

**Glossary:**

* **Decision event** *(product-specific)*: The event that occurs each time Decisioning makes a decision. Information related to that decision event is automatically sent to Adobe Experience Platform.
* **Impression event** *(product-specific)*: An event that occurs when an offer is displayed to a user.
* **Click event** *(product-specific)*: An event that occurs when a user clicks or interacts with an offer.
* **Custom event** *(product-specific)*: An event tied to an offer, for example the events of an offer that has multiple buttons such as Interested or Not interested. Feedback on custom events can be sent into Adobe Experience Platform according to your own preferences.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer

**FAQ:**

* **Is decision event information sent to Adobe Experience Platform automatically?** Yes. Each time Decisioning makes a decision, information related to that decision event is automatically sent to Adobe Experience Platform.
* **Do emails authored by Journey Optimizer track impressions and clicks?** Yes. Emails authored by Journey Optimizer automatically track impressions and clicks.
* **How is feedback on impressions and clicks captured?** It depends on the Journey Optimizer channel that is used. Most channels require impressions and clicks data to be sent into Adobe Experience Platform as an experience event.
* **How can feedback on custom events be sent?** According to your own preferences. For example, you may want to send in events for buttons such as Interested or Not interested separately, but these events can also be sent in as experience events.
* **What is needed to send in feedback data?** A dataset to collect events and, for each event type, an experience event that will be sent into Adobe Experience Platform.

**Related pages:**

* To compose reports from collected decisioning feedback: [Decisioning reports](/help/using/experience-decisioning/cja-reporting.md)
* To use capping rules with collected decisioning feedback: [capping](/help/using/experience-decisioning/items.md)
* To build AI models that can be used as a ranking method: [AI models](/help/using/experience-decisioning/ranking/ai-models.md)
* To create a dataset where the experience events will be collected: [Create a dataset to collect events](/help/using/experience-decisioning/data-collection/create-dataset.md)
* To define experience events to send in feedback data: [Configure data collection](/help/using/experience-decisioning/data-collection/schema-requirement.md)

**Personas:**

* **marketer:** Can use collected offer decisioning feedback for composing Decisioning reports, using capping rules and building AI models that can be used as a ranking method. Where: "Understanding data collection".
* **developer:** Can create a dataset to collect events and, for each event type, define an experience event that will be sent into Adobe Experience Platform. The page states that channels that use a decisioning API request to receive offers need feedback sent in as an experience event. Where: "Sending in feedback data".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Create a dataset to collect events.

+++

<!-- ai-section-version: 1 | source-hash: b2a7529c -->
