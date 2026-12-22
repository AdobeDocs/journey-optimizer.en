---
solution: Journey Optimizer
product: journey optimizer
title: Monitor data ingestion
description: Learn how to review data ingestion status and identify ingestion issues in Adobe Journey Optimizer.
feature: Data Management
role: Developer, Admin, User
level: Intermediate
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: aeebb91a-f216-4d5f-8da1-3a7e6f696ed0
    internal-label: Data management activity
role_v2:
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
---
# Monitor data ingestion

Use the Monitoring workspace to review the movement of data through the ingestion pipeline. The workspace provides a high-level view of record processing and lets you investigate ingestion activity by source, dataflow, or dataset.

The monitoring views can help you identify records that were ingested, updated, deleted, skipped, or rejected, and compare activity across the ingestion stages.

## Journey Optimizer {#ajo}

Use the **Journey Optimizer** tab to review ingestion activity for Journey Optimizer data sources and understand the current processing status.

![Journey Optimizer monitoring](assets/ajo-monitor.png)

You can filter the monitoring results, change the time range, switch between dataflow and sources details, and inspect failed dataflow runs. Use these details to determine whether a discrepancy is limited to a source, dataflow or ingestion stage.

Start with the trend graphs to check whether ingestion is continuing over the selected period. Then use the detail table to compare records received with records ingested, updated, deleted, skipped, or failed. The table can be reviewed at either the dataflow or sources level, depending on the scope of the investigation.

➡️ For complete monitoring guidance, refer to the [Monitoring dashboard](https://experienceleague.adobe.com/en/docs/experience-platform/dataflows/ui/monitor) documentation.

## Campaign Orchestration {#co}

Use the **Campaign Orchestration** tab to monitor data moving from the Data Lake, where data ingested into Experience Platform is stored as [datasets](../orchestrated/gs-schemas.md), into the relational store that powers Campaign Orchestration. For details, see [Monitor Orchestrated Campaign ingestion](https://experienceleague.adobe.com/en/docs/experience-platform/dataflows/ui/monitor-orchestrated-campaign){target="_blank"} in the Experience Platform documentation.

![Campaign Orchestration monitoring](assets/co-monitor.png)

Review the following areas:

* Summary cards for the Data Lake and Campaign Orchestration stages.
* Ingestion metrics and trends, including records ingested and records failed.
* Dataflow- and dataset-level details, including records received, ingested, updated, deleted, skipped, and failed.

Use the summary cards to compare the volume received with the volume processed at each stage. A difference between the stages does not necessarily indicate a failure. Review the updated, deleted, skipped, and failed counts to understand how the total was processed.

When a dataflow shows failures, open the related details to identify the affected source or dataset. Use the processing rate and failed dataflow run count to determine whether the issue is isolated or part of a broader ingestion problem.

➡️ For complete monitoring guidance, refer to the [Monitor Orchestrated Campaign ingestion](https://experienceleague.adobe.com/en/docs/experience-platform/dataflows/ui/monitor-orchestrated-campaign) documentation.

{{$include /help/_includes/do-not-localize/data/ai-augmented-monitor-data-ingestion.md}}
