---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains which Adobe Experience Platform identities, profiles, events, audiences, and datasets support Loyalty Challenges, and how dataset time-to-live (TTL) affects data retention.

**Intents:**

* Ingest loyalty data managed in an external rewards platform into Adobe Experience Platform using Sources connectors, then use it in Loyalty Challenges.
* Align the identity namespace used for Loyalty Challenges with how members are identified in profile data and with the namespace selected in Global settings in the Loyalty configurations menu.
* Ensure event payloads use the same identity namespace as the Loyalty Challenges configuration so progress can be attributed to the correct profile.
* Use the Loyalty Details schema field group for standard loyalty attributes on the profile (points, tier, program, status, and related fields).
* Select Platform audiences when configuring challenge eligibility.
* Learn how dataset TTL affects the retention of Loyalty Challenges data.

**Glossary:**

* **Loyalty Details schema field group:** The Experience Platform schema field group for standard loyalty attributes on the profile. It defines the `loyalty` object and its properties (for example `points`, `tier`, `program`, and `status`).
* **Dataset time-to-live (TTL):** Controls how long data is retained in the data lake and, when applicable, in the Profile store.

**Guardrails:**

* Journey Optimizer applies TTL guardrails to many system-generated datasets. Loyalty-related datasets follow the same Platform retention model for your sandbox.

**Prerequisites and permissions:**

* Purchase, Spend, and Custom event tasks depend on experience events ingested into Adobe Experience Platform.
* For Custom event tasks, matching event mappings (event name, Experience event schema, and field mappings) must be configured in the Loyalty configurations menu before marketers can enter custom event values in the task builder.

**Terminology:**

* Canonical name: Time-to-live — Acronym: TTL — variants: time-to-live (TTL), dataset TTL
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform, Platform
* Canonical name: Customer Journey Analytics — Acronym: CJA — variants: Adobe Customer Journey Analytics

**FAQ:**

* **Which loyalty and rewards connectors are listed in Journey Optimizer documentation?** The listed connectors include Talon.One, Capillary, Kobie, and LAVA.
* **Which profile class do challenge audiences, personalization, and reporting use?** They use profiles in the XDM Individual Profile class.
* **What do Loyalty performance dashboards use?** Loyalty performance dashboards use Adobe Customer Journey Analytics.
* **Where does Loyalty Challenges store its data?** Loyalty Challenges stores operational and reporting data in Adobe Experience Platform datasets, including event and personalization-related datasets created for your program.
* **How can I adjust retention for my organization?** Organization-level loyalty configuration can include archive and retention settings (for example, archive duration) managed through the Loyalty metadata service. Coordinate with your Adobe administrator if you need to adjust retention for your organization.
* **Where are the REST endpoints and authentication for Loyalty Challenges documented?** See the Loyalty challenge metadata API reference and the Loyalty challenge state API reference.

**Related pages:**

* To configure reward fulfillment and event mapping: [Learn how to configure loyalty challenges](/help/using/loyalty-challenges/loyalty-admin.md)
* To configure event mappings for Custom event tasks: [Learn how to configure event mappings](/help/using/loyalty-challenges/loyalty-admin.md#event-mappings)
* For connector onboarding and end-to-end setup: [Get started with sources connectors](/help/using/data/get-started-sources.md)
* For the Platform audiences selected for challenge eligibility: [Get started with audiences](/help/using/audience/about-audiences.md)
* For Loyalty performance dashboards: [Explore Loyalty performance](/help/using/loyalty-challenges/loyalty-performance.md)
* For TTL guardrails on Journey Optimizer datasets: [Datasets Time-to-live (TTL) guardrails in Journey Optimizer](/help/using/data/datasets-ttl.md)

**Personas:**

* **admin:** Can review the TTL guardrails that Journey Optimizer applies to many system-generated datasets. Can coordinate with the Adobe administrator to adjust retention for the organization. The page states that loyalty-related datasets follow the same Platform retention model for the sandbox. Where: "Dataset time-to-live (TTL)".
* **developer:** Can use the Loyalty Details schema field group, which defines the `loyalty` object and its properties, for example `points`, `tier`, `program`, and `status`. Can align the identity namespace used for Loyalty Challenges with how members are identified in profile data. Can align it with the namespace selected in Global settings in the Loyalty configurations menu. Where: "Profile attributes".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Align the identity namespace you use for Loyalty Challenges with how members are identified in your profile data.

+++

<!-- ai-section-version: 1 | source-hash: 8b9c2060 -->
