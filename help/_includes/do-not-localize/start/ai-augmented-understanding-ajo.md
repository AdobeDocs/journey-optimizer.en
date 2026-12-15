---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Adobe Journey Optimizer builds on Adobe Experience Platform to connect customer data, content creation, and journey orchestration in a single, continuous system, organized in seven key functional areas.

**Intents:**

* Understand how Adobe Experience Platform and Journey Optimizer work together in a continuous data-to-experience cycle.
* Choose between a campaign, a journey, and an orchestrated campaign for a message.
* Learn the five concepts to know before you build: profiles and data, audiences, campaigns and journeys, channel configurations, and sandboxes.
* Identify the seven key functional areas of Journey Optimizer and how they work together.
* Find the architecture, guardrails, and privacy documentation for Journey Optimizer.

**Glossary:**

* **Data Platform** *(product-specific)*: In Adobe Experience Platform, the central hub for collecting, managing, and structuring customer data to ensure consistency across systems.
* **Data Ingestion (Sources)** *(product-specific)*: In Adobe Experience Platform, imports data from CRM platforms, websites, mobile apps, and cloud storage using pre-built connectors.
* **Real-Time Customer Profile** *(product-specific)*: Creates unified profiles by merging data from multiple sources (email interactions, in-store purchases, web behavior).
* **Governance Layer** *(product-specific)*: In Adobe Experience Platform, governs data access, privacy compliance, and security while adhering to regulations.
* **Profile**: Unifies what you know about a customer: attributes (name, preferences), events (purchases, app opens), and identities (email, device). This data lives in Adobe Experience Platform and powers targeting and personalization.
* **Audience**: A group of profiles that share traits or behavior. Audiences update as profiles change, so the right people are targeted when you send.
* **Campaign**: Sends a scheduled or API-triggered message to an audience.
* **Journey**: Automates real-time, multi-step sequences of interactions; customers move at their own pace through a real-time, multi-step, behavior-driven flow.
* **Orchestrated campaign** *(product-specific)*: A multi-step batch campaign that you design, automate, and deliver across channels from one visual canvas. It personalizes content, channel, and timing using profile attributes and business context from relational, multi-entity data (such as purchases, bookings, or locations), and it builds audiences with exact counts before you send marketing or transactional messages.
* **Channel configuration** *(product-specific)*: The sending identity for a channel: for email, the subdomain and sender details; for push, the app credentials.
* **Sandbox**: An isolated environment. A development sandbox is for building and testing with non-production profiles; a production sandbox is where you send to your real customers.
* **Training sandbox**: A development sandbox you configure with sample data for the Journey Optimizer tutorials.
* **Continuous optimization cycle**: Data drives customer understanding, which informs personalized content and decisions. These are orchestrated into journeys, delivered across channels, measured for effectiveness, and refined over time.
* **Key functional areas** *(product-specific)*: The seven areas of Journey Optimizer: Data Management (organize customer data), Customer Management (understand who your customers are), Content Management (create personalized messages), Decision Management (select the best offer in real time), Journey Management (design automated customer experiences), Connections (connect data sources, channels, and external systems), and Administration & Privacy (control setup and compliance).
* **Delivery (Connections)**: Delivers messages through channels like email, mobile messages, push notifications, and direct mail, and exports data to external systems. These connections are configured in the Connections functional area.

**Guardrails:**

* Data, audiences, journeys, and settings do not carry across sandboxes.

**Prerequisites and permissions:**

* Messages cannot be sent until an administrator sets up a channel configuration.
* Add a new sandbox to a role in Permissions before anyone can use it.

**Applicability:**

* Adobe CX Enterprise privacy and security practices: apply to Adobe Journey Optimizer. These measures ensure compliance with privacy regulations like GDPR.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Customer Journey Analytics — Acronym: CJA

**FAQ:**

* **How does Journey Optimizer relate to Adobe Experience Platform?** Journey Optimizer is one of four applications natively built on Adobe Experience Platform, alongside Real-Time CDP, Customer Journey Analytics, and Adobe Mix Modeler. It shares the core services of Adobe Experience Platform (Real-Time Customer Profile, Identity Graph, data governance, and query services), so it accesses a unified customer data foundation without requiring separate integrations.
* **Can Journey Optimizer operate on its own?** Journey Optimizer can operate as a standalone application or interoperate with other applications native to Adobe Experience Platform.
* **When should I use a campaign, a journey, or an orchestrated campaign?** Use a campaign when you send a scheduled or API-triggered message to an audience, a journey when customers move at their own pace through a real-time, multi-step, behavior-driven flow, and an orchestrated campaign when you run a complex batch workflow with multi-entity data.
* **How do the orchestration engine stages map to the functional areas?** Customer Understanding is Customer Management, Content & Offers is Content Management and Decision Management, Journey & Campaign Management is Journey Management, and Delivery (Connections) is Connections. Measurement & Analysis is covered by reports rather than a separate functional area.
* **How does an administrator create a sandbox?** An administrator creates a sandbox in Adobe Experience Platform by selecting Create sandbox and choosing the Development or Production type.
* **How can I practice these concepts without touching production data?** Use the free Journey Optimizer tutorials and a training sandbox. Build and test in a development sandbox, then send to customers from production.

**Examples:**

* Orchestrated campaign: a product launch or a seasonal promotion.

**Related pages:**

* For the key capabilities of Journey Optimizer: [Learn about key capabilities](/help/using/start/get-started.md)
* For key terminology: [Explore key terminology](/help/using/start/terminology.md)
* For schemas and datasets: [Learn about schemas and datasets](/help/using/data/get-started-schemas.md)
* For data sources: [Explore data sources](/help/using/data/get-started-sources.md)
* For profiles: [Get started with profiles](/help/using/audience/get-started-profiles.md)
* For audiences: [About audiences](/help/using/audience/about-audiences.md)
* For assets: [Manage assets](/help/using/integrations/assets.md)
* For offers: [Manage offers](/help/using/offers/get-started/starting-offer-decisioning.md)
* For building journeys: [Build journeys](/help/using/building-journeys/journey-gs.md)
* For creating campaigns: [Create campaigns](/help/using/campaigns/get-started-with-campaigns.md)
* To compare journeys and campaigns: [Journeys vs campaigns](/help/using/start/journeys-vs-campaigns.md)
* For orchestrated campaigns: [Orchestrated campaigns](/help/using/orchestrated/gs-orchestrated-campaigns.md)
* To configure channels: [Configure channels](/help/using/configuration/get-started-configuration.md)
* To set up channel configurations: [Set up channel configurations](/help/using/configuration/channel-surfaces.md)
* To use and assign sandboxes: [Use and assign sandboxes](/help/using/administration/sandboxes.md)
* For reports: [View reports](/help/using/reports/campaign-global-report-cja.md)
* For who sets up what: [Roles and responsibilities](/help/using/start/quick-start.md)
* For implementation considerations: [review guardrails and limitations](/help/using/start/guardrails.md)
* For the Administration & Privacy functional area: [Manage users and roles](/help/using/administration/permissions.md)
* For privacy in Journey Optimizer: [Learn more about privacy in Journey Optimizer](/help/using/privacy/get-started-privacy.md)

**Personas:**

* **admin:** Can create a sandbox in Adobe Experience Platform by selecting Create sandbox and choosing the Development or Production type. Can add the new sandbox to a role in Permissions before anyone can use it. The page states that messages cannot be sent until an administrator sets up a channel configuration. Where: "Five concepts to know before you build".
* **developer:** Can define schemas, create datasets, and import data from various systems in the Data Management functional area. Can configure source connectors and connect to external platforms in the Connections functional area. Where: "Key functional areas".
* **marketer:** Can use a campaign to send a scheduled or API-triggered message to an audience. Can use a journey when customers move at their own pace through a real-time, multi-step, behavior-driven flow. Can use an orchestrated campaign to run a complex batch workflow with multi-entity data. Where: "Five concepts to know before you build".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Build and test in a development sandbox, then send to customers from production.

+++

<!-- ai-section-version: 1 | source-hash: 268a6efd -->
