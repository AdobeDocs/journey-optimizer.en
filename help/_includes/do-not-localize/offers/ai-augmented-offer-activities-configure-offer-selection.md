---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** In the legacy Decision Management capability, when several offers are eligible for a given placement, you choose how a decision selects the best offer for each profile: by offer priority, by a ranking formula or by AI ranking.

**Intents:**

* Choose the method that selects the best offer for each profile when several offers are eligible for a given placement in a decision.
* Rank the offers of a placement by offer priority.
* Assign a ranking formula to a placement in a decision, by selecting Formula as the ranking method.
* Assign an AI model to a placement in a decision, by choosing to rank offers by AI ranking.

**Glossary:**

* **Offer priority:** The default ranking: when several offers are eligible for a given placement in a decision, the offers with the highest priority are delivered to the customers first. Offers' priority scores are assigned when creating an offer.
* **Ranking formula** *(product-specific)*: A formula that determines which offer should be presented first for a given placement, rather than taking into account the offers' priority scores.
* **AI ranking** *(product-specific)*: A trained model system that automatically ranks offers to display for a given profile, used by selecting an AI model.

**Prerequisites and permissions:**

* To assign a ranking formula to a placement in a decision, the formula has been created.
* To assign an AI model to a placement in a decision, the AI model has been created.

**Terminology:**

* Canonical name: Offer priority — variants: priority, priority scores
* Canonical name: Ranking formula — variants: Formula
* Do not confuse: Decision Management (the legacy capability this page covers) ≠ Decisioning (the new capability)

**FAQ:**

* **Which offer is delivered by default when several offers are eligible for a given placement in a decision?** The offers with the highest priority are delivered to the customers first.
* **Where are the offers' priority scores assigned?** When creating an offer.
* **How does a decision use the ranking formula assigned to a placement?** If multiple offers are eligible to be presented in this placement, the decision uses the selected formula to calculate which offer to deliver first.
* **What does AI ranking do when multiple offers are eligible?** The trained model system determines which offer should be presented first for a given placement.
* **What is displayed when you select an AI model?** All the details of the model are displayed.

**Examples:**

* Ranking formula: boost the priority of all offers where the end date is less than 24 hours from now.
* Ranking formula: boost offers from the "running" category if the profile's point of interest is "running".

**Related pages:**

* For offer selection with the new Decisioning capability: [Create selection strategies](/help/using/experience-decisioning/selection-strategies.md)
* To find out which capability you are using: [Learn about Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* To create a personalized offer: [Create personalized offers](/help/using/offers/offer-library/creating-personalized-offers.md)
* To create a ranking formula: [Ranking formulas](/help/using/offers/ranking/create-ranking-formulas.md)
* To create an AI model: [Create AI models](/help/using/offers/ranking/create-ranking-strategies.md)
* To create a decision or edit an existing one: [Create decisions](/help/using/offers/offer-activities/create-offer-activities.md)
* To add the placements that will contain your offers: [Create placements](/help/using/offers/offer-library/creating-placements.md)
* To add a collection for each placement: [Create collections](/help/using/offers/offer-library/creating-collections.md)

**Personas:**

* **marketer:** Can choose the method that will select the best offer for each profile when configuring a decision: offer priority, ranking formula or AI ranking. Can assign a ranking formula to a placement by selecting Formula as the ranking method, then Add ranking, then the desired formula. Can assign an AI model to a placement by choosing AI ranking from the drop-down list, then Add ranking, then the AI model created. Where: "Configure offers selection in decisions".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Create a decision or edit an existing one.
* **Success check:** The ranking formula is now associated with the placement.
* **Previous:** To create a decision or edit an existing one before assigning a ranking: [Create decisions](/help/using/offers/offer-activities/create-offer-activities.md); To add the placements that will contain your offers: [Create placements](/help/using/offers/offer-library/creating-placements.md)

+++

<!-- ai-section-version: 1 | source-hash: 04a1a6bc -->
