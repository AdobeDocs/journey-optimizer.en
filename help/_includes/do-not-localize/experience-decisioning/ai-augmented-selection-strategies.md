---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Explains how to access, create and manage reusable selection strategies, including how to restrict the selection of offers and choose a ranking method, so a decision policy can determine the best offers to present to each profile.

**Intents:**

* Find the selection strategies created so far under **Decisioning** > **Strategy setup** > **Selection strategies**, filter them by ranking method, and edit a selection strategy or its collection.
* Create a selection strategy that is ready to be used in a decision policy.
* Restrict the selection of offers for a selection strategy with the **Eligibility** field.
* Choose the ranking method that selects the best offer for each profile when several offers are eligible.

**Glossary:**

* **Selection strategy** *(product-specific)*: A selection strategy is reusable and consists of a collection associated with an eligibility constraint and a ranking method, to determine the offers to be shown when selected in a decision policy.
* **Collection** *(product-specific)*: The collection that contains the offers to consider; it is selected when creating a selection strategy.
* **Eligibility constraint** *(product-specific)*: Restricts the selection of offers for a selection strategy. It is set with the **Eligibility** field: select **Audiences** to restrict the selection of the offers to the members of an Experience Platform audience, or use the **Decision rule** option to add a selection constraint with a decision rule.
* **Ranking method** *(product-specific)*: The method that selects the best offer for each profile when several offers are eligible for a given selection strategy. You can rank offers by Offer priority, Formula or AI ranking.
* **Offer priority** *(product-specific)*: By default, when several offers are eligible in a decision policy, the items with the highest priority will be delivered to the customers first. Offers' priority scores are assigned when creating a decision item.
* **Ranking formula** *(product-specific)*: A formula, created in Journey Optimizer, that determines which offer should be presented first for a given placement. Once created, it can be used in a selection strategy; if multiple offers are eligible, the decision will use the selected formula to calculate which offer to deliver first.
* **AI ranking** *(product-specific)*: A trained model system that automatically ranks offers to display for a given profile, used by selecting an AI model. Once an AI model has been created, it can be used in a selection strategy; if multiple offers are eligible, the trained model system will determine which offer should be presented first for this selection strategy.

**Guardrails:**

* Currently only the default **Offers** catalog is available.
* Currently the Lift Measurement report is only available for the Personalized optimization AI model.

**Terminology:**

* Canonical name: selection strategy — variants: strategy
* Canonical name: ranking method — option labels: Offer priority, Formula (section heading: Ranking formula), AI ranking (AI model in the creation step)
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform
* Do not confuse: "Offer priority" ≠ "Formula" or "AI model": the Offer priority method uses the value defined in the offers, whereas Formula or AI model is selected to use a specific calculated score to choose which eligible offer to deliver.

**FAQ:**

* **What is a selection strategy?** A selection strategy is reusable and consists of a collection associated with an eligibility constraint and a ranking method, to determine the offers to be shown when selected in a decision policy.
* **How do I restrict the selection of offers for a selection strategy?** Use the **Eligibility** field. Select **Audiences** to restrict the selection of the offers to the members of an Experience Platform audience, or use the **Decision rule** option to add a selection constraint with a decision rule.
* **Which ranking methods can I choose?** You can rank offers by Offer priority, Formula or AI ranking. By default, if multiple offers are eligible for this strategy, the Offer priority method uses the value defined in the offers.
* **Can I use a ranking formula or an AI model in a selection strategy?** Yes. Once a ranking formula is created, you can use it in a selection strategy. Once an AI model has been created, you can use it in a selection strategy.
* **Which catalog is available?** Currently only the default **Offers** catalog is available.
* **For which AI model is the Lift Measurement report available?** Currently the Lift Measurement report is only available for the Personalized optimization AI model.

**Examples:**

* Ranking formula: boost the priority of all offers where the end date is less than 24 hours from now.
* Ranking formula: boost offers from the "running" category if the profile's point of interest is "running".

**Related pages:**

* When a created selection strategy is ready to be used: [decision policy](/help/using/experience-decisioning/create-decision.md)
* When selecting the collection that contains the offers to consider: [collection](/help/using/experience-decisioning/collections.md)
* When restricting the selection of offers to the members of an Experience Platform audience: [About Adobe Experience Platform audiences](/help/using/audience/about-audiences.md)
* When adding a selection constraint with a decision rule: [Build rules](/help/using/experience-decisioning/rules.md)
* When creating a decision item: [decision item](/help/using/experience-decisioning/items.md)
* To create a ranking formula: [Ranking formulas](/help/using/experience-decisioning/ranking/ranking-formulas.md)
* To create an AI model: [Create AI models](/help/using/experience-decisioning/ranking/create-ai-models.md)
* For the Lift Measurement report: [Monitor your AI models](/help/using/experience-decisioning/ranking/ai-model-observability.md)
* For the Personalized optimization AI model: [Personalized optimization](/help/using/experience-decisioning/ranking/personalized-optimization-model.md)

**Personas:**

* **marketer:** Can create reusable selection strategies that pair a collection with an eligibility constraint and a ranking method, for use in a decision policy. Can go to Decisioning > Strategy setup > Selection strategies and use the available filters to retrieve strategies according to the ranking method. Can edit a selection strategy by selecting its name, or edit a collection directly by selecting the icon next to the collection name. Can select Create selection strategy from the Selection strategies inventory, add a name, and select the collection that contains the offers to consider. Can use the Eligibility field and select Audiences to restrict the selection of the offers to the members of an Experience Platform audience. Can use the Decision rule option and select a rule to add a selection constraint with a decision rule. Can rank offers by Offer priority, Formula or AI ranking when several offers are eligible for a given selection strategy. Can choose the Offer priority method, which by default uses the value defined in the offers when multiple offers are eligible for the strategy. Can create ranking formulas that determine which offer should be presented first for a given placement, and use them in a selection strategy. Can use ranking formulas, for example, to boost the priority of all offers where the end date is less than 24 hours from now. Can use a trained model system that automatically ranks offers to display for a given profile by selecting an AI model. The page states that currently only the default Offers catalog is available. The page states that currently the Lift Measurement report is only available for the Personalized optimization AI model. Where: "Create a selection strategy".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** From Decisioning > Strategy setup > Selection strategies, select Create selection strategy.
* **Success check:** After you select Create, the selection strategy is ready to be used in a decision policy.
* **Previous:** To create a ranking formula that you can use in a selection strategy once it is created: [Ranking formulas](/help/using/experience-decisioning/ranking/ranking-formulas.md); To create an AI model that you can use in a selection strategy once it has been created: [Create AI models](/help/using/experience-decisioning/ranking/create-ai-models.md)
* **Next:** Once you select Create, the selection strategy is ready to be used in a decision policy: [decision policy](/help/using/experience-decisioning/create-decision.md)

+++

<!-- ai-section-version: 1 | source-hash: 7d1f1f79 -->
