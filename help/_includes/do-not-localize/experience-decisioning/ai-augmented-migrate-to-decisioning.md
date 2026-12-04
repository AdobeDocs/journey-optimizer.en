---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Explains the capabilities and benefits that Decisioning offers over the legacy Decision management framework, including activation-based updates that remove the need to republish campaigns or journeys, and introduces the Migration Tooling APIs, so that readers can decide whether to migrate.

**Intents:**

* Decide whether to migrate from Decision management to Decisioning.
* Identify the capabilities and benefits that Decisioning offers over legacy Decision management.
* Understand how decision updates reach live campaigns and journeys in Decisioning compared with legacy Decision management.
* Find the related Journey Optimizer optimization capabilities and their availability (Limited Availability or General Availability).
* Compare Decision management and Decisioning on concrete use cases, such as multi-placement strategy, dynamic AI ranking, or real-time inventory.
* Find out what the Migration Tooling APIs are for and where their complete API documentation is.

**Glossary:**

* **Journey Optimizer Decisioning** *(product-specific)*: an expansion of decisioning functionality; it unifies key workflow concepts for streamlined authoring and management, introduces experimentation into decisioning, and shifts decisioning items into a schema-based approach for dynamic item rendering. The page adds that the next generation decisioning framework and feature set in Adobe Journey Optimizer allows brands to use available data, intelligence, and the context of a customer to determine the best experience for each customer to optimize business value.
* **Decision management** *(product-specific)*: the legacy framework that the page compares Decisioning with.
* **Decisioning package** *(product-specific)*: with legacy Decision management in a campaign or journey, the decisioning package is cached at publish time; the cached version includes eligibility rules, ranking logic, offer collections, included offers. Impact of post-publish changes: updates to rules, ranking, collections, or included offers are not reflected in the live execution, and the campaign or journey must be republished to use updated decision logic, so decision logic and execution assets become tightly coupled at publish time.
* **Activation-based updates** *(product-specific)*: dynamic, activation-based decision management that removes the need to republish journeys or campaigns when decision logic changes. Campaigns and journeys reference the most recently activated decisioning entities, and once a decisioning change is activated, it is automatically respected in all referencing campaigns and journeys.
* **Real-time optimization** *(product-specific)*: one of the key benefits of Decisioning; unitary journey actions evaluate the latest activated logic as each profile arrives, and updates can be activated and reflected in live executions without interruption.
* **Decoupled decisioning and execution** *(product-specific)*: one of the key benefits of Decisioning; Journey Optimizer Decisioning separates the decisioning lifecycle from the campaign and journey publishing lifecycle, which enables faster optimization cycles, reduced operational dependency between teams, and cleaner governance boundaries.
* **Custom metrics** *(product-specific)*: ability to use custom optimization metrics for AI models, which provides reporting interoperability with Customer Journey Analytics and standardizes reporting across both platforms; the integration adds capabilities such as creating simple metrics, publishing audiences, asking ad-hoc questions using Insight Builder, and scheduling reports.
* **Lift measurement** *(product-specific)*: ability to visualize explore vs exploit traffic in AI models, so that marketers and data scientists can quantify how AI exploration improves long-term model performance and discoverability of new winning offers.
* **AI formula builder** *(product-specific)*: ability to apply AI model score outputs to existing formula capabilities, so that marketers can combine AI outputs with deterministic rules and weights.
* **Experimentation** *(product-specific)*: ability to experiment on offers, aspects of a given offer, and/or ranking methods, with controlled experiments on creative, eligibility, and ranking logic to identify high-performing variants.
* **Enhanced reporting** *(product-specific)*: a dashboard documenting the performance of decision items and selection strategies against key elements of the engagement funnel; the out-of-the-box decisioning dashboard shows campaign and journey performance for key KPIs across offer and content delivery, display and click engagement, fallback usage rates, and lift from AI and machine-learning ranking models.
* **Sandbox copy** *(product-specific)*: ability to copy over objects between sandboxes (for example, Dev to Prod), which enables migration of decision logic, offers, and configuration objects between environments.
* **Schema-based item catalog management** *(product-specific)*: ability to define and manage decision items directly to schema-linked datasets, which enables dynamic updates and simplified governance.
* **Location-agnostic decisioning** *(product-specific)*: ability to make decision logic reusable across placements/locations, decoupling decision selection from delivery, so that a single decision model can power multiple placements or surfaces (for example, web, app, email).
* **Reusable content fragments** *(product-specific)*: ability to define JSON or HTML content blocks (for example, titles, headers, footers, CTAs) once and reference them within multiple offer objects.
* **Policy enforcement** *(product-specific)*: business user empowerment to use features like Data Usage Labeling & Enforcement (DULE) and Consent within Decisioning, enabling privacy shield protection across the decisioning workflow; consent policies are only available to organizations with the Adobe Healthcare Shield or Privacy and Security Shield add-on.
* **Native messaging channel support** *(product-specific)*: integrated messaging and decisioning within a single framework across multiple channels, with UI support that allows users to insert decisioning components directly in message authoring workflows.
* **Experience Platform dataset lookup** *(product-specific)*: Limited Availability; ability to upload and reference Adobe Experience Platform datasets directly within offer selection rules, ranking, and personalized offer content.
* **Scalability & performance** *(product-specific)*: architectural enhancement that moves decision computation from the hub to the edge, significantly reducing latency and improving throughput for high-traffic use cases.
* **Channel optimization** *(product-specific)*: Limited Availability; ability to add several outbound channels (Email, Push, and Mobile message) to one journey or campaign action, so that Journey Optimizer delivers through the best channel for each customer, using manual ranking, customer preference, or AI model-based ranking.
* **Content optimization** *(product-specific)*: ability to deliver the best-performing content with targeting, experimentation, or both, in campaigns and journeys; creating targeting rules from the Rules menu is in Limited Availability.
* **Journey path optimization** *(product-specific)*: ability to use the Optimize activity to create journey paths based on experimentation, targeting rules, or conditions; path experimentation and path targeting are in General Availability.
* **Journey arbitration** *(product-specific)*: Limited Availability; ability to rank journeys with formulas or AI models when a profile qualifies for more journeys than the caps allow; ranking formulas and AI models require the Decisioning add-on.
* **Migration Tooling APIs** *(product-specific)*: a comprehensive set of APIs available to migrate Decision management entities to Decisioning; they enable seamless migration between sandboxes with automated dependency resolution and rollback capabilities, and allow you to analyze dependencies between source and target sandboxes, migrate at different scopes (sandbox, offer, or decision level), and rollback migrations if issues are discovered.

**Applicability:**

* With legacy Decision management, the impact of post-publish changes described in the Decisioning package entry applies to scheduled or recurring campaigns, triggered campaigns, and real-time journeys.
* With Decisioning, caching at publish time does not apply (the page states "Not applicable—no caching at publish time").
* Native messaging channel support applies to Code-based experience, Web, Email, Mobile message, Push notifications, Custom channels, and Direct mail.
* Channel optimization applies to Email, Push, and Mobile message.
* Decisioning requires the Decisioning add-on. Users need a Decisioning-related role, such as Decision managers, to access it.

**Terminology:**

* Canonical name: Journey Optimizer Decisioning — variants: Decisioning (short form used in the page title and headings)
* Canonical name: Decision management — variants: legacy Decision management, legacy Decision management framework, Decision Management (capitalized in the header of the Example use cases table)
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform
* Canonical name: Customer Journey Analytics — Acronym: CJA
* Canonical name: Data Usage Labeling & Enforcement — Acronym: DULE
* Canonical name: Mobile message (channel) — variants: SMS
* Do not confuse: "Decision management" (the legacy framework) ≠ "Decisioning" (Journey Optimizer Decisioning).
* Do not confuse: "publish" and "republish" (the campaign and journey publishing lifecycle) ≠ "activate" and "activation" (the decisioning lifecycle).
* Do not confuse: "Sandbox copy" ≠ "Migration Tooling APIs".
* Do not confuse: "Channel optimization" ≠ "Native messaging channel support".
* Do not confuse: "Journey arbitration" ≠ "Journey path optimization".

**FAQ:**

* **Do campaigns or journeys need to be republished when decision logic changes?** With Decisioning, no republication is required: once a decisioning change is activated, it is automatically respected in all referencing campaigns and journeys. With legacy Decision management, the campaign or journey must be republished to use updated decision logic.
* **What is cached at publish time with legacy Decision management?** The decisioning package, whose cached version includes eligibility rules, ranking logic, offer collections, and included offers. Decisioning entities are not cached at publish time.
* **What are the key benefits of Decisioning?** The page names No republishing required, Real-time optimization, Operational agility, Reduced risk of outdated offers, and Decoupled decisioning and execution. It also lists capabilities under AI and machine learning capabilities, Experimentation, Enhanced reporting, and Operational efficiency.
* **What can the Migration Tooling APIs do?** They allow you to analyze dependencies between source and target sandboxes, migrate at different scopes (sandbox, offer, or decision level), and rollback migrations if issues are discovered.
* **Which channels are listed under Native messaging channel support?** Code-based experience, Web, Email, Mobile message, Push notifications, Custom channels, and Direct mail.
* **Which related optimization capabilities does the page list?** Channel optimization (Limited Availability), Content optimization (creating targeting rules from the Rules menu is in Limited Availability), Journey path optimization (path experimentation and path targeting are in General Availability), and Journey arbitration (Limited Availability).
* **What does Decisioning require?** The Decisioning add-on and a Decisioning-related role, such as Decision managers.

**Examples:**

* **Multi-placement strategy:** Decision management ties decision logic to a specific placement (for example, web or email location); with Decisioning, a single strategy powers both homepage and mobile app.
* **Consistent offer attributes:** with Decision management, each offer manages its own attributes manually, with no schema-level consistency; with Decisioning, a marketer defines "discountType" and "offerValue" once and every offer inherits these fields automatically.
* **Dynamic AI ranking:** with Decision management, rankings rely solely on model output or static rules; with Decisioning, a marketer can adjust weighting (for example, 60% AI conversion score + 40% profit margin) to balance revenue and engagement goals.
* **A/B testing strategies:** Decision management has no built-in experimentation support; with Decisioning, a team can A/B test whether "AI + business rules" outperforms "priority-based ranking".
* **Custom AI metrics:** Decision management optimizes only against click propensity, with no visibility into model exploration or lift; with Decisioning, a retailer trains a "likelihood to purchase" model and monitors lift across new vs. known products.
* **Content reusability:** with Decision management, each offer stores full content independently; with Decisioning, updating a header or CTA propagates automatically to hundreds of offers.
* **Integrated authoring:** with Decision management, decisioning and messaging live in separate frameworks with limited integration; with Decisioning, a marketer inserts personalized offers into an email without leaving the message editor.
* **Privacy compliance:** Decision management requires manual coordination with engineering and data teams for enforcement; with Decisioning, a marketer builds an offer rule knowing that consent preferences automatically exclude certain profiles.
* **Real-time inventory:** Decision management uses static data, with limited flexibility to use external or contextual datasets; with Decisioning, use a product inventory dataset to suppress offers for out-of-stock items in real time.
* **Scale performance:** with Decision management, decisions are made in the hub with higher latency; with Decisioning, real-time personalization for millions of incoming requests under 100ms response time.

**Related pages:**

* To get started with Decisioning, the next generation decisioning framework and feature set in Adobe Journey Optimizer: [Get started with Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* To learn more about lift measurement in AI models: [Monitor your AI models](/help/using/experience-decisioning/ranking/ai-model-observability.md)
* To learn more about the AI formula builder: [Ranking formulas](/help/using/experience-decisioning/ranking/ranking-formulas.md)
* To learn more about the decisioning dashboard described under Enhanced reporting: [Report on Decisioning](/help/using/experience-decisioning/cja-reporting.md)
* To learn more about copying objects between sandboxes: [Copy Journey Optimizer objects between sandboxes](/help/using/configuration/copy-objects-to-sandbox.md)
* To learn more about defining and managing decision items in schema-linked datasets: [Decision items](/help/using/experience-decisioning/items.md)
* To learn more about reusing decision logic across placements: [Create email placements](/help/using/experience-decisioning/placements.md)
* To learn more about defining JSON or HTML content blocks once and referencing them within multiple offer objects: [Get started with fragments](/help/using/content-management/fragments.md)
* For details on how activation works: [Decisioning activation and runtime behavior](/help/using/experience-decisioning/activation-runtime-behavior.md)
* To use Consent within Decisioning (Policy enforcement): [Consent](/help/using/action/consent.md)
* For the Code-based experience channel listed under Native messaging channel support: [Code-based experience](/help/using/code-based/get-started-code-based.md)
* For the Web channel listed under Native messaging channel support: [Web](/help/using/web/get-started-web.md)
* For the Email channel listed under Native messaging channel support: [Email](/help/using/email/get-started-email.md)
* For the Mobile message channel listed under Native messaging channel support: [Mobile message](/help/using/mobile/get-started-mobile.md)
* For the Push notifications channel listed under Native messaging channel support: [Push notifications](/help/using/push/get-started-push.md)
* For the Custom channels listed under Native messaging channel support: [Custom channels](/help/using/custom-channel/get-started-custom-channel.md)
* For the Direct mail channel listed under Native messaging channel support: [Direct mail](/help/using/direct-mail/get-started-direct-mail.md)
* To upload and reference Adobe Experience Platform datasets within offer selection rules, ranking, and personalized offer content: [Use Adobe Experience Platform data](/help/using/data/lookup-aep-data.md)
* For complete API documentation of the Migration Tooling APIs, including authentication, endpoints, request/response examples, and step-by-step workflows: [Decisioning Migration API](/help/using/experience-decisioning/decisioning-migration-api.md)
* For Channel optimization: [Channel optimization](/help/using/building-journeys/channel-optimization.md)
* For Content optimization: [Get started with content optimization](/help/using/content-management/gs-message-optimization.md)
* For Journey path optimization: [Get started with the Optimize activity](/help/using/building-journeys/optimize.md)
* For Journey arbitration with formulas: [Use formulas to rank journeys](/help/using/conflict-prioritization/journey-ranking-formulas.md)
* For Journey arbitration with AI models: [Use AI models to rank journeys](/help/using/conflict-prioritization/journey-ai-models.md)
* For Decisioning guardrails and limitations: [Decisioning guardrails and limitations](/help/using/experience-decisioning/decisioning-guardrails.md)
* For frequently asked questions about Decisioning: [Decisioning FAQ](/help/using/experience-decisioning/decisioning-faq.md)

**Personas:**

* **marketer:** Can update decision rules, modify ranking methods, adjust collections, and add or remove decision items in Decisioning without coordinating campaign or journey republish cycles. Can run controlled experiments on creative, eligibility, and ranking logic, and combine AI outputs with deterministic rules and weights. Can define JSON or HTML content blocks once, reference them within multiple offer objects, and insert decisioning components directly in message authoring workflows. The page lists the related optimization capabilities (Channel optimization, Content optimization, Journey path optimization, and Journey arbitration) with their availability. Where: "Why migrate to Decisioning?".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Compare Decision management and Decisioning in the table under Example use cases to decide whether to migrate.
* **Success check:** Once a decisioning change is activated, it is automatically respected in all referencing campaigns and journeys, with no republication required.
* **Previous:** To get started with Decisioning, the next generation decisioning framework and feature set in Adobe Journey Optimizer: [Get started with Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* **Next:** For complete API documentation of the Migration Tooling APIs, including authentication, endpoints, request/response examples, and step-by-step workflows: [Decisioning Migration API](/help/using/experience-decisioning/decisioning-migration-api.md); For details on how activation works: [Decisioning activation and runtime behavior](/help/using/experience-decisioning/activation-runtime-behavior.md)

+++

<!-- ai-section-version: 1 | source-hash: eb42b5a5 -->
