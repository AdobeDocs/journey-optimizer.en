---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to use the Monitoring workspace to review how data moves through the ingestion pipeline and to investigate ingestion activity for Journey Optimizer and Campaign Orchestration.

**Intents:**

* Review ingestion activity for Journey Optimizer data sources from the **Journey Optimizer** tab
* Monitor data moving from the Data Lake into the Relational Store used by Orchestrated Campaigns from the **Campaign Orchestration** tab
* Identify records that were ingested, updated, deleted, skipped, or rejected
* Compare records received with records ingested, updated, deleted, skipped, or failed, at the dataflow or sources level
* Determine whether an ingestion discrepancy is limited to a source, dataflow, or ingestion stage, or is part of a broader ingestion problem

**Glossary:**

* **Monitoring workspace**: The place where you review the movement of data through the ingestion pipeline by source, dataflow, or dataset *(product-specific)*
* **Journey Optimizer tab**: The tab used to review ingestion activity for Journey Optimizer data sources and the current processing status *(product-specific)*
* **Campaign Orchestration tab**: The tab used to monitor data moving from the Data Lake into the Relational Store used by Orchestrated Campaigns *(product-specific)*
* **Summary cards**: On the Campaign Orchestration tab, cards for the Data Lake and Campaign Orchestration stages, used to compare the volume received with the volume processed at each stage *(product-specific)*
* **Failed dataflow run count**: A figure on the Campaign Orchestration tab that, together with the processing rate, helps determine whether an ingestion issue is isolated or part of a broader problem *(product-specific)*

**Guardrails:**

* A difference between the Data Lake and Campaign Orchestration stages does not necessarily indicate a failure. Review the updated, deleted, skipped, and failed counts to understand how the total was processed.
* On the Journey Optimizer tab, the detail table can be reviewed at either the dataflow level or the sources level, depending on the scope of the investigation.

**Terminology:**

* Canonical name: Monitoring workspace
* Canonical name: Data Lake
* Canonical name: Relational Store

**FAQ:**

* **Q: What can I use the Monitoring workspace for?** — To review the movement of data through the ingestion pipeline and to investigate ingestion activity by source, dataflow, or dataset.
* **Q: Where do I check Journey Optimizer ingestion?** — On the **Journey Optimizer** tab, which shows ingestion activity for Journey Optimizer data sources and the current processing status.
* **Q: Where do I monitor Orchestrated Campaigns ingestion?** — On the **Campaign Orchestration** tab, which monitors data moving from the Data Lake into the Relational Store used by Orchestrated Campaigns.
* **Q: Does a difference between the stages mean ingestion failed?** — Not necessarily. Review the updated, deleted, skipped, and failed counts to understand how the total was processed.
* **Q: What should I check when a dataflow shows failures?** — Open the related details to identify the affected source or dataset, then use the processing rate and failed dataflow run count to determine whether the issue is isolated or part of a broader ingestion problem.
* **Q: What should I check first on the Journey Optimizer tab?** — Start with the trend graphs to check whether ingestion is continuing over the selected period, then use the detail table to compare records received with records ingested, updated, deleted, skipped, or failed.

**Personas:**

* **developer:** Can investigate ingestion activity by source, dataflow, or dataset. On the Campaign Orchestration tab, can review dataflow- and dataset-level details, including records received, ingested, updated, deleted, skipped, and failed. Can open the related details of a dataflow that shows failures to identify the affected source or dataset. Where: "Campaign Orchestration".
* **admin:** Can use the summary cards for the Data Lake and Campaign Orchestration stages to compare the volume received with the volume processed at each stage. Can use the processing rate and failed dataflow run count to determine whether an issue is isolated or part of a broader ingestion problem. The page states that a difference between the stages does not necessarily indicate a failure. Where: "Guardrails".
* **marketer:** Can use the Journey Optimizer tab to filter the monitoring results, change the time range, switch between dataflow and sources details, and inspect failed dataflow runs. Can start with the trend graphs, then use the detail table to compare records received with records ingested, updated, deleted, skipped, or failed. Where: "Journey Optimizer".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Start with the trend graphs on the Journey Optimizer tab to check whether ingestion is continuing over the selected period.
* **Success check:** The trend graphs show whether ingestion is continuing over the selected period, and the detail table lets you compare records received with records ingested, updated, deleted, skipped, or failed.

+++

<!-- ai-section-version: 1 | source-hash: 8bf5f0aa -->
