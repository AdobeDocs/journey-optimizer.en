---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to configure the Build audience activity in an Orchestrated campaign to define the audience that enters the campaign, using the targeting dimension and the rule builder. It also covers adding enrichment data to the audience, with the Group option and advanced parameters, and using a Build audience activity after another activity (both Limited Availability).

**Intents:**

* Add a Build audience activity to an Orchestrated campaign.
* Define a label and choose the targeting dimension for the audience.
* Use the rule builder to define the query for the audience.
* Specify whether an outbound transition should be generated when the audience is empty.
* Add enrichment data to the audience in a Build audience activity (Limited Availability).
* Aggregate data at a level other than the targeting dimension, for example one row per email address, per household, or per product category, using the Group option (Limited Availability).
* Add a Build audience activity after another activity to filter the inbound population (Limited Availability).

**Glossary:**

* **Build audience**: the targeting activity that defines the audience that enters the Orchestrated campaign *(product-specific)*
* **Targeting dimension**: defines the population targeted by the operation, such as recipients, contract beneficiaries, operator, or subscribers *(product-specific)*
* **Enrichment data** (in Build audience): additional data added to the audience from the Build audience activity, the same way as in an Enrichment activity; Limited Availability *(product-specific)*
* **Group**: an option in the attribute properties of an enrichment attribute, under Alias, that groups the results by this attribute so aggregate functions are calculated for each of its values; Limited Availability *(product-specific)*
* **Advanced parameters**: the dialog of a Build audience activity's enrichment data that holds query options, such as Disable automatic adding of the primary keys of the targeting dimension *(product-specific)*
* **Inbound population**: the population of the inbound transition that a Build audience activity filters when it is added after another activity; Limited Availability *(product-specific)*

**Guardrails:**

* When sending messages as part of an Orchestrated campaign, the audience is defined in the Build audience activity, not within the Orchestrated campaign.
* By default, the target is selected from the recipients.
* Enrichment data in Build audience, the Group option, and the use of Build audience after another activity are only available for a set of organizations (Limited Availability).
* When you group data with an aggregate function, Disable automatic adding of the primary keys of the targeting dimension must be selected in Advanced parameters; otherwise, the query returns an error.
* When you use an aggregate function, each other enrichment attribute must have the Group option selected, or be removed.
* Grouped results no longer match the targeting dimension: they are stored in a temporary schema, and a Reconciliation activity is needed before activities that need a targeting dimension.
* A Build audience activity can't be added after a Save audience activity.
* When a Build audience activity is added after another activity, its targeting dimension shows the label of the previous activity and can't be changed.

**Terminology:**

* Canonical name: Build audience — variants: Build audience activity, Build audience targeting activity
* Do not confuse: the Group option of an enrichment attribute (groups the results by this attribute; Limited Availability) ≠ the Aggregate function (calculates a value, such as Max or Sum, for each group)

**FAQ:**

* **Q: Where is the audience for an Orchestrated campaign defined?** — In the Build audience activity, not within the Orchestrated campaign or the channel activity.
* **Q: What does the targeting dimension do?** — It lets you define the population targeted by the operation, such as recipients, contract beneficiaries, operator, or subscribers; by default, the target is selected from the recipients.
* **Q: How do I define the query for the audience?** — Use the rule builder after choosing the targeting dimension.
* **Q: Can I control what happens when the audience is empty?** — Yes, you can specify whether an outbound transition should be generated when the audience is empty.
* **Q: Can I add enrichment data in a Build audience activity?** — Yes, in Limited Availability: once the query is defined, click Add enrichment data and select the attribute, the same way as in an Enrichment activity.
* **Q: How do I aggregate data per email address, household, or product?** — In Limited Availability: in the Build audience enrichment data, use an aggregate function such as Max, select the Group option on the attribute to group by, and select Disable automatic adding of the primary keys of the targeting dimension in Advanced parameters.
* **Q: Why does my grouped query return an error?** — The Group option is used with an aggregate function (Limited Availability) without Disable automatic adding of the primary keys of the targeting dimension selected in Advanced parameters, or another attribute is neither grouped nor aggregated.
* **Q: Can I add a Build audience activity in the middle of an Orchestrated campaign?** — Yes, in Limited Availability: after another targeting activity, except Save audience. It then filters the inbound population, and its targeting dimension can't be changed.

**Related pages:**

* For details on defining the query in the Build audience activity: Learn more about the Rule builder in this section (orchestrated/orchestrated-rule-builder.md)

**Personas:**

* **marketer:** Can add a Build audience activity to an Orchestrated campaign, define a Label, choose the Targeting dimension, and use the rule builder to define the query. The page states that the audience is defined in the Build audience activity, not within the Orchestrated campaign. In Limited Availability, can add enrichment data to the audience, group it with the Group option and aggregate functions, and add a Build audience activity after another activity to filter the inbound population. Where: "Configure the Build audience activity", "Extended data enrichment".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Add a Build audience activity.
* **Success check:** The rule builder narrows the audience, as in the example where profiles with plan equals basic form the audience.
* **Next:** Define the query for the audience using the rule builder: Work with the rule builder (orchestrated/orchestrated-rule-builder.md)

+++

<!-- ai-section-version: 1 | source-hash: b952cbca -->
