---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Computed attributes summarize behavioral events into profile attributes that you create in Adobe Experience Platform, add to the Journey Optimizer Adobe Experience Platform data source, and use for segmentation, personalization, and activation in journeys and campaigns.

**Intents:**

* Create computed attributes from the Computed attributes tab in the Profiles menu by building rules that combine event attributes, aggregate functions and a lookback period.
* Publish a computed attribute to make it available in other downstream services, including Journey Optimizer.
* Add the SystemComputedAttributes field group to the built-in Adobe Experience Platform data source, from the Data sources card of the Configurations left menu.
* Access computed attributes from the personalization editor within the SystemComputedAttributes field group and add them into expressions like any other profile attribute.
* Use computed attributes to personalize message content, create new audiences, or split journeys based on a specific computed attribute.

**Glossary:**

* **Computed attribute** *(product-specific)*: A profile attribute, available on Adobe Experience Platform, that summarizes individual behavioral events. Computed attributes are based on Profile-enabled Experience Event datasets ingested into Adobe Experience Platform and serve as aggregated data points stored within customer profiles.
* **Lookback period**: The length of time over which events are aggregated in a computed attribute rule.
* **Adobe Experience Platform data source** *(product-specific)*: The built-in Journey Optimizer data source that defines the connection to Adobe Real-time Customer Profile. It retrieves Profile data and Experience Events data from the Real-time Customer Profile Service.
* **SystemComputedAttributes field group** *(product-specific)*: The field group of the profile union schema that contains all the created computed attributes.

**Guardrails:**

* Computed attributes cannot be used in audience compositions.

**Prerequisites and permissions:**

* To access computed attributes in Adobe Experience Platform, you need the View Computed attributes and Manage Computed attributes permissions.
* Before using computed attributes in Journey Optimizer, ensure you have added your computed attributes to the Adobe Experience Platform data source.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform data source — variants: Experience Platform data source

**FAQ:**

* **Which permissions do I need to access computed attributes in Adobe Experience Platform?** You need the View Computed attributes and Manage Computed attributes permissions.
* **Where do I create computed attributes?** In the Computed attributes tab of the Profiles menu, located on the left-hand side.
* **How do I make computed attributes available in Journey Optimizer?** Publish the computed attribute to make it available in downstream services, including Journey Optimizer, and add the SystemComputedAttributes field group to the Journey Optimizer Adobe Experience Platform data source.
* **Where do I find computed attributes in the personalization editor?** Within the SystemComputedAttributes field group of your profile union schema.
* **Can computed attributes be used in audience compositions?** No. Computed attributes cannot be used in audience compositions.

**Examples:**

* A computed attribute rule can calculate the sum of purchases made in the last three months, identify the most recent item viewed by a profile who has not made a purchase in the last week, or tally up the total reward points accumulated by each profile.
* Split a journey's path based on a profile's total purchases in the last three weeks by adding a single computed attribute in an Optimize activity (Condition method).
* Personalize an email by displaying the most recently viewed item for each profile.

**Related pages:**

* For detailed information on adding field groups to the Adobe Experience Platform data source: [Adobe Experience Platform data source](/help/using/datasource/adobe-experience-platform-data-source.md)

**Personas:**

* **marketer:** Can build computed attribute rules that combine event attributes, aggregate functions and a lookback period, from the Computed attributes tab in the Profiles menu. Can publish a computed attribute to make it available in other downstream services, including Journey Optimizer. Can add the SystemComputedAttributes field group to the built-in Adobe Experience Platform data source. Can add computed attributes into expressions from the SystemComputedAttributes field group in the personalization editor. Can use computed attributes to personalize message content, create new audiences, or split journeys based on a specific computed attribute. The page states that computed attributes cannot be used in audience compositions. Where: "Use computed attributes in Journey Optimizer".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Browse to the Computed attributes tab in the Profiles menu located on the left-hand side.
* **Success check:** Computed attributes are now available for use in Journey Optimizer after you add the SystemComputedAttributes field group to the Adobe Experience Platform data source.

+++

<!-- ai-section-version: 1 | source-hash: befc354f -->
