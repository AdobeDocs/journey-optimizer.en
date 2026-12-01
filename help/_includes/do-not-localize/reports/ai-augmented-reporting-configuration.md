---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The page explains how to configure a reporting data source by adding datasets, so that Journey Optimizer can retrieve the additional metrics used in your experimentation and campaign reports.

**Intents:**

* Add to the reporting configuration one or more datasets containing the additional elements that you want to use for your reports.
* Display the list of datasets already added to the reporting configuration: from the Administration menu, select Configurations, then select Manage in the Reporting section.
* Choose the Profile ID of a dataset that you add to the reporting configuration.
* Use a namespace other than the primary ID namespace: when the selected Profile ID is Identity Map, you can disable the Use Primary ID namespace option, which is enabled by default, and choose another namespace from the drop-down list that displays.

**Glossary:**

* **Reporting data source configuration** *(product-specific)*: the configuration that allows you to define a connection to a system in order to retrieve additional information that will be used in your reports.
* **Profile ID** *(product-specific)*: the dataset field attribute, selected from the Profile ID drop-down list, that will be used to identify each profile in your reports.

**Guardrails:**

* You can only add event-type datasets to the reporting configuration. If you select a dataset which is not event-type, you will not be able to proceed.
* Datasets added to the reporting configuration must include the `Experience Event - Proposition Interactions` field group.
* For web, code-based and In-app channels, you need to make sure the dataset configured for data collection is also added to the reporting configuration. Otherwise, web and In-app data will not display in the content experiment reports.
* Any newly created datasets will be only available in Customer Journey Analytics reports.
* If you select the System dataset tab, only datasets created by the system are displayed, and you will not be able to add other datasets.
* In the Profile ID drop-down list, only IDs available for reporting are displayed.

**Prerequisites and permissions:**

* The reporting configuration must be performed by a technical user.
* Before being able to add a dataset to the reporting configuration, you must create that dataset.

**Terminology:**

* Canonical name: Reporting data source configuration — variants: reporting configuration
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Customer Journey Analytics — Acronym: CJA
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Experience Data Model — Acronym: XDM

**FAQ:**

* **Who must perform the reporting configuration?** A technical user.
* **Can you add any type of dataset to the reporting configuration?** No. You can only add event-type datasets. If you select a dataset which is not event-type, you will not be able to proceed.
* **What happens if, for web, code-based and In-app channels, the dataset configured for data collection is not added to the reporting configuration?** Web and In-app data will not display in the content experiment reports.
* **Which datasets are displayed in the System dataset tab?** Only datasets created by the system. You will not be able to add other datasets from the System dataset tab.
* **Can you use a namespace other than the primary ID namespace?** If the selected Profile ID is Identity Map, you can disable the Use Primary ID namespace option, which is enabled by default, and choose another namespace from the drop-down list that displays.

**Examples:**

* For the reporting configuration, if you want to know the impact of an email campaign on commerce data such as purchases or orders, you need to create an experience event dataset with the `Commerce Details` field group.
* For the reporting configuration, if you want to report on mobile interactions, you need to create an experience event dataset with the `Application Details` field group.

**Related pages:**

* For the dataset configured for data collection for web, code-based and In-app channels: [Get Started with datasets](/help/using/data/get-started-datasets.md)
* If a reporting configuration returns an error code: [Custom channel, inbound action, and reporting dataset errors](/help/using/configuration/channel-reporting-errors.md)

**Personas:**

* **admin:** Can display the datasets already added to the reporting configuration by selecting Configurations in the Administration menu, then Manage in the Reporting section. Can select Add dataset in the Dataset tab, then select the dataset to use for reports from the Dataset drop-down list. Can add only event-type datasets, which must include the `Experience Event - Proposition Interactions` field group. Can select, from the Profile ID drop-down list, the dataset field attribute that will be used to identify each profile in reports. Can disable the Use Primary ID namespace option, enabled by default, and choose another namespace if the selected Profile ID is Identity Map. The page states that the reporting configuration must be performed by a technical user. Where: "Add datasets".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** From the Administration menu, select Configurations, then select Manage in the Reporting section.
* **Success check:** Saving your changes adds the selected dataset to the reporting configuration list.

+++

<!-- ai-section-version: 1 | source-hash: 9cf3377c -->
