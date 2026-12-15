---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how Real-time Customer Profile in Adobe Journey Optimizer combines customer data from multiple channels into a unified view, how Engageable Profiles are counted as the key license metric, and how to access the Profiles dashboard.

**Intents:**

* Understand how Real-time Customer Profile combines data from multiple channels, including online, offline, CRM, and third party, into a unified view offering an actionable, timestamped account of every customer interaction.
* Connect to various data sources to ingest behavioral, transactional, financial, and operational data, either in real-time or through batch uploads, to keep profiles constantly updated.
* Use the real-time customer profile to deliver contextual, personalized experiences, such as targeted offers and messages, across various channels, including marketing campaigns, customer support, and transactional updates.
* Share customer profiles with cloud storage providers like Amazon Web Services, Microsoft Azure, and Google Cloud, for reporting, data archiving, or deeper analysis with business intelligence tools.
* Understand how the Engageable Profiles count is calculated and monitor it from Administration > License Usage.
* Access profiles from the Customer / Profiles menu in the left navigation pane.

**Glossary:**

* **Real-time Customer Profile** *(product-specific)*: Integrates customer attributes and events from online, offline, and pseudonymous sources into a single, unified profile, used to engage customers with personalized, real-time experiences across multiple touchpoints.
* **Engageable Profile** *(product-specific)*: A record of information representing an individual that is stored in the Profile Service that you have attempted to engage using Journey Optimizer capabilities over the past 12 months. It is the key license metric for Adobe Journey Optimizer.
* **Identity Graph** *(product-specific)*: Combines data from different sources using customer identities, such as loyalty IDs or CRM system IDs, and creates a comprehensive view of the customer by mapping relationships between different identities within a brand's datasets.
* **Merge policies**: The rules used to determine how data is prioritized and what data is combined to create the unified view when data fragments from multiple sources are brought together.

**Guardrails:**

* Profiles are not created directly within the Journey Optimizer interface: they are automatically created or updated in Adobe Experience Platform when data is ingested.
* When ingesting data, emails are case-sensitive. Duplicate profiles may be created and used when targeting the corresponding recipient in Journey Optimizer journeys and campaigns.
* The Engageable Profiles count uses a 12-month rolling window: it reflects unique profiles you have attempted to engage using Journey Optimizer's authoring, decisioning, delivery, experimentation, or orchestration capabilities.
* A profile that enters multiple journeys or campaigns within a sandbox counts as a single Engageable Profile for that sandbox.
* Engageable Profiles are calculated from your Addressable Audience: the count represents the audience you attempted to engage in the past 12 months using any of Journey Optimizer's capabilities, out of your total Addressable Audience.
* The Engageable Profiles count can increase when new profiles are engaged through journeys or campaigns.
* The Engageable Profiles count cannot decrease unless there is no engagement with certain profiles for over 12 months.
* The Engageable Profiles count can decrease when pseudonymous profiles are stitched to known profiles.

**Prerequisites and permissions:**

* Active Profile datasets or merge policies: if your organization is new to Adobe Journey Optimizer and does not yet have active Profile datasets or merge policies created, the Profiles dashboard is not visible. Instead, the Overview tab displays links to Adobe Experience Platform documentation to help you get started with Real-time Customer Profile.

**Terminology:**

* Canonical name: Real-time Customer Profile — variants: Real-Time Customer Profiles, real-time customer profile
* Canonical name: Engageable Profile — variants: Engageable Profiles
* Canonical name: Profiles dashboard — variants: Profile dashboard
* Canonical name: pseudonymous profiles — variants: unauthenticated visitors
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP
* Canonical name: Time-To-Live — Acronym: TTL

**FAQ:**

* **Are profiles created directly in Journey Optimizer?** No. Profiles are not created directly within the Journey Optimizer interface: they are automatically created or updated in Adobe Experience Platform when data is ingested.
* **What does it mean that emails are case-sensitive when ingesting data?** Duplicate profiles may be created, for example one for John.Greene@luma.com and another for john.greene@luma.com, and used when targeting the corresponding recipient in journeys and campaigns.
* **Does a profile that enters several journeys or campaigns count more than once?** A profile that enters multiple journeys or campaigns within a sandbox counts as a single Engageable Profile for that sandbox.
* **Where can I monitor the Engageable Profiles count?** At any time from Administration > License Usage.
* **When is the Profiles dashboard not visible?** If your organization is new to Adobe Journey Optimizer and does not yet have active Profile datasets or merge policies created. The Overview tab then displays links to Adobe Experience Platform documentation.
* **How can I manage the Engageable Profiles count when targeting pseudonymous profiles with inbound channels?** Consider setting a Time-To-Live (TTL) for automatic profile deletion.

**Examples:**

* Case-sensitive emails at data ingestion: one profile for John.Greene@luma.com and another profile for john.greene@luma.com may be created for the same recipient.

**Best practices:**

* When targeting pseudonymous profiles (unauthenticated visitors) with inbound channels such as web, in-app, or code-based experiences, consider setting a Time-To-Live (TTL) for automatic profile deletion to manage your Engageable Profiles count and associated costs.

**Related pages:**

* When targeting pseudonymous profiles with inbound channels: [Learn more about inbound channel guardrails](/help/using/start/guardrails.md)
* To learn about the License Usage dashboard, or for guidance when you observe a sudden spike in the Engageable Profiles count: [Learn more about the License Usage dashboard](/help/using/audience/license-usage.md)
* To get started with data management: [Get started with data management in Journey Optimizer](/help/using/data/gs-data.md)

**Personas:**

* **marketer:** Can access profiles from the Customer / Profiles menu in the left navigation pane. Where: "Profiles dashboard".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Navigate to the Customer / Profiles menu in the left navigation pane to access profiles.

+++

<!-- ai-section-version: 1 | source-hash: 4bc4ad07 -->
