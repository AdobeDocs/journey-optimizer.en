---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how data flows into and out of Adobe Journey Optimizer through Adobe Experience Platform (schemas, datasets, identities, profiles, source connectors, data sources and lookup datasets) and lists the data readiness steps to complete before building journeys and campaigns.

**Intents:**

* Understand how Journey Optimizer reads profile and event data from Adobe Experience Platform and writes interaction data back into Experience Platform datasets.
* Learn the key data concepts used by Journey Optimizer: XDM schema, dataset, source connector, data source, identity and lookup dataset.
* Follow the six-step data readiness checklist, from defining an identity strategy to verifying tracking, feedback, and journey datasets.
* Expose profile fields through a data source configuration so that journey conditions and message personalization can use them.
* Review the guardrails that can influence the design of the data model and journeys.

**Glossary:**

* **XDM schema:** A set of rules that represent, validate, and format your data, comprised of a class (which defines the base behavior: record or time-series) and optional field groups (which add specific fields). Schemas are defined using Experience Data Model (XDM) standards and live in Adobe Experience Platform.
* **XDM Individual Profile schema:** The schema type you typically work with in Journey Optimizer for customer attributes such as name, preferences and consent.
* **XDM ExperienceEvent schema:** The schema type you typically work with in Journey Optimizer for behavioral events such as purchases, page views and sign-ups.
* **Dataset:** A storage and management construct for data that conforms to a schema, comparable to a table with a defined set of columns and rows. Datasets can be profile datasets (contributing to Real-Time Customer Profile), event datasets (storing behavioral data for journeys and analysis), or system datasets.
* **System datasets:** Datasets automatically created by Journey Optimizer for tracking, feedback, and journey step events. *(product-specific)*
* **Source connector:** A connector that helps you ingest data from multiple systems, such as Adobe Analytics, Adobe Experience Platform Web SDK, cloud storage (S3, Azure Blob) or CRM databases, into Adobe Experience Platform. Connectors also enable field mapping to XDM schemas and data governance labeling.
* **Data source (Journey Optimizer):** A configuration in the Journey Optimizer UI that defines which fields from Adobe Experience Platform (or external APIs) are exposed inside journeys and messages. Data sources are used for journey conditions, custom actions, and message personalization. *(product-specific)*
* **Adobe Experience Platform data source:** The built-in data source of Journey Optimizer that gives direct access to Real-Time Customer Profile attributes. *(product-specific)*
* **External data source:** A data source configured in Journey Optimizer to call third-party APIs at journey runtime, for example to retrieve a real-time loyalty score, a product recommendation, or a store inventory level that is not stored in Adobe Experience Platform. *(product-specific)*
* **Identity:** An identifier that uniquely represents an individual customer, such as a cookie ID, device ID, email address, or CRM ID. Identities are organized into namespaces (Email, ECID, CRMID).
* **Identity graph:** The unified graph into which multiple identities for the same person are stitched.
* **Real-Time Customer Profile:** The profile that uses the identity graph to maintain a holistic view of each individual customer by combining data from multiple channels, including online, offline, CRM, and third-party sources.
* **Profile fragment:** A partial view of a customer recorded each time the customer interacts with your brand on a specific device or channel. Real-Time Customer Profile continuously stitches profile fragments together based on shared identity values.
* **Lookup dataset:** Lets Journey Optimizer retrieve reference or transactional data at runtime from an Adobe Experience Platform dataset, without storing that data on the Real-Time Customer Profile. Journey Optimizer performs the lookup during journey or message execution based on a key such as a product ID. *(product-specific)*

**Guardrails:**

* As of February 2025, a time-to-live (TTL) guardrail is being rolled out to some of the Journey Optimizer system-generated datasets, which may affect how long data is retained for analysis and troubleshooting.
* As of November 1st, 2024, streaming segmentation no longer supports send and open events from Journey Optimizer tracking and feedback datasets.
* Direct access to experience event data via the built-in Adobe Experience Platform data source is deprecated and being progressively disabled.

**Prerequisites and permissions:**

* Before a journey can evaluate a condition or personalize a message with a profile field, the relevant profile fields must be exposed through a data source configuration.

**Terminology:**

* Canonical name: Experience Data Model — Acronym: XDM — variants: XDM standards
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform, Platform
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Time-to-live — Acronym: TTL
* Canonical name: Source connector — variants: source
* Do not confuse: "data source" in the Adobe Experience Platform Glossary (the origin of data, such as a CRM or a mobile app) ≠ "data source" in Journey Optimizer (a UI configuration that controls which fields are exposed inside journeys and messages).

**FAQ:**

* **Does Journey Optimizer maintain its own data store?** No. Journey Optimizer is built on Adobe Experience Platform and does not maintain a separate, isolated data store; it uses the same data foundation as other CX Enterprise applications.
* **What data does Journey Optimizer write back into Experience Platform?** It writes interaction data, such as send, open, click, and bounce events, and journey step events, back into Experience Platform datasets.
* **Which steps of the data readiness checklist are completed in Adobe Experience Platform?** Steps 1 to 4 (identity strategy, schemas, profile-enabled datasets, ingestion) are completed in Adobe Experience Platform; Steps 5 and 6 (data sources, verification of tracking, feedback, and journey datasets) are configured in Journey Optimizer.
* **Where does a field become available once it is exposed through a data source?** It becomes available in the journey condition builder, in message personalization editors, and in offer decisioning rules, without requiring any additional engineering work at journey-build time.
* **How do I verify that send, open, click, and bounce events are recorded?** Run test journeys and campaigns, then use Query Editor to verify that these events are recorded and that journey step events and states are captured correctly.
* **What should I use instead of streaming segments based on send and open events for frequency capping?** For use cases such as frequency capping and fatigue management, use Business Rules instead of streaming segments based on send/open events.
* **When is a lookup dataset useful?** For frequently changing reference data (prices, inventory, store hours) or transactional data that is needed at message time but does not belong on the profile.

**Examples:**

* Welcome journey: a data engineer creates an XDM Individual Profile schema for customer attributes (name, email, loyalty tier, consent) and an XDM ExperienceEvent schema for web sign-up events. Profile-enabled datasets are created for each schema: one for CRM attributes and one for sign-up events. Web and mobile teams stream sign-up events via Adobe Experience Platform Web SDK, and CRM data is ingested via a source connector. An administrator configures the Adobe Experience Platform data source and exposes fields such as `profile.person.name.firstName`, `profile.personalEmail.address`, and `profile.loyaltyTier`. A marketer creates a welcome journey that listens for a sign-up event and uses those profile attributes to personalize the welcome email. Journey Optimizer writes send and open events to tracking datasets and logs journey progress in journey step event datasets. A developer uses Query Editor to verify that events are flowing correctly and analyzes performance (opens, clicks, time-to-send).

**Best practices:**

* Review the guardrails and data design considerations early to avoid rework later.
* Review product-specific guardrails such as dataset size limits and query caps in the relevant documentation before designing your lookup strategy.
* Use the data readiness checklist as a shared plan between data engineers, administrators, and marketers to prepare your environment.
* Use the Journey Optimizer system-generated datasets for ongoing monitoring, troubleshooting, and journey optimization.

**Related pages:**

* To understand how Real-Time Customer Profile works in Journey Optimizer: [Real-Time Customer Profile](/help/using/audience/get-started-profiles.md)
* To create XDM schemas for profile and event data: [Learn more about schemas](/help/using/data/get-started-schemas.md)
* To create profile-enabled datasets and explore system-generated datasets: [Learn more about datasets](/help/using/data/get-started-datasets.md)
* To configure source connectors and ingest data: [Learn more about source connectors](/help/using/data/get-started-sources.md)
* To configure data sources in Journey Optimizer: [Learn more about data sources](/help/using/datasource/about-data-sources.md)
* To define an identity strategy: [Learn more about identities in Journey Optimizer](/help/using/audience/get-started-identity.md)
* To retrieve reference or transactional data at runtime: [Learn more about lookup datasets](/help/using/data/lookup-aep-data.md)
* For the built-in data source that gives access to Real-Time Customer Profile attributes: [Adobe Experience Platform data source](/help/using/datasource/adobe-experience-platform-data-source.md)
* To call third-party APIs at journey runtime: [external data sources](/help/using/datasource/external-data-sources.md)
* To verify tracking, feedback, and journey datasets with queries: [Learn more about queries in Journey Optimizer](/help/using/data/get-started-queries.md)
* For the latest information on guardrails: [Journey Optimizer guardrails and limitations](/help/using/start/guardrails.md)
* For the TTL guardrail on system-generated datasets: [Learn more about dataset TTL guardrails](/help/using/data/datasets-ttl.md)
* For frequency capping and fatigue management: [Business Rules](/help/using/conflict-prioritization/rule-sets.md)
* To create the journey of the welcome journey example: [creates a welcome journey](/help/using/building-journeys/journey-gs.md)
* To personalize the email of the welcome journey example: [personalize the welcome email](/help/using/personalization/personalize.md)

**Personas:**

* **developer:** Can run test journeys and campaigns, then use Query Editor to verify that send, open, click, and bounce events are recorded. Can use the Journey Optimizer system-generated datasets for ongoing monitoring, troubleshooting, and journey optimization. Where: "Data readiness checklist".
* **admin:** Can expose profile fields through a data source configuration in Journey Optimizer. Can configure external data sources to call third-party APIs at journey runtime. The page states that direct access to experience event data via the built-in Adobe Experience Platform data source is deprecated and being progressively disabled. Where: "Data readiness checklist".
* **marketer:** Can create a welcome journey that listens for a sign-up event and uses profile attributes to personalize the welcome email. Where: "Example: preparing data for a welcome journey".

**Onboarding:**

* **Level:** Beginner, Intermediate
* **First minimal step:** Choose a primary identity for your customers, such as ECID, email, or CRMID.
* **Success check:** Send, open, click, and bounce events are recorded, and journey step events and states are captured correctly.

+++

<!-- ai-section-version: 1 | source-hash: 785c2633 -->
