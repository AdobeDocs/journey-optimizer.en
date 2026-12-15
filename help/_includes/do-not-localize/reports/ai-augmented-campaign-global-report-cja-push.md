---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to read the Push notification campaign report in Adobe Journey Optimizer to review sending and tracking statistics, tracked links, and bounce, error, and exclusion reasons for your push notifications.

**Intents:**

* Open the Push notification campaign report from your campaign by selecting the Reports button, then View all time report.
* Review the statistics of your push notifications in the Sending Statistics table and in the Tracking statistics table.
* Identify and prioritize the most popular links of your push notifications with the Tracked link labels table and the Tracked link URLs table.
* Review the specific reasons behind push notification bounces in the Bounces Reasons table.
* Analyze the issues encountered during the sending process of your push notifications in the Error Reasons table.
* Review why user profiles were excluded from the targeted audience in the Exclude Reasons table.

**Glossary:**

* **Sending Statistics** *(product-specific)*: Table that provides a summary of essential data regarding your push notification campaigns, with key metrics such as the size of the targeted audience and the number of push notifications successfully delivered.
* **Targeted** *(product-specific)*: In the Sending Statistics table, number of profiles that qualified for the audience before exclusions, suppressions, or consent removals were applied. In journeys with re-entrance enabled, a profile may be targeted multiple times.
* **Sends** *(product-specific)*: In the Sending Statistics table, total number of sends for the push notification.
* **Delivered** *(product-specific)*: In the Sending Statistics table, number of push notifications successfully sent, in relation to the total number of sent push notifications.
* **Unique delivered** *(product-specific)*: In the Sending Statistics table, number of profiles who successfully received at least one push notification.
* **Outbound errors** *(product-specific)*: In the Sending Statistics table, total number of errors that occurred preventing the push notification from being sent to profiles.
* **Outbound exclusions** *(product-specific)*: In the Sending Statistics table, number of profiles which have been excluded by Adobe Journey Optimizer.
* **Tracking statistics** *(product-specific)*: Table that offers a detailed snapshot of profile activity tied to your push notifications, with insights into engagement and push notification effectiveness.
* **Click through rate (CTR)** *(product-specific)*: In the Tracking statistics table, percentage of users who interacted with the push notifications.
* **Clicks** *(product-specific)*: In the Tracking statistics table, the Tracked link labels table and the Tracked link URLs table, number of times a content was clicked on in your push notifications.
* **Unique Clicks** *(product-specific)*: In the Tracking statistics table, the Tracked link labels table and the Tracked link URLs table, number of profiles who clicked on a content in your push notifications.
* **Push custom actions** *(product-specific)*: In the Tracking statistics table, number of custom actions taken by profiles in response to the push notifications.
* **Tracked link labels** *(product-specific)*: Table that gives an overview of the link labels within your push notifications, highlighting those that generate the highest visitor traffic.
* **Tracked link URLs** *(product-specific)*: Table that gives an overview of the URLs within your push notifications that attract the highest visitor traffic, enhancing your understanding of profile engagement with specific content in your push notifications.
* **Bounces Reasons** *(product-specific)*: Table that gives an overview of data related to bounced push notifications, with insights into the specific reasons behind push notification bounces.
* **Error Reasons** *(product-specific)*: Table that identifies the specific errors that occurred during the sending process of your push notifications. Each push notification send is classified into one of the error reasons DENYLIST, MALFORMED_NOTIFICATION, INVALID_PUSH_CREDENTIAL or PUSH_PROVIDER_ERROR, based on the response returned by the push notification provider (APNs or FCM).
* **DENYLIST** *(product-specific)*: Error reason of the Error Reasons table for APNs HTTP status 400 / 410 with `Unregistered`, `ExpiredToken` or `BadDeviceToken`, and for FCM HTTP status 404 with `UNREGISTERED` (`NOT_FOUND`).
* **MALFORMED_NOTIFICATION** *(product-specific)*: Error reason of the Error Reasons table for APNs HTTP status 400 / 413 with `PayloadTooLarge`, `PayloadEmpty`, `InvalidPushType`, `BadTopic` or `MissingTopic`, and for FCM HTTP status 400 with `INVALID_ARGUMENT`.
* **INVALID_PUSH_CREDENTIAL** *(product-specific)*: Error reason of the Error Reasons table for APNs HTTP status 400 / 403 with `DeviceTokenNotForTopic`, `BadCertificate`, `TopicDisallowed` or `BadCertificateEnvironment`, and for FCM HTTP status 403 with `SENDER_ID_MISMATCH` (`PERMISSION_DENIED`).
* **PUSH_PROVIDER_ERROR** *(product-specific)*: Error reason of the Error Reasons table for APNs HTTP status 429 / 500 / 503 with `TooManyRequests`, `TooManyProviderTokenUpdates`, `InternalServerError` or `ServiceUnavailable`; for any other APNs HTTP status with any other APNs reason or none; for FCM HTTP status 429 with `QUOTA_EXCEEDED` (`RESOURCE_EXHAUSTED`), 500 with `INTERNAL` and 503 with `UNAVAILABLE`; and for any other FCM HTTP status with `UNSPECIFIED_ERROR`, any other FCM error code or none.
* **Exclude Reasons** *(product-specific)*: Table that visually depicts the diverse factors that led to the exclusion of user profiles from the targeted audience, preventing them from receiving your push notifications.

**Terminology:**

* Canonical name: Click through rate — Acronym: CTR
* Canonical name: Apple Push Notification service — Acronym: APNs
* Canonical name: Firebase Cloud Messaging — Acronym: FCM
* Canonical name: Adobe Journey Optimizer — Acronym: AJO
* Canonical name: Tracked link labels — variants: Tracked labels
* Canonical name: Bounces Reasons — variants: Bounce reasons

**FAQ:**

* **How do I access the Push notification campaign report?** Select the Reports button from your campaign, then select View all time report.
* **What does Targeted count in the Sending Statistics table?** The number of profiles that qualified for the audience before exclusions, suppressions, or consent removals were applied. In journeys with re-entrance enabled, a profile may be targeted multiple times.
* **What do Clicks and Unique Clicks count?** In the Tracking statistics table, the Tracked link labels table and the Tracked link URLs table, Clicks is the number of times a content was clicked on in your push notifications, and Unique Clicks is the number of profiles who clicked on a content in your push notifications.
* **How is each push notification send classified in the Error Reasons table?** Each push notification send is classified into DENYLIST, MALFORMED_NOTIFICATION, INVALID_PUSH_CREDENTIAL or PUSH_PROVIDER_ERROR, based on the response returned by the push notification provider (APNs or FCM).
* **Which error reason does the Error Reasons table use for any other HTTP status returned by APNs or FCM?** PUSH_PROVIDER_ERROR, for any other APNs HTTP status with any other APNs reason or none, and for any other FCM HTTP status with `UNSPECIFIED_ERROR`, any other FCM error code or none.
* **Where is the comprehensive list of exclusion reasons?** The Exclude Reasons table shows the factors that led to the exclusion of user profiles from the targeted audience. The comprehensive list of exclusion reasons is on the Exclusion reasons page.

**Related pages:**

* For more on accessing the report from your campaign: [Get started with all time report](/help/using/reports/report-gs-cja.md)
* For the comprehensive list of exclusion reasons: [Exclusion reasons](/help/using/reports/exclusion-list.md)

**Personas:**

* **marketer:** Can open the Push notification campaign report from the campaign by selecting the Reports button, then View all time report. Can review a summary of essential data about push notification campaigns in the Sending Statistics table. Can review profile activity tied to push notifications in the Tracking statistics table. Can identify and prioritize the most popular links of push notifications in the Tracked link labels table and the Tracked link URLs table. Can review the specific reasons behind push notification bounces in the Bounces Reasons table. Can identify the specific errors that occurred during the sending process of push notifications in the Error Reasons table. Can review the factors that led to the exclusion of user profiles from the targeted audience in the Exclude Reasons table. Where: "Intents".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Open the Push notification campaign report by selecting the Reports button from your campaign, then View all time report.

+++

<!-- ai-section-version: 1 | source-hash: 3804a8a3 -->
