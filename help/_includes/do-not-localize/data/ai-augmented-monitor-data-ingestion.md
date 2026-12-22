---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Use the Monitoring workspace to review the movement of data through the ingestion pipeline, on the Journey Optimizer tab for Journey Optimizer data sources and on the Campaign Orchestration tab for data moving from the Data Lake into the relational store that powers Campaign Orchestration.

**Intents:**

* Get a high-level view of record processing and investigate ingestion activity by source, dataflow, or dataset.
* Identify records that were ingested, updated, deleted, skipped, or rejected, and compare activity across the ingestion stages.
* On the Journey Optimizer tab, filter the monitoring results, change the time range, switch between dataflow and sources details, and inspect failed dataflow runs.
* On the Journey Optimizer tab, determine whether a discrepancy is limited to a source, dataflow or ingestion stage.
* On the Campaign Orchestration tab, review the summary cards, the ingestion metrics and trends (including records ingested and records failed), and the dataflow- and dataset-level details (including records received, ingested, updated, deleted, skipped, and failed).

**Glossary:**

* **Monitoring workspace** *(product-specific)*: Workspace that provides a high-level view of record processing in the ingestion pipeline. It has a Journey Optimizer tab and a Campaign Orchestration tab.
* **Trend graphs:** On the Journey Optimizer tab, graphs used to check whether ingestion is continuing over the selected period.
* **Detail table:** On the Journey Optimizer tab, table used to compare records received with records ingested, updated, deleted, skipped, or failed. It can be reviewed at either the dataflow or sources level, depending on the scope of the investigation.
* **Data Lake** *(product-specific)*: Where data ingested into Experience Platform is stored as datasets.
* **Summary cards** *(product-specific)*: On the Campaign Orchestration tab, cards for the Data Lake and Campaign Orchestration stages, used to compare the volume received with the volume processed at each stage.

**Terminology:**

* Canonical name: Monitoring workspace
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform, Platform
* Tab names: Journey Optimizer, Campaign Orchestration

**FAQ:**

* **How do I check whether ingestion is continuing on the Journey Optimizer tab?** Start with the trend graphs, which show whether ingestion is continuing over the selected period.
* **At which level can the detail table be reviewed on the Journey Optimizer tab?** At either the dataflow or sources level, depending on the scope of the investigation.
* **Does a difference between the Data Lake and Campaign Orchestration stages indicate a failure?** Not necessarily. Review the updated, deleted, skipped, and failed counts to understand how the total was processed.
* **What do I do when a dataflow shows failures on the Campaign Orchestration tab?** Open the related details to identify the affected source or dataset. Use the processing rate and failed dataflow run count to determine whether the issue is isolated or part of a broader ingestion problem.

**Related pages:**

* For the datasets in which data ingested into Experience Platform is stored in the Data Lake: [datasets](/help/using/orchestrated/gs-schemas.md)

**Personas:**

* **developer:** Can review dataflow- and dataset-level details on the Campaign Orchestration tab, including records received, ingested, updated, deleted, skipped, and failed. Can open the related details of a dataflow that shows failures to identify the affected source or dataset. Where: "Campaign Orchestration".
* **admin:** Can filter the monitoring results on the Journey Optimizer tab, change the time range, switch between dataflow and sources details, and inspect failed dataflow runs. Can use these details to determine whether a discrepancy is limited to a source, dataflow or ingestion stage. Where: "Journey Optimizer".
* **marketer:** Can use the summary cards on the Campaign Orchestration tab to compare the volume received with the volume processed at the Data Lake and Campaign Orchestration stages. The page states that a difference between the stages does not necessarily indicate a failure. Where: "Campaign Orchestration".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Start with the trend graphs on the Journey Optimizer tab to check whether ingestion is continuing over the selected period.

+++

<!-- ai-section-version: 1 | source-hash: 3d142951 -->
