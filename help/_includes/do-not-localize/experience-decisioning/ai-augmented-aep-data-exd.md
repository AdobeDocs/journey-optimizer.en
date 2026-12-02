---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Use Adobe Experience Platform dataset attributes in decision rules, ranking formulas and capping rules to enrich decision logic with external data that changes frequently, such as inventory or pricing.

**Intents:**

* Create a dataset lookup mapping from Catalogs / Dataset lookup to define how an Adobe Experience Platform dataset joins with data in Journey Optimizer.
* Create a decision rule with Create rule with dataset and use the dataset attributes from the Dataset Lookup menu in the rule conditions.
* Add a dataset in the Dataset lookup section of a ranking formula and use the dataset fields to build the ranking formula.
* Use an expression that references dataset fields to calculate the capping threshold of a decision item, with the In total capping type and the Expression option enabled.

**Glossary:**

* **Dataset lookup mapping** *(product-specific)*: A mapping that defines how an Adobe Experience Platform dataset joins with data in Journey Optimizer. It is created from Catalogs / Dataset lookup.
* **Joining key**: A key (for example flight number or customer ID) that exists in both the decision item attributes and the dataset, selected with Select key when configuring the mapping.
* **Decision rules** *(product-specific)*: Define whether a decision item is eligible to be shown.
* **Ranking formulas** *(product-specific)*: Define the priority of decision items.
* **Capping rules** *(product-specific)*: Constraints that define the maximum number of times a decision item can be presented.

**Guardrails:**

* Using Adobe Experience Platform data for decisioning is currently available to all customers as a limited availability release.
* Dataset lookup with Decisioning works for all channels where Decisioning is available: code-based experience (inbound), Email, Push, Mobile message, and the content decision node in journeys.
* The dataset lookup functionality for decisioning extends decision item definitions with additional attributes. It does not extend attributes to profiles.
* Journey Optimizer supports up to 1,000 lookups per single decision policy.
* Capping rule expressions are currently available as a Limited Availability capability to all users, and are supported only for the In total capping type.

**Prerequisites and permissions:**

* Datasets needed for decisioning must first be enabled for lookup.
* To use attributes from Adobe Experience Platform for decisioning, you need to create a dataset lookup mapping.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform

**FAQ:**

* **What if the dataset I am looking for does not display in the list when adding a dataset to a ranking formula or a capping rule?** Make sure you have enabled it for lookup and you have created a dataset lookup mapping.
* **Does dataset lookup extend attributes to profiles?** No. It extends decision item definitions with additional attributes; it does not extend attributes to profiles.
* **How many lookups are supported per decision policy?** Journey Optimizer supports up to 1,000 lookups per single decision policy.
* **Which capping type supports capping rule expressions?** Capping rule expressions are supported only for the In total capping type.
* **Where do I find the dataset attributes when creating a decision rule?** After you select the dataset and select Continue, the dataset attributes are available in the Dataset Lookup menu for use in your rule conditions.

**Examples:**

* Decision rules: an online retailer promotes product recommendations based on local store inventory. A dataset containing daily inventory updates is uploaded to Adobe Experience Platform, and the rule logic checks if the `inventory_count` for a given product is greater than 0 for the customer's preferred store. If so, the decision item is eligible.
* Ranking formulas: an airline prioritizes upgrade offers. If a customer has a high loyalty tier and current seat availability is low (based on a dataset updated hourly), they are given higher priority. The dataset includes fields like `flight_number`, `available_seats`, and `loyalty_score`.
* Capping rules: instead of setting a fixed threshold of 500, a retailer uses an expression referencing the `inventory_count` field from an Adobe Experience Platform dataset. If the dataset shows that 275 items remain in stock, the offer will only be delivered up to that number.

**Related pages:**

* To enable datasets for lookup before starting: [Use Adobe Experience Platform data](/help/using/data/lookup-aep-data.md)
* To create a decision rule: [Learn how to create a decision rule](/help/using/experience-decisioning/rules.md)
* To create a ranking formula: [Learn how to create a ranking formula](/help/using/experience-decisioning/ranking/ranking-formulas.md)
* To set capping rules on a decision item: [Learn how to set capping rules](/help/using/experience-decisioning/items.md)

**Personas:**

* **developer:** Can create a dataset lookup mapping from Catalogs / Dataset lookup by selecting a dataset that has been enabled for lookup. Can select a joining key, such as flight number or customer ID, that exists in both the decision item attributes and the dataset. Can use Adobe Experience Platform dataset attributes in decision rules, ranking formulas and capping rules. The page states that Journey Optimizer supports up to 1,000 lookups per single decision policy. Where: "Create mappings".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Enable the datasets needed for decisioning for lookup.
* **Previous:** Before starting, to enable the datasets needed for decisioning for lookup: [Use Adobe Experience Platform data](/help/using/data/lookup-aep-data.md)

+++

<!-- ai-section-version: 1 | source-hash: de515c3b -->
