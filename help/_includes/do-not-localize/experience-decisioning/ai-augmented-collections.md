---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Explains how to create collections that group decision items with attribute-based rules, so that offers can be organized and reused later in selection strategies.

**Intents:**

* Create a collection that categorizes and groups decision items according to your preferences.
* Define one or multiple rules that determine the items to be included in a collection, and add as many rules as necessary.
* Combine multiple rules with the **And** and **Or** operators.
* Display the items that meet the rules that you have defined with **Preview collection**.
* Understand how the **CONTAINS** operator behaves when you include several offers in a collection.

**Glossary:**

* **Collection** *(product-specific)*: categorizes and groups decision items according to your preferences. The categories are created by crafting rules that leverage the attributes of decision items. The list of collections is accessible from the **Catalogs** menu.
* **Rule** *(product-specific)*: determines which items are included in the collection. You choose an item attribute to use as criterion, select the desired operator and input the value to filter on.
* **Item attribute** *(product-specific)*: an attribute of decision items. The attributes list includes all standard and custom attributes defined in the catalog schema.
* **And** and **Or** operators *(product-specific)*: the two choices to combine multiple rules. The operator badge switches between the two choices.
* **Preview collection** *(product-specific)*: the button that displays the items that meet the rules that you have defined.

**Guardrails:**

* Each item collection can contain up to 500 offer items.
* The **CONTAINS** operator does not support partial or wildcard matches (partial matching is currently not supported). It works like an **IN** operator, meaning you must provide an array of exact values for the attribute.

**Terminology:**

* Canonical name: Collection — variants: item collection.

**FAQ:**

* **Can a rule match only part of a value, for example all offers containing "luma-summer"?** No. The **CONTAINS** operator does not support partial or wildcard matches, and partial matching is currently not supported. You need to specify each offer name explicitly, or assign a "luma-summer" tag to each offer and use that tag in your rule.
* **How many offer items can an item collection contain?** Each item collection can contain up to 500 offer items.
* **How do I combine several rules in a collection?** When multiple rules are added, you can choose between the **And** and **Or** operators to combine them, by clicking the operator badge to switch between the two choices.
* **How do I display the items that meet the rules I have defined?** Click the **Preview collection** button.
* **Which attributes can I use as criterion in a rule?** The attributes list includes all standard and custom attributes defined in the catalog schema.

**Examples:**

* Collection by attribute value: with a "Category" custom attribute added to the decision items' catalog schema, you can create a collection that includes all decision items with the "Yoga" value in the "Category" attribute.
* Several offers by exact name: to include the summer offers "luma-summer-yoga", "luma-summer-fitness" and "luma-summer-running", you need to define a rule such as "Offer name" CONTAINS "luma-summer-yoga", "luma-summer-fitness", "luma-summer-running".

**Related pages:**

* When choosing an item attribute to use as criterion in a rule: [Learn more about the items' catalog](/help/using/experience-decisioning/catalogs.md)
* When you need the Decisioning guardrails and limitations that apply to item collections: [Learn more about Decisioning guardrails & limitations](/help/using/experience-decisioning/decisioning-guardrails.md)

**Personas:**

* **marketer:** Can organize offers by grouping decision items with attribute-based rules in a collection, and reuse them later in selection strategies. Can create a collection from Catalogs > Collections by selecting Create collection and providing a name and a description. Can add one or multiple rules, each with an item attribute from the catalog schema, an operator and a value to filter on. Can combine multiple rules with the And and Or operators and select Preview collection to display the items that meet the rules. The page states that each item collection can contain up to 500 offer items and that CONTAINS does not support partial or wildcard matches. Where: "Collections".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Navigate to Catalogs > Collections and select Create collection.
* **Success check:** Once you select Create, the collection displays in the list of collections. Preview collection displays the items that meet the rules that you have defined.
* **Previous:** To choose an item attribute to use as criterion in a rule: [Learn more about the items' catalog](/help/using/experience-decisioning/catalogs.md)
* **Next:** For the Decisioning guardrails and limitations that apply to item collections: [Learn more about Decisioning guardrails & limitations](/help/using/experience-decisioning/decisioning-guardrails.md)

+++

<!-- ai-section-version: 1 | source-hash: 4841921c -->
