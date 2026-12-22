---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Federated Audience Composition in Adobe Journey Optimizer queries a data warehouse for data or profile attributes to compose federated audiences, which you can then select in journeys and campaigns like any other audience.

**Intents:**

* Enrich audiences for deeper personalization with data from an enterprise data warehouse and trusted partners.
* Compose audiences from data warehouse data or profile attributes while leaving sensitive data in the warehouse and avoiding data duplication.
* Select a federated audience in a journey or a campaign, like any other audience.
* Use a federated audience in Read audience and Condition activities of a journey.

**Glossary:**

* **Federated Audience Composition** *(product-specific)*: A capability available in Adobe Journey Optimizer that can query a data warehouse for data or profile attributes to use in composing audiences. The data can include both profile-based data and non-profile data.
* **Federated audience** *(product-specific)*: An audience created using Federated Audience Composition. After you run the composition, the federated audience is saved in Adobe Experience Platform as an external audience.

**Guardrails:**

* A federated audience is static: its members stay the same until the next composition run.
* The identity namespace of a federated audience must match the journey namespace.
* Preview and proof are not supported for federated audiences.
* Incremental read is not functionally supported for federated audiences.

**Prerequisites and permissions:**

* Federated audiences require the Federated Audience Composition add-on.

**Applicability:**

* Applies: journeys and campaigns, where a federated audience can be selected like any other audience.
* Applies: Read audience and Condition activities in journeys.
* Does not apply: Audience Qualification activities in journeys.

**Terminology:**

* Canonical name: Federated Audience Composition — Acronym: FAC
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer

**FAQ:**

* **What is a federated audience?** An audience created using Federated Audience Composition. After the composition runs, it is saved in Adobe Experience Platform as an external audience.
* **Can I use a federated audience in journeys and campaigns?** Yes. You can select a federated audience in journeys and campaigns, like any other audience.
* **Which journey activities can use a federated audience?** Read audience and Condition activities. A federated audience cannot be used in Audience Qualification activities.
* **When do the members of a federated audience change?** A federated audience is static. Its members stay the same until the next composition run.
* **Does Federated Audience Composition copy sensitive data out of the data warehouse?** No. It leaves sensitive data in the warehouse and avoids data duplication.
* **Can I preview or proof with a federated audience?** No. Preview and proof are not supported.

**Examples:**

* A quick-service restaurant group could use Federated Audience Composition to enrich profiles of customers that recently placed orders online with each customer's preferred restaurant location. This enables the restaurant group to send customers offers that can be used at those preferred locations.

**Related pages:**

* For audience guardrails, including the activities that support federated audiences: [Audience activation in Journey Optimizer](/help/using/audience/target-audiences.md)
* For incremental read: [Learn more about incremental read](/help/using/building-journeys/read-audience.md)

**Personas:**

* **marketer:** Can select a federated audience in journeys and campaigns, like any other audience. Can use a federated audience in Read audience and Condition activities in journeys, but not in Audience Qualification activities. The page states that a federated audience is static, and its members stay the same until the next composition run. Where: "Use federated audiences in journeys and campaigns".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Select a federated audience in a journey or a campaign, like any other audience.

+++

<!-- ai-section-version: 1 | source-hash: d9ca4fa9 -->
