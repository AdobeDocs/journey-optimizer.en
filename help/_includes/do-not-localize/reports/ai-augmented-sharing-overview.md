---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Journey Optimizer automatically streams journey step event data to Adobe Experience Platform so you can combine it with other data and analyze journey performance in Customer Journey Analytics.

**Intents:**

* Combine Journey Optimizer journey information with data on Adobe Experience Platform, either from other digital properties or from offline properties, to give a more comprehensive view of performance.
* Query the data that Journey Optimizer sends to Adobe Experience Platform using the Query Service.
* Connect to Customer Journey Analytics or other BI tools to view data related to journey steps.
* Link Journey Optimizer step events to other datasets in Customer Journey Analytics.
* Use `segmentExportJob` events to monitor and troubleshoot Read Audience performance; these events can be queried using the fields documented in the serviceEvents section.

**Glossary:**

* **Step event** *(product-specific)*: An event that corresponds to an individual moving from one activity to another in a journey. Journey Optimizer streams step events to Adobe Experience Platform for each step an individual takes in a journey.
* **Journey Step Event schema for Journey Orchestration** *(product-specific)*: A schema that Journey Optimizer creates for the journey step event that is tied to a Journey Metadata.
* **Journey schema with Journey Fields for Journey Orchestration** *(product-specific)*: A schema that Journey Optimizer creates for the Journey Metadata to describe Journeys.
* **`profileID`**: A field of the Journey Step Event schema for Journey Orchestration. It is defined as an Identity field.
* **`segmentExportJob` events** *(product-specific)*: Internal events that the system generates for Read Audience activities, in addition to profile-level step events. They record the lifecycle of the Read Audience activity (such as export job creation, queuing, completion, and errors) and are generated per Read Audience activity, not per individual profile. As a result, they may not have an associated profile identifier (UPMID).

**Guardrails:**

* You cannot modify or update the schemas and datasets that have been created during provisioning for step events. By default, these schemas and datasets are in read-only mode.
* Datasets cannot be turned on for real time profile service. Make sure that the Profile toggle is turned off.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Customer Journey Analytics — Acronym: CJA — variants: Adobe Customer Journey Analytics
* Canonical name: Experience Data Model — Acronym: XDM
* Canonical name: Activity — variants: node

**FAQ:**

* **Is sending journey step events to Adobe Experience Platform activated by default?** Yes. This feature is activated by default on all instances for journey step events.
* **Which datasets are passed to Adobe Experience Platform?** Journey Step Events and Journeys.
* **What kind of XDM fields are passed to Adobe Experience Platform?** The list of XDM fields that are passed is comprehensive. Some contain system generated codes and others have human readable friendly names. Examples include the label of the journey activity or the step status: how many times an action timed out or ended in error.
* **Can multiple events be created for the same activity?** Yes, there are cases where multiple events can be created for the same activity. For example, for the Wait activity, one event is generated when the profile enters the wait (`journeyNodeProcessed` attribute equal to false) and one event is generated when the profile exits it (`journeyNodeProcessed` attribute equal to true).
* **Why may `segmentExportJob` events have no associated profile identifier?** They are generated per Read Audience activity, not per individual profile, so they may not have an associated profile identifier (UPMID).
* **What is the general workflow to use Journey Optimizer step events in Customer Journey Analytics?** Customer Journey Analytics ingests the dataset associated with the Journey Step Event schema for Journey Orchestration, in which the `profileID` field is defined as an Identity field. In Customer Journey Analytics, you can then link this dataset to any other dataset that has the same value as the person based identifier.

**Examples:**

* In a journey that has an event, a condition and an action, three step events are sent to Adobe Experience Platform.
* For a journey that sends multiple emails, Journey Optimizer data can be combined with downstream event data like how many conversions occurred, how much engagement happened on the website, or how many transactions happened in the store.

**Related pages:**

* For real-time reports: real-time reports (reports/live-report.md)
* For built-in reporting capabilities: reporting capabilities (reports/report-gs-cja.md)
* For the fields used to query segmentExportJob events: serviceEvents section (reports/sharing-field-list.md)
* For query examples on segmentExportJob events: Queries related to the Read Audience (reports/query-examples.md)
* For the lists of XDM fields passed to Adobe Experience Platform: Step event field list (reports/sharing-field-list.md)
* For the lists of XDM fields passed to Adobe Experience Platform: Legacy step event fields (reports/sharing-legacy-fields.md)
* For the integration with Customer Journey Analytics: Work with Customer Journey Analytics (reports/cja-ajo.md)

**Personas:**

* **developer:** Can query the data that Journey Optimizer sends to Adobe Experience Platform as it occurs, in streaming, using the Query Service. Can connect to Customer Journey Analytics or other BI tools to view data related to journey steps. Can query `segmentExportJob` events using the fields documented in the serviceEvents section, to monitor and troubleshoot Read Audience performance. Where: "Create journey reports".
* **admin:** Can find this feature activated by default on all instances for journey step events. Can find the schemas and datasets created during provisioning for step events in read-only mode by default, and cannot modify or update them. Can make sure that the Profile toggle is turned off, as datasets cannot be turned on for real time profile service. Where: "Create journey reports".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Make sure that the Profile toggle is turned off.

+++

<!-- ai-section-version: 1 | source-hash: f0417ff6 -->
