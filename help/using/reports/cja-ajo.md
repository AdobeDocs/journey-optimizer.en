---
solution: Journey Optimizer
product: journey optimizer
title: Work with Customer Journey Analytics
description: Get Started with Customer Journey Analytics
feature: Reporting, Integrations
topic: Content Management
role: User
level: Beginner
exl-id: 5349b0cf-da4e-458c-89be-c75a38e4721a
TQID: 'https://experienceleague.adobe.com/ngycFQdp8CtLTngxpPBlAW9xXtCDzo807YdH1xJ8T8A'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: b49ca41f-eb7a-4f4b-abeb-a97c06fd0c04
    internal-label: Track and monitor
  - id: a9f73820-6899-47c2-a597-3fec28ab756a
    internal-label: Reporting
  - id: fe96aceb-8194-4a8a-a6b0-75302d02804d
    internal-label: Integrations
subfeature_v2:
  - id: d145add9-d5b9-481b-aa8a-e15e6bb7f813
    internal-label: Performance monitoring
  - id: a7289281-9ae4-47b1-b8cf-4028b98af776
    internal-label: Deliverability
  - id: b5afe8bf-bda6-41b5-ba06-922638872d63
    internal-label: Metrics catalog
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
---
# Manually configure [!DNL Customer Journey Analytics] {#cja-ajo}

>[!BEGINSHADEBOX]

**On this page:** Learn how to manually configure the integration between Adobe Journey Optimizer and Customer Journey Analytics by creating a connection and data view to analyze your journey and message data.

>[!ENDSHADEBOX]

[!DNL Journey Optimizer] integration with [!DNL Customer Journey Analytics] provides a holistic view of all your journeys with automated report distribution and custom visualizations of the data.

The following section outlines how to manually leverage Journey Optimizer-generated data for in-depth analysis within Customer Journey Analytics. Note that this integration can be automatically set up. [Learn more](report-gs-cja.md) 

![Customer Journey Analytics project with freeform tables of journey data](assets/cja.png)

After creating your journey in [!DNL Journey Optimizer], you can import your customer data to [!DNL Customer Journey Analytics] to start reports and understand the impact of every interaction a customer has with your journeys. 

➡️ [Discover Customer Journey Analytics](https://experienceleague.adobe.com/en/docs/analytics-platform/using/integrations/ajo#manually-configure-a-data-view-to-be-used-with-journey-optimizer){target="_blank"}

>[!NOTE]
>
>In addition to this integration, you can also export the content of Adobe Journey Optimizer datasets to cloud storage locations and use this information for reporting or analysis purposes. [Learn how to export datasets to cloud storage locations](../data/export-datasets.md)
>

Before using [!DNL Customer Journey Analytics] for your journeys, you must first configure this integration:

1. [Create a connection](https://experienceleague.adobe.com/docs/analytics-platform/using/cja-connections/create-connection.html){target="_blank"} in [!DNL Customer Journey Analytics] with the **[!UICONTROL Dataset]** you want to send to Adobe Experience Platform. 

    The following [!DNL Journey Optimizer] datasets can be configured:
    * [Journey Step Event](../data/datasets-query-examples.md#journey-step-event): allows you to view who enters your journeys and how far they get. 
    * [Message Feedback/Tracking datasets](../data/datasets-query-examples.md#message-feedback-event-dataset): allows you to view delivery information about your messages sent through [!DNL Journey Optimizer]. Note that the Message Feedback Event Dataset uses batch ingestion — expect a data latency of up to 2 hours in your CJA reports.
    * [Entity and Journey datasets](../data/datasets-query-examples.md#entity-dataset): allows you to search Friendly names and use them in your reporting. 

    For the fields of these datasets, see the [Adobe Journey Optimizer Schema Reference](https://experienceleague.adobe.com/en/tools/ajo-schemas){target="_blank"}.

1. [Create a data view](https://experienceleague.adobe.com/docs/analytics-platform/using/cja-dataviews/create-dataview.html){target="_blank"} to configure the dimensions and metrics you want to use for your report.

    You can create Journey Optimizer-specific metrics to better reflect your journeys' data. [Learn more](https://experienceleague.adobe.com/docs/analytics-platform/using/integrations/ajo.html#configure-the-data-view-to-accommodate-journey-optimizer-dimensions-and-metrics){target="_blank"}

>[!NOTE]
>
>If multiple connections exist for your sandbox, confirm that the [data view](https://experienceleague.adobe.com/docs/analytics-platform/using/cja-dataviews/create-dataview.html){target="_blank"} references the [connection](https://experienceleague.adobe.com/en/docs/analytics-platform/using/cja-connections/manage-connections){target="_blank"} flagged **[!UICONTROL Use in CJA]**. Otherwise, the [**Analyze in CJA** button](report-cja-manage.md#analyze) may be disabled in [!DNL Journey Optimizer].

Using [!DNL Journey Optimizer] with [!DNL Customer Journey Analytics] might lead to some discrepancy in reporting data caused by:

* **Both [!DNL Journey Optimizer] and [!DNL Customer Journey Analytics] sync data from Azure Data Lake Storage (ADLS) for reporting.** 
    
    Processing time for incoming data can be slightly different between products. Due to this, data may not match when displaying reports from a given date to the current day. To reduce discrepancy, use date ranges excluding the current day.

* **In [!DNL Journey Optimizer] reports, Sent metric also includes Retry metric.** 

    **[!UICONTROL Retries]** will not be included in **[!UICONTROL Sent]** metric in [!DNL Customer Journey Analytics]. This will cause [!DNL Customer Journey Analytics] **[!UICONTROL Sent]** metrics to show lower values than [!DNL Journey Optimizer]. However, retry data is converged into the **[!UICONTROL Messages successfully sent]** or **[!UICONTROL Bounces]** metric.
    To reduce discrepancy, use date ranges from a week ago or even later.

* **Reports are being served from a different datasource.** 
    
    This could lead to between 1-2% data discrepancies between products.

* **A dataset was recently added to the reporting connection.** 

    The automatic historical backfill for a newly added dataset can take a couple of days to complete. Until it finishes, historical reporting for that dataset may show as incomplete or zero, even though new data is already flowing in correctly. Note that this is expected behavior, not data loss.

{{$include /help/_includes/do-not-localize/reports/ai-augmented-cja-ajo.md}}
