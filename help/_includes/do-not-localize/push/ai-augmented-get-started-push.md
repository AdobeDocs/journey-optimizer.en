---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Journey Optimizer supports push notifications that help you reach your mobile app users and web visitors, and you can create them in a journey or in a campaign.

**Intents:**

* Create the content of a push notification in a journey, from the Actions: Push right pane, after you add an Action activity with the Push channel selected and define its basic settings.
* Create a push notification in an action campaign, an API-triggered campaign or an orchestrated campaign by selecting Push notification as the action and defining basic settings.
* Define the push notification settings for the iOS, Android and Web platforms in their dedicated tabs.
* Identify use cases where push notifications work best, such as time-sensitive updates and re-engagement.
* Identify situations where another channel may be a better fit than push notifications.
* Verify the push consent status of a profile in the AEP profile viewer.

**Glossary:**

* **Push notification** *(product-specific)*: A message that helps you reach your mobile app users and web visitors at any time, especially when they are not actively using your app or browsing your website. Push notifications may include personalization and Journey-based context.
* **Actions: Push** *(product-specific)*: The right pane of a journey in which you create the content of the push notification.

**Guardrails:**

* Device platforms require opt-in before end-users may receive or view your notifications.

**Prerequisites and permissions:**

* If this is your first time creating a push notification, make sure the Push channel has been configured.

**Terminology:**

* Canonical name: Push notification — variants: Push Notification, push notifications
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform

**FAQ:**

* **Where can push notifications be created?** In a journey, from the Actions: Push right pane, and in a campaign, by selecting Push notification as your action.
* **Which platforms can I define push notification settings for?** iOS, Android and Web, each in its dedicated tab.
* **Do I need to manage opt-out for push notifications?** No action is required on your side, as recipients can unsubscribe through their devices themselves. For example, upon downloading or when using your app, they can select to stop notifications, and they can change the notification settings through the mobile operating system or web browser settings.
* **When can user opt-in be received?** User opt-in may be received as early as after the app is launched for the first time post-install, or in a subsequent session or workflow as appropriate.
* **When are push notifications not the right fit?** Consider another channel when your audience has low push opt-in rates or has shown resistance to notifications, when the message requires long-form content, when the content is sensitive or private and should not be visible on a lock screen, or when most of your users access your service from desktop rather than a mobile app.
* **How can I check whether a profile has opted out of push notifications?** Verify the push consent status of the profile in the AEP profile viewer.

**Examples:**

* Time-sensitive updates: flight delay alerts, order status changes, breaking news. Push notifications are delivered instantly, even when users are not actively using your app.
* Re-engagement: cart abandonment reminders, win-back campaigns. Push notifications prompt users to return to your app after a period of inactivity.
* Cost reduction versus mobile message: high-volume promotional or transactional notifications. Push notifications have no per-message carrier fees, unlike mobile message.
* Rich, interactive content: product promotions with tap-to-buy buttons, rich media previews. Push notifications support images, action buttons and deep links.
* Device-native capabilities: vibration alerts, app icon badges, geofenced location triggers. Push notifications leverage OS-level features not available to other channels.
* High opt-in likelihood: onboarding flows, day-one engagement campaigns. Users are prompted to opt in as early as app install or first launch.

**Related pages:**

* To configure the Push channel before your first push notification: [Configure push notifications](/help/using/push/push-gs.md)
* To create a journey: [Learn how to create a journey](/help/using/building-journeys/journey-gs.md)
* To create an action campaign: [an action campaign](/help/using/campaigns/campaign-action.md#action-campaign-action)
* To create an API-triggered campaign: [an API-triggered campaign](/help/using/campaigns/api-triggered-campaigns.md)
* To create an orchestrated campaign: [an orchestrated campaign](/help/using/orchestrated/create-orchestrated-campaign.md#create)
* To verify a profile's push consent status in the AEP profile viewer: [Check push opt-out status](/help/using/privacy/opt-out.md#push-opt-out-status)
* To create a push notification: [Create a push notification](/help/using/push/create-push.md)
* To design a push notification: [Design your push notification](/help/using/push/design-push.md)
* To send a push notification: [Send your push notification](/help/using/push/send-push.md)

**Personas:**

* **marketer:** Can create push notification content in a journey from the Actions: Push right pane, after adding an Action activity with the Push channel selected. Can create a push notification in a campaign by selecting Push notification as the action and defining basic settings. Can define the push notification settings for the iOS, Android and Web platforms in their dedicated tabs. The page states that device platforms require opt-in before end-users may receive or view notifications. Where: "Intents".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** If this is your first time creating a push notification, make sure the Push channel has been configured.
* **Previous:** If this is your first time creating a push notification, to make sure the Push channel has been configured: [Configure push notifications](/help/using/push/push-gs.md)

+++

<!-- ai-section-version: 1 | source-hash: 42725b6f -->
