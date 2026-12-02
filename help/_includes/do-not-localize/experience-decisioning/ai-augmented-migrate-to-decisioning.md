---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The page describes the capabilities and benefits Decisioning offers over Decision management, along with the available migration tooling, so you can decide whether to migrate to Decisioning.

**Intents:**

* Understand the capabilities and benefits Decisioning offers over the legacy Decision management framework.
* Compare Decision management and Decisioning through the example use cases of the page.
* Identify the capabilities of Decisioning that the page lists as upcoming capabilities.
* Find the Migration Tooling APIs available to migrate Decision management entities to Decisioning.
* Decide whether to migrate from Decision management to Decisioning.

**Glossary:**

* **Decisioning** *(product-specific)*: Journey Optimizer Decisioning, an expansion of decisioning functionality that lays the groundwork for decisioning on other objects (like journeys) in the future. It unifies key workflow concepts for streamlined authoring and management, introduces experimentation into decisioning, and shifts decisioning items into a schema-based approach for dynamic item rendering.
* **Decision management** *(product-specific)*: The legacy decisioning framework whose entities can be migrated to Decisioning.
* **Migration Tooling APIs** *(product-specific)*: A set of APIs available to migrate Decision management entities to Decisioning. These APIs enable migration between sandboxes with automated dependency resolution and rollback capabilities.
* **Custom metrics** *(product-specific)*: In Decisioning, the ability to use custom optimization metrics for AI models. It provides reporting interoperability with Customer Journey Analytics.
* **Lift measurement** *(product-specific)*: In Decisioning, the ability to visualize explore vs exploit traffic in AI models.
* **AI formula builder** *(product-specific)*: In Decisioning, the ability to apply AI model score outputs to existing formula capabilities, to combine AI outputs with deterministic rules and weights.
* **Sandbox copy** *(product-specific)*: In Decisioning, the ability to copy over objects between sandboxes (for example, Dev to Prod).
* **Schema-based item catalog management** *(product-specific)*: In Decisioning, the ability to define and manage decision items directly to schema-linked datasets, syncing decision items with underlying data sources.
* **Location-agnostic decisioning** *(product-specific)*: In Decisioning, the ability to make decision logic reusable across placements/locations, decoupling decision selection from delivery.
* **Reusable content fragments** *(product-specific)*: In Decisioning, the ability to define JSON or HTML content blocks (for example, titles, headers, footers, CTAs) once and reference them within multiple offer objects.
* **Policy enforcement** *(product-specific)*: In Decisioning, the use of features like Data Usage Labeling & Enforcement (DULE) and Consent within Decisioning, so that decisions automatically respect data usage policies and customer consent preferences.
* **Experience Platform dataset lookup** *(product-specific)*: In Decisioning, the ability to upload and reference Adobe Experience Platform datasets directly within offer selection rules, ranking, and personalized offer content.

**Terminology:**

* Canonical name: Decisioning — variants: Journey Optimizer Decisioning
* Canonical name: Decision management — variants: Decision Management, legacy Decision management framework
* Canonical name: Data Usage Labeling & Enforcement — Acronym: DULE
* Canonical name: Customer Journey Analytics — Acronym: CJA
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform

**FAQ:**

* **What do the Migration Tooling APIs allow you to do?** They allow you to analyze dependencies between source and target sandboxes, migrate at different scopes (sandbox, offer, or decision level), and rollback migrations if issues are discovered.
* **Where is the complete documentation of the Migration Tooling APIs?** On the Decisioning Migration API page, which includes authentication, endpoints, request/response examples, and step-by-step workflows.
* **What can you experiment on in Decisioning?** On offers, aspects of a given offer, and/or ranking methods, to run controlled experiments on creative, eligibility, and ranking logic.
* **What does the decisioning dashboard show?** It documents the performance of decision items and selection strategies against key elements of the engagement funnel.
* **Which messaging channels does Decisioning integrate with?** Code-based experience, Web, Email, Mobile message, Push notifications, Custom channels, and Direct mail, with UI support to insert decisioning components directly in message authoring workflows.
* **Which capabilities does the page list as upcoming capabilities?** Channel decisioning, Message optimization, Journey path optimization, and Journey decisioning.
* **Where does Decisioning compute decisions?** The Scalability & performance enhancement moves decision computation from the hub to the edge, reducing latency and improving throughput for high-traffic use cases.
* **Do I need to republish a campaign or journey after changing Decisioning objects?** No. Campaigns and journeys reference the most recently activated Decisioning objects, so activated changes apply without republishing. With legacy Decision management, the decisioning package is cached at publish time, and the campaign or journey must be republished to use updated decision logic.

**Examples:**

* Multi-placement strategy: in Decision management, decision logic is tied to a specific placement (for example, a web or email location); in Decisioning, a single strategy powers both homepage and mobile app.
* Consistent offer attributes: in Decisioning, a marketer defines "discountType" and "offerValue" once and every offer inherits these fields automatically.
* Dynamic AI ranking: in Decisioning, a marketer can adjust weighting (for example, 60% AI conversion score + 40% profit margin) to balance revenue and engagement goals.
* A/B testing strategies: Decision management has no built-in experimentation support; in Decisioning, a team can A/B test whether "AI + business rules" outperforms "priority-based ranking".
* Custom AI metrics: in Decision management, optimization is only against click propensity; in Decisioning, a retailer trains a "likelihood to purchase" model and monitors lift across new vs. known products.
* Content reusability: in Decisioning, updating a header or CTA propagates automatically to hundreds of offers.
* Integrated authoring: in Decisioning, a marketer inserts personalized offers into an email without leaving the message editor.
* Real-time inventory: in Decisioning, a product inventory dataset is used to suppress offers for out-of-stock items in real time.
* Scale performance: in Decision management, decisions are made in the hub with higher latency; in Decisioning, real-time personalization serves millions of incoming requests under 100ms response time.

**Related pages:**

* To learn more about Decisioning: [Get started with Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* For lift measurement in AI models: [Auto-optimization models](/help/using/experience-decisioning/ranking/auto-optimization-model.md)
* For the AI formula builder: [Ranking formulas](/help/using/experience-decisioning/ranking/ranking-formulas.md)
* For the decisioning dashboard: [Report on Decisioning](/help/using/experience-decisioning/cja-reporting.md)
* For sandbox copy: [Copy Journey Optimizer objects between sandboxes](/help/using/configuration/copy-objects-to-sandbox.md)
* For schema-based item catalog management: [Decision items](/help/using/experience-decisioning/items.md)
* For location-agnostic decisioning: [Create email placements](/help/using/experience-decisioning/placements.md)
* For reusable content fragments: [Get started with fragments](/help/using/content-management/fragments.md)
* For consent within Decisioning: [Consent](/help/using/action/consent.md)
* For native messaging channel support: [Code-based experience (code-based/get-started-code-based.md), Web (web/get-started-web.md), Email (email/get-started-email.md), Mobile message (mobile/get-started-mobile.md), Push notifications (push/get-started-push.md), Custom channels (custom-channel/get-started-custom-channel.md), Direct mail](/help/using/direct-mail/get-started-direct-mail.md)
* For Experience Platform dataset lookup: [Use Adobe Experience Platform data](/help/using/data/lookup-aep-data.md)
* For complete Migration Tooling API documentation: [Decisioning Migration API](/help/using/experience-decisioning/decisioning-migration-api.md)
* For how changes to Decisioning objects are activated and used at runtime: [Decisioning activation and runtime behavior](/help/using/experience-decisioning/activation-runtime-behavior.md)
* For Decisioning guardrails and limitations: [Decisioning guardrails and limitations](/help/using/experience-decisioning/decisioning-guardrails.md)
* For the Decisioning FAQ: [Decisioning FAQ](/help/using/experience-decisioning/decisioning-faq.md)

**Personas:**

* **marketer:** Can experiment on offers, aspects of a given offer, and/or ranking methods in Decisioning. Can define JSON or HTML content blocks once and reference them within multiple offer objects. Can insert decisioning components directly in message authoring workflows. The page states that Channel decisioning, Message optimization, Journey path optimization, and Journey decisioning are upcoming capabilities. Where: "Why migrate to Decisioning?".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Analyze dependencies between source and target sandboxes with the Migration Tooling APIs.

+++

<!-- ai-section-version: 1 | source-hash: 2a6b9981 -->
