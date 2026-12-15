---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Journey Optimizer allows you to combine targeting and experiments within a single journey or campaign to create more sophisticated strategies.

**Intents:**

* Combine targeting and experimentation within a single journey or campaign.
* Create a content experiment for each targeting rule and define specific content for each variant of that experiment.
* Define specific content for each variant of each action when the journey or campaign has more than one inbound action.
* Run a different test for each targeted group in the same journey or campaign.

**Glossary:**

* **Combining targeting and experimentation** *(product-specific)*: using targeting to create several variants and, for each variant, using experimentation to further optimize each content. Experiments are specific to each targeting rule and do not span across targeting variants.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer

**FAQ:**

* **Do experiments span across targeting variants?** No. When you combine targeting and experimentation, experiments are specific to each targeting rule and do not span across variants.
* **Once the experimentation is defined for the first targeting rule, does it apply to the other targeting rules?** No. It applies only to the first targeting rule. You proceed similarly for the other targeting rules, and design the corresponding content for each variant.
* **What happens if I added more than one inbound action to my journey or campaign?** The same combination of targeting and experiment applies to each action. However, you need to define specific content for each variant of each action.
* **Which content variations are users assigned once the journey or campaign is live?** Users from each targeted group are randomly assigned the different content variations defined for the group they belong to.

**Examples:**

* Combining targeting and experimentation: test a '50% off promotion' versus a '$50 gift card' for customers in the USA, and run a different test for customers in Europe, such as 'free shipping on orders over €50' versus '20% off their next purchase'.

**Related pages:**

* To create a journey or a campaign where you define several targeting rules: [Use targeting in message optimization](/help/using/content-management/optimization-targeting.md)
* To design and configure your content experiment: [Create a Content Experiment](/help/using/content-management/content-experiment.md)
* To activate your campaign: [Review and activate an Action campaign](/help/using/campaigns/review-activate-campaign.md)

**Personas:**

* **marketer:** Can create a journey or a campaign that defines several targeting rules, then create an experiment for the first targeting rule. Can design and configure the content experiment, which applies only to the first targeting rule once defined. Can select Edit content in the Actions tab and define specific content for each variant of the experiment. Can proceed similarly for the other targeting rules, then save the changes and activate the journey or campaign. The page states that with more than one inbound action, the combination applies to each action, yet each action's variants need specific content. Where: "Combine targeting and experimentation".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Create a journey or a campaign where you define several targeting rules.
* **Success check:** Once the journey or campaign is live, users from each targeted group are randomly assigned the different content variations defined for the group they belong to.
* **Next:** To activate the journey or campaign after saving the changes: [activate](/help/using/campaigns/review-activate-campaign.md)

+++

<!-- ai-section-version: 1 | source-hash: 9af391c9 -->
