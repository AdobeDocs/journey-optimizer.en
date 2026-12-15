---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains what source connectors are and how they bring data from your CRM, cloud storage, and databases into Adobe Journey Optimizer to power personalized, data-driven customer journeys.

**Intents:**

* Understand what a source is and why sources matter for personalized customer journeys.
* Identify common use cases for sources, such as importing CRM, purchase, loyalty, and behavioral data.
* Find the common source types that Journey Optimizer supports, and the complete list in the Experience Platform sources catalog.
* Check what you need before configuring sources.
* Understand the basic workflow of sources: Connect, Select data, Map fields, Schedule, and Monitor.
* Prepare file-based Change Data Capture sources used with Orchestrated campaigns.

**Glossary:**

* **Source** *(product-specific)*: A connector that brings external data into Adobe Journey Optimizer, so you can import customer information from systems you already use, such as CRM platforms, cloud storage, or databases.
* **Sources framework** *(product-specific)*: The Adobe Experience Platform framework that Adobe Journey Optimizer uses for sources.
* **Sources catalog** *(product-specific)*: The Experience Platform sources catalog that holds the complete list of source connectors.

**Guardrails:**

* For file-based Change Data Capture sources used with Orchestrated campaigns, the `_change_request_type` field is required.
* Supported values of `_change_request_type` are `u` (upsert) or `d` (delete).
* These values must be lowercase `u` and `d`, not uppercase `U` and `D`.

**Prerequisites and permissions:**

* Before configuring sources, ensure you have appropriate permissions: access to manage sources in Adobe Experience Platform.
* Ensure you have source system credentials: authentication details for the external system you want to connect.
* Ensure you have an understanding of your data: know which data fields you need and how they map to Journey Optimizer profiles.

**Terminology:**

* Canonical name: source — variants: source connector, sources connectors (page title), connector.
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform, Platform.
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer.
* Synonyms: "source" = "source connector".

**FAQ:**

* **What is a source in Journey Optimizer?** A source is a connector that brings external data into Adobe Journey Optimizer, such as customer information from CRM platforms, cloud storage, or databases.
* **Which source types does Journey Optimizer support?** Common source types include Adobe applications, cloud storage, databases, CRM and marketing automation, and loyalty and rewards. The complete list is in the Experience Platform sources catalog.
* **What do I need before configuring sources?** Appropriate permissions to manage sources in Adobe Experience Platform, source system credentials, and an understanding of your data.
* **How do sources work?** Journey Optimizer uses the Adobe Experience Platform sources framework. You connect, select data, map fields, schedule, and monitor. Once configured, sources run automatically in the background.
* **Which values does `_change_request_type` support for Orchestrated campaigns?** Lowercase `u` (upsert) or `d` (delete), not uppercase `U` and `D`.

**Examples:**

* Use sources to import purchase history from your ecommerce platform, then create journeys that send personalized product recommendations based on what customers have bought.
* Sync contact information, preferences, and engagement history from CRM platforms like Salesforce or Microsoft Dynamics.
* Access points balances and tier information from loyalty program data to reward your most engaged customers.
* Import website interactions and app usage patterns to trigger relevant journeys.

**Related pages:**

* To learn about the permissions needed to manage sources: [access control and permissions](/help/using/administration/permissions.md)
* For the guardrails of data ingestion for Orchestrated campaigns: [Orchestrated campaigns guardrails & limitations](/help/using/orchestrated/guardrails.md)
* To see how to use imported data in journeys: [use imported data in journeys](/help/using/building-journeys/journey-gs.md)
* To understand how sources fit into the full data setup for Journey Optimizer: [Get started with data management](/help/using/data/gs-data.md)

**Personas:**

* **admin:** Can check the prerequisites before configuring sources: appropriate permissions to manage sources in Adobe Experience Platform, and source system credentials for the external system to connect. Where: "Before you begin".
* **developer:** Can set the `_change_request_type` field for file-based Change Data Capture sources used with Orchestrated campaigns, with the values `u` (upsert) or `d` (delete). The page states that these values must be lowercase `u` and `d`, not uppercase `U` and `D`. Where: "Guardrails".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Set up authentication to your external data system.
* **Success check:** Once configured, sources run automatically in the background, keeping your customer data fresh and ready for use in journeys.
* **Previous:** Before configuring sources, to learn about the permissions to manage sources: [access control and permissions](/help/using/administration/permissions.md)
* **Next:** To see how to use imported data in journeys: [use imported data in journeys](/help/using/building-journeys/journey-gs.md); To understand how sources fit into the full data setup for Journey Optimizer: [Get started with data management](/help/using/data/gs-data.md)

+++

<!-- ai-section-version: 1 | source-hash: 20f7f3e4 -->
