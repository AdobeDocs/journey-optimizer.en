---
solution: Journey Optimizer
product: journey optimizer
title: Journey report
description: Learn how to use push notification data from the journey report
feature: Reporting, Journeys
topic: Content Management
role: User
level: Intermediate
exl-id: 6d4b7669-7852-42f0-9347-399a3994011f
TQID: 'https://experienceleague.adobe.com/rvjOY50CuIvkgBk4BEL5bGrXwpFWaBHcbT80NUOkXyw'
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
# Push notification journey report {#journey-global-report}

>[!BEGINSHADEBOX]

**On this page:** Understand the push notification metrics in the Adobe Journey Optimizer journey report, including sending and tracking statistics, tracked link labels and URLs, and bounce, error, and exclusion reasons.

>[!ENDSHADEBOX]

>[!BEGINSHADEBOX]

You can access your Push notification journey report by clicking the **[!UICONTROL View report]** button within your journey. [Learn more](report-gs-cja.md)

![View report button in the top bar of the journey](assets/report-access-jo.png)

>[!ENDSHADEBOX]

## Sending Statistics {#sending-statistics-push}

![Sending Statistics table for push notifications in the journey report](assets/cja-campaign-push-sending-stat.png)

The **[!UICONTROL Sending Statistics]** table helps you understand how your push notifications are performing. It includes key metrics like delivery rate and audience size, giving you valuable insights into the effectiveness and reach of your journeys.

+++ Learn more about Sending Statistics metrics

* **[!UICONTROL People]**: Number of user profiles who qualify as target profiles for your Mobile messages.

* **[!UICONTROL Targeted]**: Number of profiles that qualified for the audience before exclusions, suppressions, or consent removals were applied. In journeys with re-entrance enabled, a profile may be targeted multiple times.

* **[!UICONTROL Sends]**: Total number of sends for the push notification.

* **[!UICONTROL Delivered]**: Number of push notifications successfully sent, in relation to the total number of sent push notifications.

* **[!UICONTROL Bounces for outbound channels]**: Total of errors cumulated during the sending process and automatic return processing in relation to the total number of push notifications.

* **[!UICONTROL Outbound errors]**: Total number of errors that occurred preventing it from being sent to profiles.

* **[!UICONTROL Outbound exclusions]**: Number of profiles which have been excluded by Adobe Journey Optimizer.

+++

## Tracking statistics {#tracking-statistics-push}

![Tracking statistics table for push notifications in the journey report](assets/cja-campaign-push-track-stat.png)

The **[!UICONTROL Tracking statistics]** table offers a detailed snapshot of profile activity tied to your push notifications, providing essential insights into engagement and push notification effectiveness.

+++ Learn more about Tracking statistics metrics

* **[!UICONTROL Click through rate (CTR)]**: Percentage of users who interacted with the push notification.

* **[!UICONTROL Clickthrough open rate (CTOR)]**: Number of times the push notification was opened.

* **[!UICONTROL Clicks]**: Number of times a content was clicked on in your push notification.

* **[!UICONTROL Unique Clicks]**: Number of profiles who clicked on a content in your push notification.

* **[!UICONTROL Push custom actions]**: Number of custom actions taken by profiles in response to the push notifications.
+++

## Tracked link labels {#track-link-label-push}

![Tracked Link Labels table of clicked link labels in push notifications](assets/cja-campaign-push-link-labels.png)

The **[!UICONTROL Tracked link labels]** table offers a comprehensive overview of the link labels within your push notifications, highlighting those that generate the highest visitor traffic. This feature empowers you to identify and prioritize the most popular links.

+++ Learn more about Tracked link labels metrics

* **[!UICONTROL Unique Clicks]**: Number of profiles who clicked on a content in your push notifications.

* **[!UICONTROL Clicks]**: Number of times a content was clicked on in your push notifications.

+++

## Tracked link URLs {#track-link-url-push}

![Tracked Link Urls table of clicked URLs in push notifications](assets/cja-campaign-push-link-urls.png)

The **[!UICONTROL Tracked link URLs]** table provides a comprehensive overview of the URLs within your push notifications that attract the highest visitor traffic. This enables you to identify and prioritize the most popular links, enhancing your understanding of profile engagement with specific content in your push notifications.

+++ Learn more about Tracked link URLs metrics

* **[!UICONTROL Unique Clicks]**: Number of profiles who clicked on a content in your push notifications.

* **[!UICONTROL Clicks]**: Number of times a content was clicked on in your push notifications.

+++

## Bounce reasons {#bounce-reasons-push}

The **[!UICONTROL Bounces Reasons]** table provides a comprehensive overview of data related to bounced push notifications, delivering valuable insights into the specific reasons behind instances of push notification bounces.

## Error reasons {#error-reasons-push}

The **[!UICONTROL Error Reasons]** table allows you to identify the specific errors that occurred during the sending process of your push notifications, facilitating a thorough analysis of any issues encountered.

Refer to [this section](campaign-global-report-cja-push.md#error-reasons-push) for the detailed list of push error reasons.

## Excluded reasons {#exclude-reasons-push}

![Exclude Reasons table of profile exclusion reasons for push notifications](assets/cja-campaign-push-excluded.png)

The **[!UICONTROL Exclude Reasons]** table visually depicts the diverse factors that led to the exclusion of user profiles from the targeted audience, preventing them from receiving your push notifications.

Refer to [this page](exclusion-list.md) for the comprehensive list of exclusion reasons.

{{$include /help/_includes/do-not-localize/reports/ai-augmented-journey-global-report-cja-push.md}}
