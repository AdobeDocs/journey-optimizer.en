---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to assign a journey metric to a journey and track it in the journey report, which metrics are available depending on the field groups of the dataset, and how the attribution of the metrics works with a Journey Optimizer license only or with both Journey Optimizer and Customer Journey Analytics licenses.

**Intents:**

* Assign a journey metric to a journey by choosing its Journey metrics when creating the journey.
* Check which metrics are available, depending on the field groups included in the dataset.
* With both Journey Optimizer and Customer Journey Analytics licenses, create custom metrics with specific attribution settings or change the built-in metrics' attributions.
* Track the performance of the assigned success metrics in the journey report, where the chosen metrics are displayed in the report's KPIs and Journey Stats table.

**Glossary:**

* **Journey metrics** *(product-specific)*: metrics used to measure the effectiveness of a journey and to track performance against defined KPIs.
* **Attribution**: each metric comes with a set attribution, which determines which touchpoints or interactions contributed to a specific outcome.
* **Last Touch**: attribution model; the most recent interaction before conversion.

**Guardrails:**

* Only one journey metric is allowed per journey (hard limit).
* With a Journey Optimizer license only, the maximum available lookback window for any selected metric is set to 7 days.
* With a Journey Optimizer license only, the attribution model of the metrics is set by default to Last Touch.

**Prerequisites and permissions:**

* Before using journey metrics, a dataset that includes the Commerce Details, Web and Mobile field groups must be added under Configuration > Reporting in Adobe Experience Platform.
* The Commerce Details, Web and Mobile field groups must be selected from the built-in options, not from custom groups.
* Clicks, Unique clicks, Clickthrough rate (CTR), Clickthrough open rate (CTOR) and Indirect clicks: no field group required.
* Page Views: the related field group is the Web field group.
* App Launches, First App Launches, App Installs and App Upgrades: the related field group is the Mobile field group.
* Purchases, Checkouts, Cart Adds, Cart Opens, Cart Views, Cart Removes, Product Views and Save For Laters: the related field group is the Commerce Details field group.

**Applicability:**

* Journey metrics apply to the journey itself and are applicable across all elements of the journey.

**Terminology:**

* Synonyms: "journey metrics" = "success metrics"
* Canonical name: Clickthrough rate — Acronym: CTR
* Canonical name: Clickthrough open rate — Acronym: CTOR
* Canonical name: Customer Journey Analytics — Acronym: CJA
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform

**FAQ:**

* **How many journey metrics are allowed per journey?** Only one journey metric is allowed per journey.
* **What must be added before using journey metrics?** A dataset that includes the Commerce Details, Web and Mobile field groups, under Configuration > Reporting in Adobe Experience Platform. The Commerce Details, Web and Mobile field groups must be selected from the built-in options, not from custom groups.
* **How does metrics attribution work with a Journey Optimizer license only?** The maximum available lookback window for any selected metric is set to 7 days, and the attribution model is set by default to Last Touch, the most recent interaction before conversion.
* **What can you do with both Journey Optimizer and Customer Journey Analytics licenses?** You can create custom metrics with specific attribution settings or change the built-in metrics' attributions.
* **Where are the chosen metrics displayed?** In the journey report: the chosen metrics are displayed in the report's KPIs and Journey Stats table.
* **What do journey metrics apply to?** The metrics apply to the journey itself and are applicable across all elements of the journey.

**Examples:**

* Metrics attribution with a Journey Optimizer license: you can track whether a purchase was made after a customer interacted with your journey within the last 7 days.

**Related pages:**

* To add datasets for journey metrics: [Add datasets](/help/using/reports/reporting-configuration.md)
* To set the properties of the journey: [Set your journey properties](/help/using/building-journeys/journey-properties.md)
* To learn about journey validation: [Learn about journey validation](/help/using/building-journeys/publish-journey.md)
* To test the journey: [Test](/help/using/building-journeys/choose-validation-method.md)

**Personas:**

* **marketer:** Can choose the Journey metrics when creating a journey and track the performance of the assigned success metrics in the journey report. Can view the chosen metrics in the report's KPIs and Journey Stats table. Can create custom metrics with specific attribution settings or change the built-in metrics' attributions, with both Journey Optimizer and Customer Journey Analytics licenses. The page states that only one journey metric is allowed per journey. Where: "Assign your journey metrics".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** From your Journeys menu, select Create Journey.
* **Success check:** The chosen metrics are displayed in the journey report's KPIs and Journey Stats table.
* **Previous:** To add a dataset that includes the Commerce Details, Web and Mobile field groups before using journey metrics: [Add datasets](/help/using/reports/reporting-configuration.md)
* **Next:** To test your journey: [Test](/help/using/building-journeys/choose-validation-method.md); To publish your journey: [publish](/help/using/building-journeys/publish-journey.md)

+++

<!-- ai-section-version: 1 | source-hash: 98debe29 -->
