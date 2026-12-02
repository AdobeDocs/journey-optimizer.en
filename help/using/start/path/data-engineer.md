---
solution: Journey Optimizer
product: journey optimizer
title: Journey Optimizer Get Started for Data Engineer
description: As a Data Engineer, learn more how to work with Journey Optimizer
feature: Get Started
role: Developer
level: Intermediate
exl-id: 8beaafc2-e68d-46a1-be5c-e70892575bfb
TQID: 'https://experienceleague.adobe.com/BAnAycmwv9oD4On4LSMwm7bBRKOuw5Tbv5a-r3ND-Dw'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
subfeature_v2:
  - id: d08afb72-92f6-4856-88e3-11ec34313c2f
    internal-label: Event configuration
  - id: af7571a6-3ddb-4c1c-abdf-4d4dde592140
    internal-label: Source connectors
  - id: e30b0a1a-b594-47b8-af94-1e3a2be6df11
    internal-label: Get started
role_v2:
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: a004cc84-67b9-4a33-a3a7-8ec7273ef4dc
    internal-label: Metadata
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: b4dd41a7-ccf8-4e9d-918e-acaab534a307
    internal-label: Data quality
  - id: c1579802-ddd4-4214-8a91-97b2066abe11
    internal-label: Troubleshooting
  - id: c7d04a2c-412a-4c9d-9d7a-4456eaa5adeb
    internal-label: Governance
  - id: d3cdead0-685a-4489-9250-4bb709942f66
    internal-label: Data collection
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
  - id: e1e0219c-f879-479f-8427-888ed2a6e9c2
    internal-label: Insights
  - id: ebde5b41-29c9-4f5e-9ef6-1197e85409e3
    internal-label: Data management
---
# Get started for data engineer {#data-engineer}

>[!BEGINSHADEBOX]

**On this page:** Build the schemas, datasets, identities, and data sources that power Adobe Journey Optimizer so your teams can deliver real-time, personalized customer experiences.

>[!ENDSHADEBOX]

As a **Data Architect** or **Data Engineer**, you set up and maintain the customer profile data and other data sources that power the experiences orchestrated by [!DNL Journey Optimizer]. This includes integrating all your customer and business data—whether from web, CRM, or offline sources—into a unified 360-degree view of the customer. You model customer profile data and business data into schemas, configure source connectors for ingesting data, and ensure data flows smoothly to enable real-time customer insights and engagement. You can start working with [!DNL Adobe Journey Optimizer] once the [System Administrator](administrator.md) granted you access and prepared your environment.

>[!NOTE]
>
>**Implementation order:** [Administrator](administrator.md) → You are here: **Data Engineer** → [Developer](developer.md) → [Marketer](marketer.md)
>
>Complete [Administrator setup](administrator.md) before starting data foundation work.

>[!NOTE]
>
>Learn more about **data ingestion** in [Adobe Experience Platform documentation](https://experienceleague.adobe.com/docs/experience-platform/ingestion/home.html){target="_blank"}.

>[!TIP]
>
>New to data in Journey Optimizer? Start with the [Get started with data management](../../data/gs-data.md) overview to understand schemas, datasets, identities, the profile fragment model, and the full data readiness checklist before diving into configuration.

## Essential data configuration steps

Follow these steps to set up the data foundation for Journey Optimizer:

1. **Create identity namespaces**. In Adobe [!DNL Journey Optimizer], **Identities** link consumers across devices and channels; the result is an identity graph. The linked identity graph is used to personalize experiences based on interactions across all of your business touchpoints. Learn more about identities and identity namespaces [on this page](../../audience/get-started-identity.md).

   In addition, configure **supplemental identifiers** to enable the same profile to enter multiple journey instances based on secondary identifiers like order IDs or booking IDs. Learn about [supplemental identifiers](../../building-journeys/supplemental-identifier.md).

1. **Create schemas** and enable them for profiles. A schema is a set of rules that represent and validate the structure and format of data. At a high-level, schemas provide an abstract definition of a real-world object (such as a person) and outline what data should be included in each instance of that object (such as first name, last name, birthday, and so on).

   * For standard journeys and campaigns: Use [XDM schemas](../../data/get-started-schemas.md)
   * For Orchestrated campaigns: Create [relational schemas](../../orchestrated/gs-schemas.md) to enable multi-entity segmentation

1. **Create datasets** and enable them for profiles. A dataset is a storage and management construct for a collection of data, typically a table, that contains a schema (columns) and fields (rows). Datasets also contain metadata that describes various aspects of the data they store. Once a dataset is created, you can map it to an existing schema and add data into it. Learn more about datasets [on this page](../../data/get-started-datasets.md).

   For advanced scenarios, prepare **datasets for runtime lookups** to enrich journey execution with real-time data from record datasets. Learn about [dataset lookup](../../building-journeys/dataset-lookup.md).

1. **Configure source connectors**. Adobe Journey Optimizer allows data to be ingested from external sources while providing you with the ability to structure, label, and enhance incoming data using Platform services. You can ingest data from a variety of sources such as Adobe applications, cloud-based storages, databases, and many others. Learn more about Source connectors [on this page](../../data/get-started-sources.md).

1. **Create test profiles**. Test profiles are required when using the [test mode](../../building-journeys/testing-the-journey.md) in a journey, and to [preview and test your messages](../../content-management/preview-test.md) before sending. Steps to create test profiles are detailed [on this page](../../audience/creating-test-profiles.md).

1. **Configure computed attributes** (optional). Create derived attributes from profile data to simplify segmentation and personalization. Computed attributes automatically calculate complex metrics like "total purchases in last 90 days" or "average order value". Learn about [computed attributes](../../audience/computed-attributes.md).

1. **Message export datasets** (optional). When message export is enabled at the channel configuration level, sent email and mobile content is automatically exported to a dedicated Experience Platform dataset for compliance, archiving, or downstream analysis. Learn about [message export](../../configuration/message-export.md).

In addition, to be able to send messages in journeys, you must configure **[!UICONTROL Data Sources]**, **[!UICONTROL Events]** and **[!UICONTROL Actions]**. Learn more [in this section](../../configuration/about-data-sources-events-actions.md).

![](../assets/admin-menu.png)

* The **Data Source** configuration allows you to define a connection to a system to retrieve additional information that will be used in your journeys. Learn more about Data Sources [in this section](../../datasource/about-data-sources.md).

* **Events** allow you to trigger your journeys unitarily to send messages, in real-time, to the individual flowing into the journey. In the event configuration, you configure the events expected in the journeys. The incoming events' data is normalized following the Adobe Experience Data Model (XDM). Events come from Streaming Ingestion APIs for authenticated and unauthenticated events (such as Adobe Mobile SDK events). Learn more about events [in this section](../../event/about-events.md).
    
* [!DNL Journey Optimizer] comes with built-in message capabilities: you can create your messages within a journey and design your content. If you are using a third-party system to send your messages, for example Adobe Campaign, create a **custom action**. Learn more about actions [in this section](../../action/action.md).

## Monitor and analyze journey data

Once journeys are running, you can query journey step events in the Data Lake to monitor performance, troubleshoot issues, and analyze customer behavior. Use SQL queries to analyze:

* Profile entry and exit patterns
* Error rates and discard reasons
* Read Audience export job performance
* Custom action performance metrics
* Journey instance states and bottlenecks

Explore ready-to-use [query examples for journey analysis](../../reports/query-examples.md) to get started with data analysis and troubleshooting.

## Collaborate across roles

Your data configuration work is essential for other teams:

>[!BEGINTABS]

>[!TAB Work with Administrators]

Collaborate with [Administrators](administrator.md) on access and governance:

* Request necessary permissions for data management and schema creation
* Coordinate on sandbox access for development and testing
* Align on data governance policies and consent management
* Discuss data retention policies and storage requirements

>[!TAB Work with Developers]

Collaborate with [Developers](developer.md) on data structure and events:

* Provide XDM schemas and event structures they need to implement
* Define which events need to be sent and their required payload format
* Align on data collection requirements and data quality standards
* Test event delivery and data ingestion together

>[!TAB Work with Marketers]

Collaborate with [Marketers](marketer.md) on audiences and data:

* Create computed attributes for personalization and segmentation
* Build audiences based on their campaign and journey requirements
* Configure relational schemas for Orchestrated campaigns
* Support multi-entity segmentation for advanced use cases
* When marketers are choosing between journeys and campaigns, share [Journeys vs Campaigns](../journeys-vs-campaigns.md) and [Journey types: choose the right one](../../building-journeys/journey-types-selection.md) to help them pick the right data architecture for their use case

>[!ENDTABS]

## Other role guides {#other-role-guides}

| Role | Guide |
|------|-------|
| Administrator | [Get started for administrators](administrator.md) |
| Data Engineer | [Get started for data engineers](data-engineer.md) |
| Developer | [Get started for developers](developer.md) |
| Marketer | [Get started for marketers](marketer.md) |

Back to [Roles and responsibilities overview](../quick-start.md) · Back to [Get started](../../../rp_landing_pages/get-started-landing-page.md)

{{$include /help/_includes/do-not-localize/start/ai-augmented-path-data-engineer.md}}
