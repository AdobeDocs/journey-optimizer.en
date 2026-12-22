---
solution: Journey Optimizer
product: journey optimizer
title: Export datasets to cloud storage locations
description: Learn how to export your datasets using Adobe Experience Platform cloud storage destinations.
feature: Datasets
role: User
level: Beginner
keywords: platform, data lake, create, lake, datasets, profile
exl-id: 66b5c691-ddc4-4e9b-9386-2ce6c307451c
TQID: https://experienceleague.adobe.com/5jeWrWwq-7qu4UcfgYuum2n5o8ITy2HAdSSCfBJbg3U
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: aeebb91a-f216-4d5f-8da1-3a7e6f696ed0
    internal-label: Data management activity
subfeature_v2:
  - id: a1cdc218-59b7-4eef-b5cf-2a7ad74b3371
    internal-label: Journey Optimizer schemas
  - id: d6e5c7fd-c1d6-4137-98cd-138ccde6752f
    internal-label: Datasets
  - id: cf3fbcd7-c075-4ae4-8de5-96e736ab2ea3
    internal-label: Data ingestions
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: a004cc84-67b9-4a33-a3a7-8ec7273ef4dc
    internal-label: Metadata
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
  - id: ebde5b41-29c9-4f5e-9ef6-1197e85409e3
    internal-label: Data management
  - id: fd2e3797-f2ea-4b36-a9af-52acf5e90513
    internal-label: Customer profiles
---
# Export datasets to cloud storage locations {#export-datasets}

>[!BEGINSHADEBOX]

**On this page:** Set up live connections to cloud storage destinations so you can export your Journey Optimizer datasets for reporting, archival, and external data analysis.

>[!ENDSHADEBOX]

Journey Optimizer allows you to establish a live connection with cloud storage locations in order to export the content of your datasets.

By periodically exporting your data, you can ensure that you have a complete and up-to-date record of your customer interactions, making it readily available for reporting, archival, or data analysis purposes.

## Available cloud storage destinations {#destinations}

You can export datasets to 6 cloud storage destinations which are accessible from the **[!UICONTROL Destinations]** menu, in the **[!UICONTROL Catalog]** tab.

![Cloud storage destinations in the Destinations Catalog tab](assets/dataset-export-setup.png)

Detailed information on each destination is available in Adobe Experience Platform documentation:

* [Amazon S3](https://experienceleague.adobe.com/docs/experience-platform/destinations/catalog/cloud-storage/amazon-s3.html){target="_blank"}
* [Azure Blob](https://experienceleague.adobe.com/docs/experience-platform/destinations/catalog/cloud-storage/azure-blob.html){target="_blank"}
* [Azure Data Lake Gen 2](https://experienceleague.adobe.com/docs/experience-platform/destinations/catalog/cloud-storage/adls-gen2.html){target="_blank"}
* [Data Landing Zone](https://experienceleague.adobe.com/docs/experience-platform/destinations/catalog/cloud-storage/data-landing-zone.html){target="_blank"}
* [Google Cloud Storage](https://experienceleague.adobe.com/docs/experience-platform/destinations/catalog/cloud-storage/google-cloud-storage.html){target="_blank"}
* [SFTP](https://experienceleague.adobe.com/docs/experience-platform/destinations/catalog/cloud-storage/sftp.html){target="_blank"}.

 
## Prerequisites {#prerequisites}

To export datasets, you need the [access control permissions](https://experienceleague.adobe.com/docs/experience-platform/access-control/home.html#permissions){target="_blank"} listed below. Read the [access control overview](https://experienceleague.adobe.com/docs/experience-platform/access-control/ui/overview.html){target="_blank"} or contact your product administrator to obtain the required permissions.

|Category|Permission|
|--|--|
|Destinations|Manage and Activate Dataset Destinations|
|Data Management|View Datasets|
|Destinations|View Destinations|

## Key steps to export datasets {#main-steps}

The main steps to export a dataset to a cloud storage location are as follows:

![Five-step process for exporting datasets to a cloud storage destination](assets/dataset-export-process.png)

Detailed information on each step is available in [Adobe Experience Platform documentation](https://experienceleague.adobe.com/docs/experience-platform/destinations/ui/activate/export-datasets.html){target="_blank"}.

1. **Setup your cloud storage destination**. If you have not done so already, connect to a cloud storage destination from the destinations catalog. Learn how to create a new destination connection in [Adobe Experience Platform documentation](https://experienceleague.adobe.com/docs/experience-platform/destinations/ui/connect-destination.html#setup){target="_blank"}.

    <!--![](assets/dataset-export-setup.png)-->

1. **Select the cloud storage destination** where you want to export your datasets. In the destinations catalog, click the **[!UICONTROL Export datasets]** button on the desired card and select the connection to use.

    <!--![](assets/dataset-export-destination.png)-->

    >[!NOTE]
    >
    >If you are using Adobe Journey Optimizer along with Real-Time Customer profiles, destination cards will display an **Activate** button, allowing you to both export datasets and activate audiences for this destination, depending on the permissions you have enabled.

1. **Select the dataset(s)** that you want to export to the selected destination. [Learn more about Journey Optimizer datasets available for exporting](#datasets)

    <!--![](assets/dataset-export-dataset-selection.png)-->

1. **Schedule the export** of your dataset. Specify when the export should start and at which frequency it should occur. [Learn how to schedule a dataset export](https://experienceleague.adobe.com/docs/experience-platform/destinations/ui/activate/export-datasets.html#scheduling){target="_blank"}

    <!--![](assets/dataset-export-schedule.png)-->

1. **Review and confirm the export** by checking the summary that displays at the end of the configuration.

    <!--![](assets/dataset-export-review.png)-->

Once the export is complete, the content of your dataset is deposited on your cloud storage location according to the schedule you have configured. [Learn how to verify successful dataset export](https://experienceleague.adobe.com/docs/experience-platform/destinations/ui/activate/export-datasets.html#verify){target="_blank"}.

## Available datasets for exporting {#datasets}

Understand from the table below which Journey Optimizer datasets you can export. For the fields of each schema, see the [Adobe Journey Optimizer Schema Reference](https://experienceleague.adobe.com/en/tools/ajo-schemas){target="_blank"}.

|Dataset|Description|
| ------- | ------- |
| AJO Channel Tracking Event Dataset | Captures inbound WhatsApp interactions, including responses, reactions, quick replies, and Flow template submissions. |
| AJO Classification Dataset | Dataset for ingesting email and push application feedback events from Journey Optimizer. Created through SDK. |
| AJO Consent Service Dataset | Stores consent information of a profile. |
| AJO Email Tracking Experience Event Dataset | Interaction logs for the Email channel, used for reporting and audience creation purposes. |
| AJO Entity Dataset | Dataset to store entity metadata for messages sent to the end user. [Learn more](datasets-query-examples.md#entity-dataset) |
| AJO Inbound Activity Event Dataset | Dataset for Journey Optimizer web & inApp channels for delivery & interaction events. |
| AJO Interactive Messaging Profile Dataset | Stores profiles created to support API-triggered campaigns |
| AJO Message Feedback Event Dataset | Message delivery logs. Information on all message delivery from Journey Optimizer for reporting and audience creation purposes. Feedback from Email ISPs on bounces is also recorded in this dataset. This dataset includes events for all channels: Email, Mobile message, Direct Mail, etc. **This dataset uses batch ingestion — expect a data latency of up to 2 hours.**|
| AJO Message Export Dataset | Stores sent email and mobile message content that has been marked for export. Data is retained for seven calendar days from ingestion. |
| AJO Profile Counters Extension | Holds a map of objects containing counter_value and expiryDate, keyed by counter_id |
| AJO Push Profile Dataset | Stores push tokens of a profile. |
| AJO Push Tracking Experience Event Dataset | Interaction logs for Push channel which is used for reporting and audience creation purposes. |
| AJO Secondary Recipient Feedback Event Dataset | Email BCC (secondary recipient) events when BCC archiving is enabled. For queries and reconciliation with the sent email. |
| AJO Surfaces Dataset | Empty dataset related to Journey Optimizer Inbound Surfaces schema |
| AOOutputForUPSDataset | Contains all AO audience memberships to be written back to Unified Profile Service |
| Audience Orchestration Profile Dataset | Generated by audience composition for audience composition audiences. Contains all audience composition audiences, their attributes and enrichment data |
| Decision Object Repository - Activities | also known as Decisions in the user interface. But these are the objects a user creates that puts all the building blocks together including the decisioning logic. For example, for a particular placement (location), which offers should be considered (offer collection), and what ranking method to use on those offers. |
| Decision Object Repository - Fallback Offers | this is the repository for the other type of offer that a user creates. Specifically if they are not eligible to see a personalized offer and they need to see something, they will at least see the fallback offer. This dataset contains the attributes for this type of offer |
| Decision Object Repository - Personalized Offers | Repository for a type of offer that a user creates. So this dataset contains the attributes about this type of offer.|
| Decision Object Repository - Placements | Repository of objects that define the location of where an offer needs to be displayed. |
| Experience Decisioning Object Repository - Personalized Offer Items |Stores all offer items, including all attributes and lifecycle status to support cross-channel personalization and reporting. </br> After adding new custom attributes fields to the offer item schema, there may be a delay of up to an hour before these new attributes become visible in the dataset. To avoid potential data loss or inconsistencies, it is recommended to wait at least an hour before making any changes or updates that rely on the newly added attributes. |
| Journey Step Events | Captures All Journey Step Experience Events generated from Journey Optimizer to be consumed by services like Reporting. |
| Journeys | Metadata dataset housing information of each step in a journey |
| ODE DecisionEvents - prod decisioning | Anytime we make a decision based on a request, we count that as a decision event |

## Reporting datasets and payload metadata mapping {#reporting-payload-metadata-mapping}

For custom reporting on code-based experience and decisioning responses, use **`scopeDetails.correlationID`** to join interaction or feedback data to the **AJO Entity Dataset** and retrieve campaign, journey, and message metadata. Use **`exdRequestID`** to tie a single decision request to analytics events.

If `correlationID` is missing (for example, holdout audiences), use exported datasets and documented join keys instead of decoding undocumented payload fields. [Entity dataset query examples](datasets-query-examples.md#entity-dataset) show how to join on `correlationID`.

{{$include /help/_includes/do-not-localize/data/ai-augmented-export-datasets.md}}
