---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to manually configure the integration between Adobe Journey Optimizer and Customer Journey Analytics by creating a connection and a data view to analyze your journey and message data, and what might cause discrepancy in reporting data between the two products.

**Intents:**

* Create a connection in Customer Journey Analytics with the Dataset you want to send to Adobe Experience Platform.
* Configure the Journey Step Event, the Message Feedback/Tracking datasets, and the Entity and Journey datasets in the Customer Journey Analytics connection.
* Create a data view to configure the dimensions and metrics you want to use for your report.
* Create Journey Optimizer-specific metrics to better reflect your journeys' data.
* After creating your journey in Journey Optimizer, import your customer data to Customer Journey Analytics to start reports and understand the impact of every interaction a customer has with your journeys.
* Identify what might cause discrepancy in reporting data when using Journey Optimizer with Customer Journey Analytics.

**Glossary:**

* **Journey Step Event** *(product-specific)*: a Journey Optimizer dataset that allows you to view who enters your journeys and how far they get.
* **Message Feedback/Tracking datasets** *(product-specific)*: Journey Optimizer datasets that allow you to view delivery information about your messages sent through Journey Optimizer.
* **Entity and Journey datasets** *(product-specific)*: Journey Optimizer datasets that allow you to search Friendly names and use them in your reporting.

**Guardrails:**

* The Message Feedback Event Dataset uses batch ingestion: expect a data latency of up to 2 hours in your CJA reports.

**Prerequisites and permissions:**

* Before using Customer Journey Analytics for your journeys, you must first configure the integration between Journey Optimizer and Customer Journey Analytics.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Customer Journey Analytics — Acronym: CJA
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Azure Data Lake Storage — Acronym: ADLS

**FAQ:**

* **Can the Journey Optimizer integration with Customer Journey Analytics be set up automatically?** Yes. This integration can be automatically set up. For the automatic setup, see Get started with all time report.
* **What does the Journey Optimizer integration with Customer Journey Analytics provide?** A holistic view of all your journeys with automated report distribution and custom visualizations of the data.
* **Which Journey Optimizer datasets can be configured in the Customer Journey Analytics connection?** The Journey Step Event, the Message Feedback/Tracking datasets, and the Entity and Journey datasets. For the fields of these datasets, see the Adobe Journey Optimizer Schema Reference.
* **What should be confirmed when multiple connections exist for the sandbox?** Confirm that the data view references the connection flagged Use in CJA. Otherwise, the Analyze in CJA button may be disabled in Journey Optimizer.
* **Why do Customer Journey Analytics Sent metrics show lower values than Journey Optimizer?** In Journey Optimizer reports, the Sent metric also includes the Retry metric, while Retries will not be included in the Sent metric in Customer Journey Analytics.
* **Why might historical reporting for a newly added dataset show as incomplete or zero?** The automatic historical backfill for a newly added dataset can take a couple of days to complete. This is expected behavior, not data loss.

**Troubleshooting:**

* **The Analyze in CJA button may be disabled in Journey Optimizer:** if multiple connections exist for your sandbox and the data view does not reference the connection flagged Use in CJA, the Analyze in CJA button may be disabled in Journey Optimizer. Confirm that the data view references the connection flagged Use in CJA.
* **Data may not match when displaying reports from a given date to the current day:** both Journey Optimizer and Customer Journey Analytics sync data from Azure Data Lake Storage (ADLS) for reporting, and processing time for incoming data can be slightly different between products. To reduce discrepancy, use date ranges excluding the current day.
* **Customer Journey Analytics Sent metrics show lower values than Journey Optimizer:** in Journey Optimizer reports, the Sent metric also includes the Retry metric, and Retries will not be included in the Sent metric in Customer Journey Analytics. However, retry data is converged into the Messages successfully sent or Bounces metric. To reduce discrepancy, use date ranges from a week ago or even later.
* **Between 1-2% data discrepancies between products:** reports are being served from a different datasource, which could lead to between 1-2% data discrepancies between products.
* **Historical reporting for a newly added dataset may show as incomplete or zero:** a dataset was recently added to the reporting connection. The automatic historical backfill for a newly added dataset can take a couple of days to complete. Until it finishes, historical reporting for that dataset may show as incomplete or zero, even though new data is already flowing in correctly. This is expected behavior, not data loss.

**Related pages:**

* For the automatic setup of the Journey Optimizer integration with Customer Journey Analytics: Get started with all time report (reports/report-gs-cja.md)
* To export the content of Adobe Journey Optimizer datasets to cloud storage locations for reporting or analysis purposes: Learn how to export datasets to cloud storage locations (data/export-datasets.md)
* For the Journey Step Event: Journey Step Event (data/datasets-query-examples.md)
* For the Message Feedback/Tracking datasets: Message Feedback/Tracking datasets (data/datasets-query-examples.md)
* For the Entity and Journey datasets: Entity and Journey datasets (data/datasets-query-examples.md)
* For the Analyze in CJA button in Journey Optimizer: Analyze in CJA button (reports/report-cja-manage.md)

**Personas:**

* **marketer:** Can create a connection in Customer Journey Analytics with the Journey Step Event, Message Feedback/Tracking datasets, and Entity and Journey datasets. Can create a data view to configure the dimensions and metrics for a report, and create Journey Optimizer-specific metrics. The page states that this integration must first be configured before using Customer Journey Analytics for journeys. Where: "Intents".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Create a connection in Customer Journey Analytics with the Dataset you want to send to Adobe Experience Platform.
* **Next:** To export the content of Adobe Journey Optimizer datasets to cloud storage locations for reporting or analysis purposes: Learn how to export datasets to cloud storage locations (data/export-datasets.md); For the Analyze in CJA button in Journey Optimizer: Analyze in CJA button (reports/report-cja-manage.md)

+++

<!-- ai-section-version: 1 | source-hash: 14564f35 -->
