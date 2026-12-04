---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains what Decisioning is, what access it requires, and the key steps to set it up so that the decision engine delivers the most relevant decision items to each individual across your channels.

**Intents:**

* Understand what Decisioning is and in which Adobe Journey Optimizer channels decision items are integrated.
* Get access to Decisioning through a Decisioning related role such as Decision managers.
* Tailor the item catalog with custom attributes, create decision items, and organize decision items in collections.
* Create decision rules and ranking methods, and combine them with collections in selection strategies.
* Create a decision policy and embed it into a journey or campaign.

**Glossary:**

* **Decisioning** *(product-specific)*: Simplifies personalization by offering a centralized catalog of marketing offers known as decision items and a decision engine.
* **Decision engine** *(product-specific)*: Leverages rules and ranking criteria to select and present the most relevant decision items to each individual.
* **Decision items** *(product-specific)*: The marketing offers of the Decisioning catalog. Decision items are integrated into messages and experiences across Adobe Journey Optimizer channels: code-based experience, web, email, mobile messages, push notifications, custom channels, and direct mail for batch decisioning and personalized direct mail exports.
* **Item catalog** *(product-specific)*: The catalog of decision items. You tailor it to your specific requirements by setting up custom attributes in the catalog's schema.
* **Collections** *(product-specific)*: Categorize decision items based on attribute-based rules. Collections are incorporated into selection strategies to determine which collection of decision items should be considered.
* **Decision rules** *(product-specific)*: Used in decision items and/or selection strategies to determine to whom a decision item can be shown.
* **Ranking methods** *(product-specific)*: Applied within selection strategies to determine the priority order for selecting decision items.
* **Selection strategies** *(product-specific)*: Leverage collections, decision rules, and ranking methods to identify the decision items suitable for displaying to profiles.
* **Decision policies** *(product-specific)*: Combine multiple selection strategies to determine the eligible decision items to display to the intended audience. A decision policy is embedded into a journey or campaign (code-based experience, web, email, mobile message, push, custom channels, or direct mail).
* **Decisioning Explainer** *(product-specific)*: A Coworker for Decisioning capability to ask Coworker why an offer was or was not shown to a profile or segment.
* **Decisioning Rule Workflow** *(product-specific)*: A Coworker for Decisioning capability to create, explain, simulate, and optimize rules and ranking formulas conversationally.

**Prerequisites and permissions:**

* Decisioning is only available to users with access to a Decisioning related role such as Decision managers. If you cannot access Decisioning, your permissions must be extended.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP
* Canonical name: Decision items — variants: marketing offers, items
* Do not confuse: "Decisioning" ≠ "Decision management" (Decision management is what you migrate from to Decisioning).

**FAQ:**

* **For which channels are decision policies available?** Decision policies are available to all customers for the Code-based Experience, Web, Email, Push notification, Mobile message, Custom channels, and Direct mail channels.
* **What are the phases of setting up Decisioning?** Five phases: define components (decision item schema, rules, ranking formulas, AI models, and channel configuration); create and manage decision items and group them in collections; configure a selection strategy with a collection, eligibility rules, and ranking; add the selection strategy to a campaign or journey as part of a decision policy; and insert the decision policy in the content, using the decision item attributes.
* **How do I assign the Decision managers role to a user?** In the Permissions product, select Decision managers in the Roles tab, then from the Users tab select Add user, type in or select the user, and select Save. Your user should then receive an email redirecting to your instance.
* **Do profiles that receive a decision count toward a license metric?** Profiles that receive a decision through a journey or campaign count toward your organization's Engageable Profiles license metric, along with profiles engaged through other Journey Optimizer capabilities.

**Related pages:**

* For the code-based experience channel: [code-based experience](/help/using/code-based/get-started-code-based.md)
* For the web channel: [web](/help/using/web/get-started-web.md)
* For the email channel: [Email](/help/using/email/get-started-email.md)
* For the push notification channel: [Push notification](/help/using/push/get-started-push.md)
* For the mobile message channel: [Mobile message](/help/using/mobile/get-started-mobile.md)
* For custom channels: [custom channels](/help/using/custom-channel/get-started-custom-channel.md)
* For the direct mail channel: [Direct mail](/help/using/direct-mail/get-started-direct-mail.md)
* For batch decisioning and personalized direct mail exports: [direct mail](/help/using/experience-decisioning/batch-decisioning-direct-mail.md)
* For an end-to-end use case showing how to create decisions and use them in content experiments with the code-based experience channel: [Use decisioning in a code-based experience with content experiment](/help/using/experience-decisioning/experience-decisioning-uc.md)
* To see how the pieces of Decisioning fit together: [How Decisioning works](/help/using/experience-decisioning/how-decisioning-works.md)
* To configure custom attributes in the item catalog: [Learn how to configure the item catalog](/help/using/experience-decisioning/catalogs.md)
* To create decision items in the user interface: [Learn how to create decision items](/help/using/experience-decisioning/items.md)
* To create decision items with the API: [API documentation](/help/using/experience-decisioning/api-reference/decisions-items/create.md)
* To manage item collections in the user interface: [Learn how to manage item collections](/help/using/experience-decisioning/collections.md)
* To create item collections with the API: [API documentation](/help/using/experience-decisioning/api-reference/items-collections/create.md)
* To create decision rules: [Learn how to create decision rules](/help/using/experience-decisioning/rules.md)
* To create ranking methods: [Learn how to create ranking methods](/help/using/experience-decisioning/ranking/ranking.md)
* To create selection strategies in the user interface: [Learn how to create selection strategies](/help/using/experience-decisioning/selection-strategies.md)
* To create selection strategies with the API: [API documentation](/help/using/experience-decisioning/api-reference/selection-strategies/create.md)
* To work with decision policies: [Learn how to work with decision policies](/help/using/experience-decisioning/create-decision.md)
* To monitor the Engageable Profiles count: [Monitor your Engageable Profiles count](/help/using/audience/license-usage.md)
* For guardrails and limitations: [Guardrails and limitations](/help/using/experience-decisioning/decisioning-guardrails.md)
* For frequently asked questions: [Frequently asked questions](/help/using/experience-decisioning/decisioning-faq.md)
* For email placements: [Email placements](/help/using/experience-decisioning/placements.md)
* For reporting: [Reporting](/help/using/experience-decisioning/cja-reporting.md)
* For troubleshooting: [Troubleshooting](/help/using/experience-decisioning/decisioning-troubleshooting.md)
* For the API reference: [API reference](/help/using/experience-decisioning/api-reference/getting-started.md)
* To use Coworker with Decisioning: [Coworker for Decisioning](/help/using/experience-decisioning/experience-decisioning-coworker-skills.md)
* To build decision policies combining strategies and constraints: [Create decision policies](/help/using/experience-decisioning/create-decision-policy.md)
* To understand the benefits of migrating to Decisioning and use migration tooling APIs: [Migrate from Decision management](/help/using/experience-decisioning/migrate-to-decisioning.md)

**Personas:**

* **marketer:** Can configure custom attributes in the item catalog's schema, create decision items, and organize decision items with collections. Can create decision rules and ranking methods, and build selection strategies that leverage collections, decision rules, and ranking methods. Can create a decision policy and embed it into a journey or campaign for code-based experience, web, email, mobile message, push, custom channels, or direct mail. Where: "Decisioning key steps".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Configure custom attributes by setting them up into the item catalog's schema.
* **Next:** To configure custom attributes in the item catalog as the first key step: [Learn how to configure the item catalog](/help/using/experience-decisioning/catalogs.md); To create decision items to show to your targeted audience as the next key step: [Learn how to create decision items](/help/using/experience-decisioning/items.md)

+++

<!-- ai-section-version: 1 | source-hash: 9c4e087d -->
