---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page guides a Data Architect or Data Engineer through building the schemas, datasets, identities, and data sources that power Adobe Journey Optimizer, and through querying journey step events in the Data Lake.

**Intents:**

* Create identity namespaces and configure supplemental identifiers.
* Create schemas and enable them for profiles: XDM schemas for standard journeys and campaigns, and relational schemas for Orchestrated campaigns to enable multi-entity segmentation.
* Create datasets and enable them for profiles, and, for advanced scenarios, prepare datasets for runtime lookups to enrich journey execution with real-time data from record datasets.
* Configure source connectors and create test profiles.
* Configure computed attributes (optional step) and message export datasets (optional step).
* Once journeys are running, query journey step events in the Data Lake with SQL queries to monitor performance, troubleshoot issues, and analyze customer behavior.

**Glossary:**

* **Identities** *(product-specific)*: In Journey Optimizer, identities link consumers across devices and channels; the result is an identity graph. The linked identity graph is used to personalize experiences based on interactions across all of your business touchpoints.
* **Supplemental identifiers** *(product-specific)*: Identifiers that enable the same profile to enter multiple journey instances based on secondary identifiers like order IDs or booking IDs.
* **Schema**: A set of rules that represent and validate the structure and format of data. At a high level, a schema provides an abstract definition of a real-world object (such as a person) and outlines what data should be included in each instance of that object (such as first name, last name, birthday).
* **Dataset**: A storage and management construct for a collection of data, typically a table, that contains a schema (columns) and fields (rows). Datasets also contain metadata that describes various aspects of the data they store. Once a dataset is created, you can map it to an existing schema and add data into it.
* **Source connectors**: Let data be ingested from external sources, such as Adobe applications, cloud-based storages and databases, with the ability to structure, label, and enhance incoming data using Platform services.
* **Computed attributes** *(product-specific)*: Derived attributes created from profile data to simplify segmentation and personalization. They automatically calculate complex metrics like "total purchases in last 90 days" or "average order value".
* **Message export** *(product-specific)*: When message export is enabled at the channel configuration level, sent email and mobile content is automatically exported to a dedicated Experience Platform dataset for compliance, archiving, or downstream analysis.
* **Data Source configuration** *(product-specific)*: Allows you to define a connection to a system to retrieve additional information that will be used in your journeys.
* **Events** *(product-specific)*: Allow you to trigger your journeys unitarily to send messages, in real-time, to the individual flowing into the journey. The incoming events' data is normalized following the Adobe Experience Data Model (XDM). Events come from Streaming Ingestion APIs for authenticated and unauthenticated events (such as Adobe Mobile SDK events).

**Prerequisites and permissions:**

* You can start working with Adobe Journey Optimizer once the System Administrator granted you access and prepared your environment.
* Complete the Administrator setup before starting data foundation work.
* Test profiles are required when using the test mode in a journey, and to preview and test your messages before sending.
* To be able to send messages in journeys, you must configure Data Sources, Events and Actions.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform, Platform
* Canonical name: Experience Data Model — Acronym: XDM — variants: Adobe Experience Data Model

**FAQ:**

* **What is the implementation order of the role guides?** Administrator, Data Engineer, Developer, Marketer.
* **Which schemas are used for Orchestrated campaigns?** Relational schemas, to enable multi-entity segmentation. XDM schemas are used for standard journeys and campaigns.
* **What must be configured to send messages in journeys?** Data Sources, Events and Actions.
* **What can be analyzed with SQL queries on journey step events?** Profile entry and exit patterns, error rates and discard reasons, Read Audience export job performance, custom action performance metrics, and journey instance states and bottlenecks.
* **What should I create if I use a third-party system to send messages, for example Adobe Campaign?** Create a custom action. Journey Optimizer comes with built-in message capabilities: you can create your messages within a journey and design your content.
* **Where do journey events come from?** Events come from Streaming Ingestion APIs for authenticated and unauthenticated events (such as Adobe Mobile SDK events).

**Related pages:**

* To complete the setup before data foundation work: [Administrator setup](/help/using/start/path/administrator.md)
* For the next role in the implementation order: [Developer](/help/using/start/path/developer.md)
* For the marketer role guide: [Marketer](/help/using/start/path/marketer.md)
* For an overview of schemas, datasets, identities, the profile fragment model, and the full data readiness checklist: [Get started with data management](/help/using/data/gs-data.md)
* For identities and identity namespaces: [Get Started with Identities in Journey Optimizer](/help/using/audience/get-started-identity.md)
* To configure supplemental identifiers: [supplemental identifiers](/help/using/building-journeys/supplemental-identifier.md)
* For schemas in standard journeys and campaigns: [XDM schemas](/help/using/data/get-started-schemas.md)
* For schemas in Orchestrated campaigns: [relational schemas](/help/using/orchestrated/gs-schemas.md)
* For datasets: [Get Started with datasets](/help/using/data/get-started-datasets.md)
* For datasets for runtime lookups: [dataset lookup](/help/using/building-journeys/dataset-lookup.md)
* For source connectors: [Get started with sources connectors](/help/using/data/get-started-sources.md)
* For the test mode in a journey: [test mode](/help/using/building-journeys/testing-the-journey.md)
* To preview and test messages before sending: [preview and test your messages](/help/using/content-management/preview-test.md)
* For the steps to create test profiles: [Create test profiles](/help/using/audience/creating-test-profiles.md)
* For computed attributes: [computed attributes](/help/using/audience/computed-attributes.md)
* For message export: [message export](/help/using/configuration/message-export.md)
* For Data Sources, Events and Actions in journeys: [Configure journeys – Data Sources, Events, and Actions](/help/using/configuration/about-data-sources-events-actions.md)
* For Data Sources: [Get started with data sources](/help/using/datasource/about-data-sources.md)
* For events: [Work with journey events](/help/using/event/about-events.md)
* For actions and custom actions: [Get started with actions](/help/using/action/action.md)
* For journey analysis and troubleshooting: [query examples for journey analysis](/help/using/reports/query-examples.md)
* To help marketers choose between journeys and campaigns: [Journeys vs Campaigns](/help/using/start/journeys-vs-campaigns.md)
* When marketers are choosing between journeys and campaigns, to help them pick the right data architecture for their use case: [Journey types: choose the right one](/help/using/building-journeys/journey-types-selection.md)
* For the overview of roles: [Roles and responsibilities overview](/help/using/start/quick-start.md)

**Personas:**

* **developer:** Can create identity namespaces and configure supplemental identifiers, such as order IDs or booking IDs, to enable the same profile to enter multiple journey instances. Can create XDM schemas for standard journeys and campaigns, and enable them for profiles. Can create relational schemas for Orchestrated campaigns to enable multi-entity segmentation. Can create datasets, enable them for profiles, and map them to an existing schema. Can prepare datasets for runtime lookups in advanced scenarios, to enrich journey execution with real-time data from record datasets. Can configure source connectors to ingest data from external sources such as Adobe applications, cloud-based storages and databases. Can use SQL queries on journey step events in the Data Lake to monitor performance, troubleshoot issues, and analyze customer behavior, once journeys are running. The page states that test profiles are required when using the test mode in a journey, and to preview and test messages before sending. Where: "Intents".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Create identity namespaces.
* **Previous:** Before starting data foundation work, complete the Administrator setup: [Administrator setup](/help/using/start/path/administrator.md); When new to data in Journey Optimizer, to understand schemas, datasets, identities, the profile fragment model, and the full data readiness checklist before diving into configuration: [Get started with data management](/help/using/data/gs-data.md)
* **Next:** For the next role in the implementation order after the Data Engineer: [Developer](/help/using/start/path/developer.md); Once journeys are running, to get started with data analysis and troubleshooting: [query examples for journey analysis](/help/using/reports/query-examples.md)

+++

<!-- ai-section-version: 1 | source-hash: cf9c3888 -->
