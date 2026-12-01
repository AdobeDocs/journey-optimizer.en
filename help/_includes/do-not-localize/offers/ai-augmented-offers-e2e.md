---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page presents an end-to-end use case for the legacy Decision Management capability that shows how to configure offers, include them in a decision and use this decision in an email.

**Intents:**

* Define the components to use in offers under Decision Management > Components menu: placements, decision rules, collection qualifiers and, optionally, rankings.
* Create offers with representations, each representation combining a placement and an asset, and give each offer a decision rule and a priority.
* Create a fallback offer with the same representations as the offers and different assets.
* Create a dynamic collection that uses a collection qualifier to select the personalized offers.
* Configure a decision: select the placements, add the collection for each placement, optionally assign a ranking formula to a placement, and select the fallback offer.
* Insert the decision in an email message.

**Glossary:**

* **Placement** *(product-specific)*: Defines where the resulting offer will appear when you define your offer decision.
* **Decision rule** *(product-specific)*: Provides the best offer to a profile in Adobe Experience Platform.
* **Collection qualifier** *(product-specific)*: Previously known as "tags". You can associate it with your offers and use it to group your offers together into a collection.
* **Ranking formula** *(product-specific)*: Rules that determine which offer should be presented first for a given placement, rather than taking into account the priority scores of the offers.
* **Representation** *(product-specific)*: In this use case, each representation of an offer must be a combination of a placement that you created earlier and an asset.
* **Decision** *(product-specific)*: Combines placements with the personalized offers and the fallback offer. The decisioning engine uses this combination to find the best offer for a specific profile.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: collection qualifier — variants: tags (previous name)
* Canonical name: decision — variants: offer decision
* Canonical name: ranking formula — variants: ranking
* Do not confuse: "Decision Management" (the legacy capability that this page covers) ≠ "Decisioning" (the new capability)

**FAQ:**

* **Where are the components used in offers?** Under Decision Management > Components menu.
* **Is a ranking formula required?** No. Creating rankings is optional. You can create a ranking formula if you want to define rules that determine which offer should be presented first for a given placement.
* **How does the decision choose the offer when a ranking formula is assigned to a placement?** If multiple offers are eligible to be presented in this placement, the decision uses the formula to calculate which offer to deliver first.
* **In this example, what is the best offer for a profile based on?** On the priority and decision rule assigned to each offer.
* **Why create a dynamic collection in this example?** To speed up the decision process.
* **Which assets does the fallback offer use?** Appropriate assets that should be different from the ones used in your offers.
* **What if I use the new Decisioning capability?** Refer to the Decisioning use case.

**Examples:**

* Placements in this example: three placements with the following channel and content types: Web - Image, Email - Image and Non-digital - Text.
* Decision rules in this example: two simple rules, Female Customers and Male Customers, configured with the XDM Individual Profile > Person > Gender attribute.
* Collection qualifier in this example: Yoga, used in a dynamic collection to select the four personalized offers.
* Representations in this example: an appropriate image for the Web - Image and Email - Image placements, and custom text for the Non-digital - Text placement.
* Offers in this example: four offers with the same representations but different assets, with different rules and priorities, such as: first offer with the Female Customers rule and priority 25, second offer with the Female Customers rule and priority 15, third offer with the Male Customers rule and priority 25, fourth offer with the Male Customers rule and priority 15.
* This example uses only the priority scores and no ranking formula.

**Related pages:**

* If you are using the new Decisioning capability: [Decisioning use case](/help/using/experience-decisioning/experience-decisioning-uc.md)
* If you are not sure which capability you are using: [Learn about Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* For the detailed steps to create placements: [Create placements](/help/using/offers/offer-library/creating-placements.md)
* For the detailed steps to create rules: [Create decision rules](/help/using/offers/offer-library/creating-decision-rules.md)
* For the detailed steps to create collection qualifiers: [Create collection qualifiers](/help/using/offers/offer-library/creating-tags.md)
* For the detailed steps to create ranking formulas: [Ranking formulas](/help/using/offers/ranking/create-ranking-formulas.md)
* To learn more about eligibility rules and constraints: [eligibility rules and constraints](/help/using/offers/offer-library/add-constraints.md)
* For the detailed steps to create and configure offers: [Create personalized offers](/help/using/offers/offer-library/creating-personalized-offers.md)
* To learn more about representations: [Add representations to an offer](/help/using/offers/offer-library/add-representations.md)
* For the detailed steps to create and configure a fallback offer: [Create fallback offers](/help/using/offers/offer-library/creating-fallback-offers.md)
* For the detailed steps to create a collection: [Create collections](/help/using/offers/offer-library/creating-collections.md)
* For the detailed steps to create and configure a decision: [Create decisions](/help/using/offers/offer-activities/create-offer-activities.md)
* For the detailed steps to assign a ranking formula to a placement: [Configure offers selection in decisions](/help/using/offers/offer-activities/configure-offer-selection.md)
* For the steps to insert the decision into an email message: [Add personalized offers](/help/using/email/add-offers-email.md)

**Personas:**

* **marketer:** Can create placements, decision rules, collection qualifiers and, optionally, rankings under the Decision Management > Components menu. Can create offers with representations, select a placement and an asset for each representation, add a rule and define a priority for each offer. Can create a fallback offer with the same representations as the offers and appropriate assets that should be different from the ones used in the offers. Can create a dynamic collection that uses a collection qualifier to select the personalized offers. Can create a decision, select the placements, select the collection for each placement and select the fallback offer. Can insert the decision in an email message. The page states that each representation must be a combination of a placement that you created earlier and an asset. Where: "Main steps".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Start by creating placements for your offers under the Decision Management > Components menu.
* **Success check:** Your decision is now ready to be used to deliver optimized and personalized offers.

+++

<!-- ai-section-version: 1 | source-hash: 1c4abc07 -->
