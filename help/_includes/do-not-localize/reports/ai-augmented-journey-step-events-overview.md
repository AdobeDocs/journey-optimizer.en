---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Explains what journey step events are in Adobe Journey Optimizer, why they matter, and how to use them for analytics, monitoring, and optimization through Adobe Experience Platform.

**Intents:**

* Identify what triggers journey step events.
* Access journey step event data through Data Lake queries (SQL on the `journey_step_events` dataset with Query Service), Customer Journey Analytics, real-time reporting with the Journey Optimizer built-in reporting capabilities, or APIs for custom applications.
* Use journey step events to verify that Journey Optimizer executed a custom action, and to inspect its status, latency, and error details.
* With journey step events, analyze journey funnels: track conversion rates at each journey step, identify where profiles most commonly exit the journey, and measure time spent in different journey phases.
* Analyze journey step events in Customer Journey Analytics for advanced attribution modeling, cross-channel journey visualization, and predictive analytics on journey outcomes.

**Glossary:**

* **Journey step events** *(product-specific)*: system-generated XDM events that Adobe Journey Optimizer automatically creates and sends to Adobe Experience Platform whenever a profile moves from one activity to another in a journey. They capture detailed information about each step a profile takes in a journey, and each event corresponds to a specific journey activity or transition.
* **journeyStepEvent** *(product-specific)*: the type of journey step event for events related to individual profile progression through journey steps.
* **journeyStepProfileEvent** *(product-specific)*: the type of journey step event for events that include additional profile context information.

**Guardrails:**

* You cannot modify or update the schemas and datasets that have been created during provisioning for journey step events. These schemas and datasets are in read-only mode.
* The custom action analysis query reports execution details on the Journey Optimizer side only. A successful result does not confirm that the external system delivered a message: check the external service's logs or reporting for downstream delivery status.
* Without the `profileID` and `nodeName` filters, the custom action analysis query can return a large number of rows, especially for high-volume journeys or journeys that contain multiple custom action nodes.

**Terminology:**

* Canonical name: journey step events — variants: step events
* Canonical name: journey activity — variants: node, journey node
* Canonical name: Experience Data Model — Acronym: XDM
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Customer Journey Analytics — Acronym: CJA — variants: Adobe Customer Journey Analytics

**FAQ:**

* **What triggers journey step events?** Journey step events are generated automatically for various journey activities: when a profile enters a journey, when messages are sent or custom actions are performed, when profiles pass through conditions and decision points, when profiles enter and exit wait nodes, when profiles complete or exit a journey, and when errors occur during journey execution.
* **Are journey step events activated by default?** Yes. Journey step events are activated by default on all instances.
* **Where is journey step event data stored?** Journey step event data is automatically stored in Adobe Experience Platform.
* **What information do journey step events capture?** Journey step events capture comprehensive information including journey identification (Journey ID, version, and name), profile information (Profile ID and associated identities), step details (node name, step type, and execution status), timestamps (precise timing of each journey step), action results (success/failure status and execution details), and error information (detailed error codes and descriptions when issues occur). If you rename an activity after publishing, the new name appears only in events recorded after the change. Events already recorded keep the previous name.
* **Does a successful custom action analysis result confirm that the external system delivered a message?** No. The query reports execution details on the Journey Optimizer side only; check the external service's logs or reporting for downstream delivery status.
* **Why do journey step events matter?** Journey step events provide value for real-time analytics and monitoring (journey performance tracking, conversion analysis, error detection), data integration and insights (cross-platform analysis, Customer 360 view, attribution modeling), and optimization opportunities (A/B testing insights, personalization enhancement, operational efficiency).

**Examples:**

* In the sample queries on journey step events, the step event fields are read from `journey_step_events` under `_experience.journeyOrchestration.stepEvents`, for example `_experience.journeyOrchestration.stepEvents.profileID`, while `timestamp` is used without that prefix.
* Performance monitoring sample query: counts profiles entering a journey in the last 24 hours by counting distinct `profileID` values in `journey_step_events` for one `journeyVersionID`, where `nodeType='start'`.
* Error analysis sample query: identifies errors by journey node by counting distinct `profileID` values per `nodeName` in `journey_step_events`, where `actionExecutionError IS NOT NULL`.
* Custom action analysis sample query: scoped to a single profile and journey node, it filters `journey_step_events` on `journeyVersionID`, `actionType = 'customHttpAction'`, `profileID` and `nodeName`, returns `timestamp`, `actionID`, `actionName`, `actionType`, `stepStatus`, `actionExecutionError` and `actionExecutionErrorCode`, and orders the results by `timestamp` descending.

**Best practices:**

* When you ingest query results into a custom schema, select only the fields that you need instead of using `SELECT *`.
* For performance optimization, use `journeyVersionID` instead of `journeyVersionName` for better query performance.
* For performance optimization, filter by date ranges to improve query speed on large datasets.
* For performance optimization, leverage profile identities that match your journey namespace configuration.
* For data quality, regularly monitor for discarded events to identify data issues.
* For data quality, validate that event schemas match your analysis requirements.
* For data quality, implement proper error handling in custom queries.
* For analytics strategies, combine journey step events with message feedback data for complete attribution.
* For analytics strategies, use time-based analysis to understand journey velocity and bottlenecks.

**Related pages:**

* For a comprehensive reference of all available journey step event fields: [Journey step event field list](/help/using/reports/sharing-field-list.md)
* For the fields shared across journeyStepEvent and journeyStepProfileEvent: [Common fields](/help/using/reports/sharing-common-fields.md)
* For the fields specific to action execution tracking: [Action execution fields](/help/using/reports/sharing-execution-fields.md)
* For journey-specific metadata and identifiers: [Journey fields](/help/using/reports/sharing-journey-fields.md)
* For the profile ID and associated identities fields: [Profile ID and associated identities](/help/using/reports/sharing-identity-fields.md)
* For ready-to-use SQL queries for common analytics scenarios: [Journey step event query examples](/help/using/reports/query-examples.md)
* For examples of querying journey step event datasets: [Dataset query samples](/help/using/data/datasets-query-examples.md)
* To understand how journey data flows to Adobe Experience Platform: [Journey step sharing overview](/help/using/reports/sharing-overview.md)
* To analyze Journey Optimizer data in Customer Journey Analytics: [Adobe Customer Journey Analytics](/help/using/reports/cja-ajo.md)
* To configure Customer Journey Analytics for Journey Optimizer data: [configure Customer Journey Analytics](/help/using/reports/report-gs-cja.md)
* To monitor how profiles flow through journeys in real time: [live reports](/help/using/reports/live-report.md)
* To identify and troubleshoot issues as they occur: [monitoring and alerts](/help/using/reports/alerts.md)
* To access data through the Journey Optimizer built-in reporting: [built-in reporting capabilities](/help/using/reports/gs-reports.md)
* For exporting and managing journey data: [Data management](/help/using/data/export-datasets.md)
* When using `journeyVersionID` instead of `journeyVersionName` in queries: [learn more about journey properties](/help/using/building-journeys/expression/journey-properties.md)

**Personas:**

* **developer:** Can count profiles entering a journey in the last 24 hours with the Performance monitoring sample query on `journey_step_events`. Can identify errors by journey node with the Error analysis sample query. Can use journey step events to verify that Journey Optimizer executed a custom action, and to inspect its status, latency, and error details. The page states that the custom action analysis query reports execution details on the Journey Optimizer side only. Where: "Common use cases".
* **admin:** Can use journey step events, which are activated by default on all instances. The page states that the schemas and datasets created during provisioning for step events cannot be modified or updated and are in read-only mode. Where: "What are journey step events".
* **marketer:** Can monitor how profiles flow through journeys in real time using live reports. Can understand drop-off points and successful conversion paths with journey analytics. Can identify and troubleshoot issues as they occur through monitoring and alerts. Where: "Real-time analytics and monitoring".

**Onboarding:**

* **Level:** Intermediate, Experienced
* **First minimal step:** Use SQL to query the `journey_step_events` dataset with Query Service.
* **Next:** For ready-to-use SQL queries for common analytics scenarios: [Journey step event query examples](/help/using/reports/query-examples.md); To configure Customer Journey Analytics for Journey Optimizer data: [configure Customer Journey Analytics](/help/using/reports/report-gs-cja.md)

+++

<!-- ai-section-version: 1 | source-hash: 32a9ecb4 -->
