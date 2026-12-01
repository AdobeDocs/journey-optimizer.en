---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** How to create offer decision rules in the legacy Decision Management capability, and the limitations to be aware of when working with decision rules.

**Intents:**

* Create a decision rule from the Rules tab with Create rule, giving it a name and a description.
* Build the conditions of a decision rule with the Adobe Experience Platform Segment Builder.
* Update the estimated profiles shown in the Audience properties pane with Refresh estimate.
* Select a created decision rule in the Rules list to display its properties, and edit or delete it.
* Check the limitations of decision rules for edge decisioning and batch decisioning.

**Glossary:**

* **Decision rule** *(product-specific)*: an offer decision rule, based on data available in Adobe Experience Platform, that determines to whom an offer can be shown.
* **Segment Builder** *(product-specific)*: the Adobe Experience Platform tool available to help you build the conditions of a decision rule. The Segment Builder provided to create decision rules presents some specificities compared to the one used with the Segmentation service.
* **Audience properties pane** *(product-specific)*: the pane that displays information on the estimated profiles belonging to the audience as you add and configure fields in the workspace.

**Guardrails:**

* Edge decisioning uses the edge profile, which does not store events, so any rule used in an edge decision will be invalid.
* Batch decisioning uses profile snapshot data, which does not include experience events. Eligibility conditions that depend on experience events may not be met during batch processing, so offers that depend on those conditions may not qualify. Use profile attributes or audiences for batch decisioning.
* When creating a decision rule, looking back into a previous period of time is not supported (for example, an experience event that occurred within the last month as a component of the rule). Any attempt to include a lookback period during rule creation triggers an error when saving the rule.
* Profile estimates are unavailable when rule parameters include data not in the profile, such as context data (for example, an eligibility rule that requires the current weather to be ≥80 degrees).
* Event-based offers are currently not supported in Journey Optimizer. A decision rule based on an event cannot be leveraged in an offer.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: experience events — variants: xEvents
* Do not confuse: "Decision Management" (the legacy capability whose decision rules this page covers) ≠ "Decisioning" (the new capability, whose rules are covered in Build rules).

**FAQ:**

* **Where is the list of created decision rules?** The list of created decision rules is accessible in the Components menu. Once a rule is created, it displays in the Rules list.
* **Can a decision rule look back into a previous period of time?** No. Looking back into a previous period of time is not supported, and any attempt to include a lookback period triggers an error when saving the rule.
* **Why are profile estimates unavailable for my decision rule?** Profile estimates are unavailable when rule parameters include data not in the profile, such as context data.
* **What should I use in decision rules for batch decisioning?** Use profile attributes or audiences, because batch decisioning uses profile snapshot data, which does not include experience events.
* **Can I use a decision rule based on an event in an offer?** No. Event-based offers are currently not supported in Journey Optimizer, so you will not be able to leverage that rule in an offer.

**Examples:**

* Decision rule: you can specify that you only want a 'Women's Winter Clothing Offer' to be shown when (Gender = 'Female') and (Region = 'Northeast').

**Related pages:**

* For rules in the new Decisioning capability: [Build rules](/help/using/experience-decisioning/rules.md)
* To find out which capability you are using: [Learn about Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* For details on batch decisioning: [Learn more about batch decisioning](/help/using/offers/batch-delivery.md)
* To build the conditions of a rule with the Segment Builder: [Learn how to build segment definitions](/help/using/audience/creating-a-segment-definition.md)

**Personas:**

* **marketer:** Can go to the Rules tab and select Create rule to create a decision rule, then name the rule and provide a description. Can build the rule's conditions with the Adobe Experience Platform Segment Builder. Can select Refresh estimate in the Audience properties pane to update the estimated profiles belonging to the audience. Can select a created rule in the Rules list to display its properties, and edit or delete it. The page states that event-based offers are currently not supported in Journey Optimizer, so a decision rule based on an event cannot be leveraged in an offer. Where: "Create a decision rule".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Go to the Rules tab, then select Create rule.
* **Success check:** Once the rule is created, it displays in the Rules list.

+++

<!-- ai-section-version: 1 | source-hash: 5e60731d -->
