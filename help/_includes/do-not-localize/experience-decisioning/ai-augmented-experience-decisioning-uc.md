---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This use case presents the steps needed to use Decisioning with the Journey Optimizer code-based channel, from building selection strategies to running a content experiment in a code-based experience campaign.

**Intents:**

* Build a selection strategy that uses Offer priority as the ranking method, after creating decision items and a collection.
* Build a selection strategy that uses Formula as the ranking method, after creating decision items and a collection.
* Create a campaign with the Code-base experience action and select Create experiment from the campaign summary page to configure a content experiment.
* In the code editor of a treatment, add a decision policy and select a selection strategy in the Strategy sequence section.
* Track how the campaign treatments are performing with the experimentation campaign report, then interpret the results of the experiment.

**Glossary:**

* **Priority (decision item)** *(product-specific)*: The value set on a decision item compared to others. If a profile qualifies for multiple items, a higher priority grants the item precedence over others.
* **Offer priority** *(product-specific)*: A ranking method of a selection strategy. If multiple offers are eligible for the strategy, the Decisioning engine uses the value set as Priority in the offer(s).
* **Formula** *(product-specific)*: A ranking method of a selection strategy that uses a specific calculated score to determine which eligible offer to deliver.
* **Eligibility (decision item)** *(product-specific)*: Audiences or rules that restrict a decision item to specific profiles only, and capping rules that define the maximum number of times an offer can be presented.
* **Collection** *(product-specific)*: The element where decision items are included; a selection strategy uses the collection that contains the offers to consider.

**Guardrails:**

* The priority of a decision item is an integer data type. All attributes that are integer data types should contain integer values (no decimals).

**Applicability:**

* Code-based experience channel: the legacy Decision management capability does not apply (it is not supported with the code-based experience channel).

**Terminology:**

* Canonical name: Code-based experience — variants: code-based channel, code-based experience channel
* Canonical name: Offer priority — variants: priority (as the ranking method)

**FAQ:**

* **Is the legacy Decision management capability supported with the code-based experience channel?** No. The legacy Decision management capability is not supported with the code-based experience channel.
* **Can you use single decision items without a selection strategy?** Yes. You can create single decision items without having to run through a selection strategy, and the priority set for each item applies. In the Strategy sequence section, you can select Decision item to add single items.
* **What happens when you select Insert policy?** The code corresponding to the decision policy is added. You can then add the attributes you want to the code, including profile attributes.
* **How do you add Treatment B to the content experiment?** Go back to the content edition window, select the + button to add Treatment B, select it and select Edit code.
* **What can you do if the result of the experiment is conclusive?** You can push the treatment with the best performing ranking to all your customers, or create a new campaign using the selection strategy where the best performing ranking method is replicated.

**Examples:**

* Decisioning use case in a code-based experience: you are unsure if a specific ranking formula will perform better than the pre-assigned offer priorities. To measure which one performs best for your target audience, you create a campaign using Content experiment with two delivery treatments: the first treatment uses priority as the ranking method, and the second treatment uses a formula as the ranking method.

**Related pages:**

* To configure the content experiment of the campaign: [Content experiment](/help/using/content-management/content-experiment.md)
* For implementation details on testing and deduplication when using decisioning in code-based experiences: [Deduplication of decision items in code-based implementations](/help/using/code-based/code-based-decisioning-implementations.md)
* To create a decision item and set its eligibility and capping rules: [Decision items](/help/using/experience-decisioning/items.md)
* To create a collection where decision items are included: [collection](/help/using/experience-decisioning/collections.md)
* To create a selection strategy and choose its ranking method: [selection strategy](/help/using/experience-decisioning/selection-strategies.md)
* To create a campaign with the Code-base experience action and use the code editor: [Create code-based experiences](/help/using/code-based/create-code-based.md)
* To add a decision policy and select a selection strategy: [Get started with decisions policies](/help/using/experience-decisioning/create-decision.md)
* To publish the campaign: [publish your code-based-experience campaign](/help/using/code-based/publish-code-based.md)
* To track how the campaign treatments are performing: [experimentation campaign report](/help/using/reports/campaign-global-report-cja-experimentation.md)
* To interpret the results of the experiment: [Get started with content experiment](/help/using/content-management/get-started-experiment.md)

**Personas:**

* **marketer:** Can build one selection strategy with Offer priority as the ranking method and another with Formula, after creating decision items and a collection. Can create a campaign with the Code-base experience action and select Create experiment from the campaign summary page to configure a content experiment. Can add a decision policy in the code editor of each treatment and select a selection strategy in the Strategy sequence section. Can track how the campaign treatments are performing with the experimentation campaign report, then interpret the results of the experiment. The page states that the legacy Decision management capability is not supported with the code-based experience channel. Where: "Build a code-based experience campaign".

**Onboarding:**

* **Level:** Intermediate, Experienced
* **First minimal step:** Create a decision item, then set its Priority compared to other decision items.
* **Next:** Publish the code-based experience campaign once the decision policies of both treatments are saved: [publish your code-based-experience campaign](/help/using/code-based/publish-code-based.md); After running the experiment, track how the campaign treatments are performing: [experimentation campaign report](/help/using/reports/campaign-global-report-cja-experimentation.md)

+++

<!-- ai-section-version: 1 | source-hash: 088ec835 -->
