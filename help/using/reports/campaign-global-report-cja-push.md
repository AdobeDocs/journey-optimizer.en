---
solution: Journey Optimizer
product: journey optimizer
title: Campaign report
description: Learn how to use Push data from the Campaign report
feature: Reporting
topic: Content Management
role: User
level: Intermediate
exl-id: 43b10f54-0c19-46a1-8d51-eb6bf22e6da9
TQID: 'https://experienceleague.adobe.com/wsbWXuQT-JWFmKKu-qIG8OgzKQ7mMY4yFcqKLaM3RDc'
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
# Push notification campaign report {#campaign-global-report-cja-push}

>[!BEGINSHADEBOX]

**On this page:** Learn how to read the Push notification campaign report in Adobe Journey Optimizer to review sending and tracking statistics, tracked links, and bounce, error, and exclusion reasons for your push notifications.

>[!ENDSHADEBOX]

>[!BEGINSHADEBOX]

You can access your Push notification campaign report by clicking the **[!UICONTROL Reports]** button from your campaign, then selecting **[!UICONTROL View all time report]**. [Learn more](report-gs-cja.md)

![Reports menu with the View all time report option in a campaign](assets/report-access.png)

>[!ENDSHADEBOX]

## Sending Statistics {#sending-statistics-push}

![Sending Statistics table of the Push notification campaign report](assets/cja-campaign-push-sending-stat.png)

The **[!UICONTROL Sending Statistics]** table provides a comprehensive summary of essential data regarding your push notification campaigns. It details key metrics such as the size of the targeted audience and number of push notifications successfully delivered, offering valuable insights into the effectiveness and reach of your push notification.

+++ Learn more about Sending Statistics metrics

* **[!UICONTROL Targeted]**: Number of profiles that qualified for the audience before exclusions, suppressions, or consent removals were applied. In journeys with re-entrance enabled, a profile may be targeted multiple times.

* **[!UICONTROL Sends]**: Total number of sends for the push notification.

* **[!UICONTROL Delivered]**: Number of push notifications successfully sent, in relation to the total number of sent push notifications.

* **[!UICONTROL Unique delivered]**: Number of profiles who successfully received at least one push notification.

* **[!UICONTROL Outbound errors]**: Total number of errors that occurred preventing it from being sent to profiles.

* **[!UICONTROL Outbound exclusions]**: Number of profiles which have been excluded by Adobe Journey Optimizer.

+++

## Tracking statistics {#tracking-statistics-push}

![Tracking statistics table of the Push notification campaign report](assets/cja-campaign-push-track-stat.png)

The **[!UICONTROL Tracking statistics]** table offers a detailed snapshot of profile activity tied to your push notifications, providing essential insights into engagement and push notification effectiveness.

+++ Learn more about Tracking statistics metrics

* **[!UICONTROL Click through rate (CTR)]**: Percentage of users who interacted with the push notifications.

* **[!UICONTROL Clicks]**: Number of times a content was clicked on in your push notifications.

* **[!UICONTROL Unique Clicks]**: Number of profiles who clicked on a content in your push notifications.

* **[!UICONTROL Push custom actions]**: Number of custom actions taken by profiles in response to the push notifications.

+++

## Tracked labels {#track-link-label-push}

![Tracked Link Labels table of the Push notification campaign report](assets/cja-campaign-push-link-labels.png)

The **[!UICONTROL Tracked link labels]** table offers a comprehensive overview of the link labels within your push notifications, highlighting those that generate the highest visitor traffic. This feature empowers you to identify and prioritize the most popular links.

+++ Learn more about Tracked link labels metrics

* **[!UICONTROL Unique Clicks]**: Number of profiles who clicked on a content in your push notifications.

* **[!UICONTROL Clicks]**: Number of times a content was clicked on in your push notifications.

+++

## Tracked link URLs {#track-link-url-push}

![Tracked link URLs table of the Push notification campaign report](assets/cja-campaign-push-link-urls.png)

The **[!UICONTROL Tracked link URLs]** table provides a comprehensive overview of the URLs within your push notifications that attract the highest visitor traffic. This enables you to identify and prioritize the most popular links, enhancing your understanding of profile engagement with specific content in your push notifications.

+++ Learn more about Tracked link URLs metrics

* **[!UICONTROL Unique Clicks]**: Number of profiles who clicked on a content in your push notifications.

* **[!UICONTROL Clicks]**: Number of times a content was clicked on in your push notifications.

+++

## Bounce reasons {#bounce-reasons-push}

The **[!UICONTROL Bounces Reasons]** table provides a comprehensive overview of data related to bounced push notifications, delivering valuable insights into the specific reasons behind instances of push notification bounces.

## Error reasons {#error-reasons-push}

The **[!UICONTROL Error Reasons]** table allows you to identify the specific errors that occurred during the sending process of your push notifications, facilitating a thorough analysis of any issues encountered.

+++ Learn more about Error reasons

Each push notification send is classified into one of the following reasons, based on the response returned by the push notification provider ([!DNL Apple Push Notification service (APNs)] or [!DNL Firebase Cloud Messaging (FCM)]):

**APNs**

| HTTP status | APNs reason | Error reason |
| --- | --- | --- |
| 400 / 410 | `Unregistered`, `ExpiredToken`, `BadDeviceToken` | DENYLIST |
| 400 / 413 | `PayloadTooLarge`, `PayloadEmpty`, `InvalidPushType`, `BadTopic`, `MissingTopic` | MALFORMED_NOTIFICATION |
| 400 / 403 | `DeviceTokenNotForTopic`, `BadCertificate`, `TopicDisallowed`, `BadCertificateEnvironment` | INVALID_PUSH_CREDENTIAL |
| 429 / 500 / 503 | `TooManyRequests`, `TooManyProviderTokenUpdates`, `InternalServerError`, `ServiceUnavailable` | PUSH_PROVIDER_ERROR |
| any other | any other / none | PUSH_PROVIDER_ERROR |

**FCM**

| HTTP status | FCM error code | Error reason |
| --- | --- | --- |
| 404 | `UNREGISTERED` (`NOT_FOUND`) | DENYLIST |
| 400 | `INVALID_ARGUMENT` | MALFORMED_NOTIFICATION |
| 403 | `SENDER_ID_MISMATCH` (`PERMISSION_DENIED`) | INVALID_PUSH_CREDENTIAL |
| 429 | `QUOTA_EXCEEDED` (`RESOURCE_EXHAUSTED`) | PUSH_PROVIDER_ERROR |
| 500 | `INTERNAL` | PUSH_PROVIDER_ERROR |
| 503 | `UNAVAILABLE` | PUSH_PROVIDER_ERROR |
| any other | `UNSPECIFIED_ERROR` / any other / none | PUSH_PROVIDER_ERROR |

+++

## Exclude reasons {#exclude-reasons-push}

![Exclude Reasons table of the Push notification campaign report](assets/cja-campaign-push-excluded.png)

The **[!UICONTROL Exclude Reasons]** table visually depicts the diverse factors that led to the exclusion of user profiles from the targeted audience, preventing them from receiving your push notifications.

Refer to [this page](exclusion-list.md) for the comprehensive list of exclusion reasons.

{{$include /help/_includes/do-not-localize/reports/ai-augmented-campaign-global-report-cja-push.md}}
