---
solution: Journey Optimizer
product: journey optimizer
title: Campaign report
description: Learn how to use Direct mail data from the Campaign report
feature: Reporting
topic: Content Management
role: User
level: Intermediate
exl-id: b0771fd9-72bd-4891-a394-f08e3dde6126
TQID: 'https://experienceleague.adobe.com/osXElzbgWRE7mAx4rhJyJfRV7nmBy1EGM9JlS-edLAY'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: b49ca41f-eb7a-4f4b-abeb-a97c06fd0c04
    internal-label: Track and monitor
  - id: a9f73820-6899-47c2-a597-3fec28ab756a
    internal-label: Reporting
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
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: e1e0219c-f879-479f-8427-888ed2a6e9c2
    internal-label: Insights
---
# Direct mail campaign report {#campaign-global-report-cja-direct}

>[!BEGINSHADEBOX]

**On this page:** Learn how to read the Direct mail campaign report in Adobe Journey Optimizer to review sending statistics, delivery status, error reasons, and exclusion reasons for your direct mail messages.

>[!ENDSHADEBOX]

>[!BEGINSHADEBOX]

You can access your Direct mail campaign report by clicking the **[!UICONTROL Reports]** button from your campaign, then selecting **[!UICONTROL View all time report]**. [Learn more](report-gs-cja.md)

![Reports menu with the View all time report option in a campaign](assets/report-access.png)

>[!ENDSHADEBOX]

## Sending Statistics {#sending-statistics-directmail}

![Sending Statistics table of the Direct mail campaign report](assets/cja-direct-sending-stat.png)

The **[!UICONTROL Sending Statistics]** table provides a comprehensive summary of essential data regarding your direct mail campaigns. It details key metrics such as the size of the targeted audience and number of direct mail successfully delivered, offering valuable insights into the effectiveness and reach of your direct mail messages.

+++ Learn more about Sending Statistics metrics

* **[!UICONTROL People]**: Number of user profiles who qualify as target profiles for your messages.

* **[!UICONTROL Targeted]**: Number of profiles that qualified for the audience before exclusions, suppressions, or consent removals were applied. In journeys with re-entrance enabled, a profile may be targeted multiple times.

* **[!UICONTROL Sends]**: Total number of sends for your direct mail messages.

* **[!UICONTROL Delivered]**: Number of direct mail messages successfully sent, in relation to the total number of sent messages.

* **[!UICONTROL Outbound Errors]**: Total number of errors that occurred during the sending process preventing it from being sent to profiles.

* **[!UICONTROL Outbound Exclusions]**: Number of profiles which have been excluded by Adobe Journey Optimizer.

+++

## Delivery status {#delivery-status-directmail}

![Delivery status donut chart of the Direct mail campaign report](assets/cja-direct-delivery-status.png)

The **[!UICONTROL Delivery status]** graph provides a comprehensive view of data related to sent direct mail messages in your campaign, offering insights into key metrics such as delivered and errors. This enables a detailed analysis of the direct mail messages sending process, providing valuable information on the efficiency and performance of your campaigns.

+++ Learn more about Delivery status metrics

* **[!UICONTROL Delivered]**: Number of direct mail messages successfully sent, in relation to the total number of sent direct mail messages.

* **[!UICONTROL Outbound errors]**: Total number of errors that occurred during the sending process preventing your direct mail messages from being sent to profiles.

* **[!UICONTROL Outbound exclusions]**: Number of profiles which have been excluded by Adobe Journey Optimizer.

+++

## Error reasons {#error-reasons-directmail}

The **[!UICONTROL Error Reasons]** table allows you to identify the specific errors that occurred during the sending process of your direct mail messages, facilitating a thorough analysis of any issues encountered.

## Excluded reasons {#exclude-reasons-directmail}

![Excluded Reasons table of the Direct mail campaign report](assets/cja-direct-excluded.png)

The **[!UICONTROL Exclude Reasons]** table visually depicts the diverse factors that led to the exclusion of user profiles from the targeted audience, preventing them from receiving your direct mail messages.

Refer to [this page](exclusion-list.md) for the comprehensive list of exclusion reasons.

{{$include /help/_includes/do-not-localize/reports/ai-augmented-campaign-global-report-cja-direct.md}}
