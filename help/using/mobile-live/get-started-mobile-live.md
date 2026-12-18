---
solution: Journey Optimizer
product: journey optimizer
title: Get started with Live activities
description: Learn how to send Live activities in Journey Optimizer
topic: Content Management
role: User
level: Beginner
exl-id: c9766603-df19-4efd-8319-27e9764254b4
TQID: 'https://experienceleague.adobe.com/IB00r0QSfCthvgvyqubGwsaUoiJKBL-E96duLn4R5i0'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d0a62d3c-b79e-47e4-929e-40ef3cffa037
    internal-label: Communication channels
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
  - id: b3538224-471e-4c63-a444-9b19d89ae29c
    internal-label: Activities
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
subfeature_v2:
  - id: c96d2aa5-76a2-443d-8d23-5de95577c909
    internal-label: Mobile SDK
  - id: ed2fba79-65cb-4680-96d2-2ad5d851714d
    internal-label: Live activities
  - id: e30b0a1a-b594-47b8-af94-1e3a2be6df11
    internal-label: Get started
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
---
# Get started with Live activities {#get-started-mobile-live}

>[!BEGINSHADEBOX]

**On this page:** Discover how Live activities deliver persistent, real-time updates on the iPhone Lock Screen and Dynamic Island, and as Live Updates on Android, so you can keep users engaged during ongoing events and plan the configuration and API-triggered campaigns needed to send them with Adobe Journey Optimizer.

>[!ENDSHADEBOX]

Live activities are persistent, glanceable UI elements displayed on the device lock screen. They let your app present real-time, up-to-date information, keeping users informed throughout an ongoing event without requiring them to open the app or receive repeated push notifications.

Unlike traditional push notifications, Live activities represent **state-based engagement**: instead of delivering one-time alerts, they maintain a continuous, contextual presence that updates dynamically as events evolve.

Live activities are sent from API-triggered campaigns only. For the full list of channels by journey and campaign type, refer to [Channels in journeys & campaigns](../channels/gs-channels.md#channels).

<table style="table-layout:fixed"><tr style="border: 0;">
<td style="text-align:center">
<img alt="iOS Live activities on Lock Screen and Dynamic Island" src="assets/do-not-localize/live-activity.png" width="250">
</td>
<td style="text-align:center">
<img alt="Android Live activities" src="assets/do-not-localize/live-activity-android.png" width="250">
</td>
</tr>
<tr>
<td colspan="2">
<p><strong>Key benefits</strong></p>
<p>Live activities shift mobile engagement from notification-based to state-based, enabling brands to:</p>
<ul>
<li>Maintain a <strong>continuous presence</strong> on the Lock Screen throughout high-value events</li>
<li><strong>Update information dynamically</strong> without overwhelming users with repeated notifications</li>
<li>Deliver <strong>richer, more contextual</strong> mobile moments tied to real-world events</li>
<li><strong>Increase engagement and retention</strong> during active transactions or live experiences</li>
</ul>
</td>
</tr>
</table>


With Adobe Journey Optimizer, you can remotely **start**, **update**, and **end** Live activities programmatically through API-triggered campaigns,  supporting both individual and audience-based use cases at scale.

Live activities can **only** be initiated via **API-triggered** campaigns, allowing you to provide custom payloads and perform all personalization through your own payload.
The appropriate **API-triggered** campaign type must be selected based on the intended Live activity use case:

* Select **API-triggered Marketing** for broadcast use cases,  audience-based updates sent at scale:

    * Sports scores and live event countdowns
    * Flight status updates for all passengers on a route
    * Shared experiences across a user segment

* Select **API-triggered Transactional** for individual use cases, 1:1 real-time updates per user:

    * Order tracking and delivery progress
    * Ride or service status updates
    * Real-time booking and appointment confirmations

## Quick start guide

Complete the steps below to configure and implement Live activities in your application:

1. **[Configure Adobe Journey Optimizer](mobile-live-configuration.md)**
    
    Set up your environment by creating a mobile configuration for your iOS or Android app.

1. **[Integrate the Adobe Experience Platform Mobile SDK](mobile-live-configuration-sdk.md)**

    On iOS, integrate with Adobe Experience Platform Mobile SDK to enable real-time, dynamic updates on the Lock Screen and Dynamic Island. On Android, Live activities use the standard FCM registration token, so there is no separate Live activity push token.

1. **[Create a Live activity in Journey Optimizer](create-mobile-live.md)**

    Use API-triggered campaigns in Journey Optimizer to start your Live activity on iOS or Android.

1. **[Track your campaigns](../reports/campaign-global-report-cja-activity.md)**

    Start measuring the impact of your Live activity with built-in reports.

## How-to videos

Discover how to configure iOS Live activities with Adobe Journey Optimizer to deliver rich, real-time updates on the iPhone Lock Screen and Dynamic Island.

+++ Video

>[!VIDEO](https://video.tv.adobe.com/v/3479864/?learn=on)

+++


Learn how to create and deliver Android Live Updates in Adobe Journey Optimizer. This tutorial shows how to configure the Android Live Updates channel, create and activate campaigns, and use APIs to start, update, and end live experiences across customer journeys.

+++ Video

>[!VIDEO](https://video.tv.adobe.com/v/3503646/?learn=on)

+++



{{$include /help/_includes/do-not-localize/mobile-live/ai-augmented-get-started-mobile-live.md}}
