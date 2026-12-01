---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page presents the key steps to create, configure and manage offers in the legacy Decision Management capability, and to use them in a decision.

**Intents:**

* Create the components used in offers: placements, decision rules, collection qualifiers and, optionally, a ranking formula.
* Create offers and configure their content and properties.
* Create fallback offers to display when customers are not eligible for any of the selected offers.
* Create a collection that includes the personalized offers you created, to use them in a decision.
* Create a decision and configure it by selecting the placements and, for each placement, a collection and a fallback.
* Assign a ranking formula or AI ranking to a placement when configuring the decision, if needed.

**Glossary:**

* **Placement** *(product-specific)*: A container that is used to showcase your offers.
* **Decision rule** *(product-specific)*: Specifies the conditions under which the offers are presented.
* **Collection qualifier** *(product-specific)*: Associated to the offers, it allows you to easily organize and search them in the library.
* **Ranking formula** *(product-specific)*: Defines rules that determine which offer should be presented first for a given placement, rather than taking into account the offers' priority scores.
* **Fallback offer** *(product-specific)*: The last resort offer to display if customers are not eligible for any of the selected offers.
* **Collection** *(product-specific)*: Includes the personalized offers you created, so that you can use them in a decision.
* **Decision** *(product-specific)*: Combines placements with the personalized offers and the fallback offers. The decisioning engine uses this combination to find the best offer for a specific profile.

**Guardrails:**

* When you personalize offer content (representations), only certain functions are supported.

**Prerequisites and permissions:**

* Before starting to create offers, you must define several components that you will use in your offers: placements, decision rules and collection qualifiers.

**Terminology:**

* Canonical name: Collection qualifiers — variants: tags (previous name)
* Do not confuse: "Decision Management" (the legacy capability this page covers) ≠ "Decisioning" (the new capability).

**FAQ:**

* **Which capability does this page cover?** The legacy Decision Management capability. If you are using the new Decisioning capability, refer to Get started with Decisioning.
* **What were collection qualifiers previously known as?** Tags.
* **What is a ranking formula used for?** To define rules that determine which offer should be presented first for a given placement, rather than taking into account the offers' priority scores.
* **When is a fallback offer displayed?** A fallback offer is the last resort offer to display if customers are not eligible for any of the selected offers.
* **What do I select when configuring a decision?** Select the placements, and for each placement, select a collection and a fallback.
* **Can I assign a ranking to a placement in a decision?** Yes. If needed, you can assign a ranking formula or AI ranking to a placement when configuring the decision.

**Examples:**

* Placement: you can create a placement that is dedicated to offers in the image format only, and situated at the top of your messages.

**Related pages:**

* If you are using the new Decisioning capability: Get started with Decisioning (experience-decisioning/gs-experience-decisioning.md)
* To find out which capability you are using: Compare Decision management and Decisioning (experience-decisioning/gs-decision.md)
* For a full end-to-end example of configuring offers, using them in a decision and leveraging this decision in an email: Use personalized offers in an email (offers/offers-e2e.md)
* To create placements: Create placements (offers/offer-library/creating-placements.md)
* To create decision rules: Create decision rules (offers/offer-library/creating-decision-rules.md)
* To create collection qualifiers: Create collection qualifiers (offers/offer-library/creating-tags.md)
* To create a ranking formula: create a ranking formula (offers/ranking/create-ranking-formulas.md)
* To create offers and configure their content and properties: Create offers (offers/offer-library/creating-personalized-offers.md)
* For the functions supported when you personalize offer content: Supported functions in the personalization editor (offers/offer-library/personalization-editor-supported-functions.md)
* To create fallback offers: Create fallback offers (offers/offer-library/creating-fallback-offers.md)
* To create a collection: Create a collection (offers/offer-library/creating-collections.md)
* To create a decision: Create a decision (offers/offer-activities/create-offer-activities.md)
* To configure the decision: Configure the decision (offers/offer-activities/create-offer-activities.md)
* To assign a ranking formula to a placement: assign a ranking formula (offers/offer-activities/configure-offer-selection.md)
* To assign AI ranking to a placement: AI ranking (offers/offer-activities/configure-offer-selection.md)

**Personas:**

* **marketer:** Can create placements, decision rules and collection qualifiers, and optionally a ranking formula, before starting to create offers. Can create offers and configure their content and properties, create fallback offers, and create a collection to include the personalized offers. Can create a decision and configure it by selecting the placements, and for each placement, a collection and a fallback. The page states that before starting to create offers, you must define several components that you will use in your offers. Where: "Create and manage offers".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Create placements, which are containers that will be used to showcase your offers.

+++

<!-- ai-section-version: 1 | source-hash: cb7c7b43 -->
