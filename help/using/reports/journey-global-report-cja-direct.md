---
solution: Journey Optimizer
product: journey optimizer
title: Journey report
description: Learn how to use direct data from the journey report
feature: Reporting, Journeys
topic: Content Management
role: User
level: Intermediate
exl-id: 6fae8beb-ca40-40a1-8939-c309fbf46c4f
TQID: 'https://experienceleague.adobe.com/PJzFoRuT00YI5StKCspzxvklhZKh-53PLDvJjTRuGk4'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: b49ca41f-eb7a-4f4b-abeb-a97c06fd0c04
    internal-label: Track and monitor
  - id: a9f73820-6899-47c2-a597-3fec28ab756a
    internal-label: Reporting
  - id: d998adac-2f81-400b-a669-d07bb196e4eb
    internal-label: Journeys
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
# Direct mail journey report {#journey-global-report}

>[!BEGINSHADEBOX]

**On this page:** Learn how to read the direct mail metrics in the journey report, including sending statistics, delivery status, error reasons, and exclusion reasons for your direct mail messages.

>[!ENDSHADEBOX]

>[!BEGINSHADEBOX]

You can access your Direct mail journey report by clicking the **[!UICONTROL View report]** button within your journey. [Learn more](report-gs-cja.md)

![View report button in the top bar of the journey](assets/report-access-jo.png)

>[!ENDSHADEBOX]

>[!NOTE]
>
>Direct mail channel-level metrics appear only after the scheduled file export, not immediately when profiles enter or exit the Direct mail action. Feedback events are generated after export, so the reporting delay depends on the [export frequency configured for journeys](../direct-mail/direct-mail-configuration.md#file-routing-configuration).

## Sending Statistics {#sending-statistics-directmail}

![Sending Statistics table for direct mail in the journey report](assets/cja-direct-sending-stat.png)

The **[!UICONTROL Sending Statistics]** table gives you an insight of your direct mail journeys' performance. See key metrics like the number of targeted recipients and successfully delivered pieces, helping you gauge the reach and effectiveness of your mailings.

+++ Learn more about Sending Statistics metrics

* **[!UICONTROL People]**: Number of user profiles who qualify as target profiles for your messages.

* **[!UICONTROL Targeted]**: Number of profiles that qualified for the audience before exclusions, suppressions, or consent removals were applied. In journeys with re-entrance enabled, a profile may be targeted multiple times.

* **[!UICONTROL Sends]**: Total number of sends for your direct mail messages.

* **[!UICONTROL Delivered]**: Number of direct mail messages successfully sent, in relation to the total number of sent messages.

* **[!UICONTROL Outbound Errors]**: Total number of errors that occurred during the sending process preventing it from being sent to profiles.

* **[!UICONTROL Outbound Exclusions]**: Number of profiles which have been excluded by Adobe Journey Optimizer.

+++

## Delivery status {#delivery-status-directmail}

![Delivery Status donut chart for direct mail in the journey report](assets/cja-direct-delivery-status.png)

The **[!UICONTROL Delivery status]** graph provides a comprehensive view of data related to sent direct mail messages in your journey, offering insights into key metrics such as delivered and errors. This enables a detailed analysis of the direct mail messages sending process, providing valuable information on the efficiency and performance of your journeys.

+++ Learn more about Delivery status metrics

* **[!UICONTROL Delivered]**: Number of direct mail messages successfully sent, in relation to the total number of sent direct mail messages.

* **[!UICONTROL Outbound errors]**: Total number of errors that occurred during the sending process preventing your direct mail messages from being sent to profiles.

* **[!UICONTROL Outbound exclusions]**: Number of profiles which have been excluded by Adobe Journey Optimizer.

+++

## Error reasons {#error-reasons-directmail}

The **[!UICONTROL Error Reasons]** table allows you to identify the specific errors that occurred during the sending process of your direct mail messages, facilitating a thorough analysis of any issues encountered.

## Excluded reasons {#exclude-reasons-directmail}

![Excluded Reasons table of profile exclusion reasons for direct mail](assets/cja-direct-excluded.png)

The **[!UICONTROL Exclude Reasons]** table visually depicts the diverse factors that led to the exclusion of user profiles from the targeted audience, preventing them from receiving your direct mail messages.

Refer to [this page](exclusion-list.md) for the comprehensive list of exclusion reasons.

{{$include /help/_includes/do-not-localize/reports/ai-augmented-journey-global-report-cja-direct.md}}
