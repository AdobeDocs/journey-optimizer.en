---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to design push notification content for iOS, Android, and Web, including the Android layout, the title and body, on-click behavior, media, buttons, silent notifications, custom data, Decisioning and advanced options.

**Intents:**

* Choose the Standard or Expanded layout for an Android push notification with the Push Notification Layout picker.
* Compose the Title and Body fields with the personalization editor, and insert profile attributes inline as personalization tokens by typing `{{` in the Title or Body field.
* Configure the action that occurs when recipients tap the body of the push notification: Open app, Deeplink or Web URL.
* Add media (an image, video, or GIF for iOS) and add buttons with a label and an associated action to the push notification.
* Send a silent notification with the Silent Notification option and add key-value pairs in the Custom data section.
* Configure Advanced options such as Collapsible, Custom sound, Badges, Notification group, Notification channel and Time to live.

**Glossary:**

* **Standard layout** *(product-specific)*: The default Android push layout. It displays a single-line body, with an optional image banner. It corresponds to the layout previously used for notifications: no change occurs unless the Expanded layout is explicitly selected.
* **Expanded layout** *(product-specific)*: An Android push layout that displays a multi-line body that is never truncated, with an optional image displayed as a large icon.
* **Collapsed body** *(product-specific)*: A field available with the Expanded layout for a shorter text shown while the notification is collapsed. If it is left empty, no body text displays in the collapsed state.
* **Silent push notification**: A hidden instruction that is delivered to the application, used for example to notify the application about the availability of new content or to initiate a download in the background. With the Silent Notification option selected, the notification is transferred directly to the application and no alert is displayed on the device screen.
* **Notification category identifier** (iOS): The identifier specified for iOS buttons. Notification categories need to be preconfigured in the iOS app, which defines the buttons to be displayed and the actions taken.
* **Custom data**: The section where you can add custom variables to the payload, depending on your mobile application configuration.
* **Decisioning** *(product-specific)*: A capability to personalize and optimize push notification content, using Priority Scores, Formulas, or AI Models to dynamically select and display the best content to your customers.
* **Collapsible message**: A message that may be replaced by a new message if it has become outdated. With a non-collapsible message, every message is important to the client app and needs to be delivered.
* **Badge**: Used to display directly on the application icon the number of new unread information. The badge value disappears as soon as the user opens or reads the new content from the application.
* **Notification group** (iOS): Starting with iOS 12, notification groups allow you to consolidate message threads and notification topics into thread IDs.

**Guardrails:**

* For Android, you can add up to three buttons.
* If the device screen is locked, push notification buttons are not displayed and only the Title and the Message of the notification are visible. Recipients see the buttons when their device is unlocked.
* If a push notification contains a URL that is configured as a universal link in iOS, the push opens the associated app if installed, regardless of the chosen Web URL action.
* When including media attachments in the push notification payload (such as images in custom data fields like `adb_media`), your mobile application must implement specific client-side handling for the images to render on devices. On Android, the app must implement the automatic display and tracking workflow. On iOS, the app must implement a Notification Service Extension, and the Add mutable-content flag option must be enabled in the Advanced options section.
* The Custom sound needs to be bundled in the app.
* Starting in Android 8.0 (API level 26), all notifications must be assigned to a channel in order to display.
* On iOS, notification expiration (Add Push expiration) is enforced as a hard stop: any message that reaches Apple Push Notification Service (APNS) after its expiration time is not delivered.
* On Android, expiration (Time to live) is treated as a delivery window: Firebase Cloud Messaging (FCM) converts the expiration time into a time-to-live (TTL) value starting when the message is received, which means undelivered campaigns may be sent later than expected or even outside the desired timeframe.
* The Add content-availability flag works even if the app is running in the background and without needing any user interaction. However, this does not apply if the app is not running.

**Applicability:**

* Push Notification Layout picker: applies to Android push notifications only.
* Silent Notification: not supported for web push notifications in Journey Optimizer.
* Collapsible, Custom sound, Badges: apply to iOS and Android.
* Notification group, Add content-availability flag, Add mutable-content flag, Add Push expiration: iOS only.
* Notification channel, Notification visibility, Notification priority, Delivery priority, Time to live: Android only.

**Terminology:**

* Canonical name: Apple Push Notification Service — Acronym: APNS — variants: none
* Canonical name: Firebase Cloud Messaging — Acronym: FCM — variants: none
* Canonical name: Time-to-live — Acronym: TTL — variants: Time to live, time-to-live
* Canonical name: Adobe Experience Manager — Acronym: AEM
* Canonical name: Silent push notification — variants: background notification, silent notification
* Canonical name: Channel configuration — variants: message preset
* Canonical name: Deeplink — variants: deep link

**FAQ:**

* **Which layouts can I use for an Android push notification?** Use the Push Notification Layout picker to choose Standard (default) or Expanded. No change occurs unless the Expanded layout is explicitly selected.
* **What happens when recipients tap the body of the push notification?** The configured on-click behavior applies: Open app launches the application specified in your channel configuration, Deeplink directs users to specific content within your app, and Web URL directs users to an external webpage.
* **How can I force a browser open when a Web URL is a universal link in iOS?** Use a domain not configured for universal links, or remove universal link registration for the domain.
* **How can I add media to an iOS push notification?** Select an asset from Adobe Experience Manager Assets with the Add media button, or enter the media URL directly in the Add media field. You can include personalization tokens in the URL. Once added, the media displays on the right of the notification body.
* **How do I see the complete URL of a long link or media field?** When a URL is too long to display, a tooltip icon is visible next to the field: hover over it to see the complete URL.
* **What does the Add mutable-content flag option do?** It sends the mutable-content flag in the push payload and allows the push notification content to be modified by a notification service application extension provided in iOS SDK.

**Examples:**

* Expanded layout (Android): use it for longer messages, such as detailed offer terms or event information.
* Collapsible message: a sports app that updates users with the latest score, where only the most recent message is relevant.
* Badges: if you are storing the number of unread articles of your customers, you can leverage personalization to send the unique unread articles badge value for each customer.
* Notification group (iOS): groupID: 123 "check out the new spring collection of sweaters" and groupID: 456 "your package was delivered"; all delivery notifications would be bundled under group ID: 456.
* Add mutable-content flag (iOS): mobile app extensions can decrypt data, change the body or title text of a notification, or add a thread identifier to a notification.

**Related pages:**

* To add personalized content to the Title and Body fields: [personalization](/help/using/personalization/personalize.md)
* To add dynamic content to the message: [dynamic content](/help/using/personalization/get-started-dynamic-content.md)
* To generate copy with Generate Content: [Generate text with AI](/help/using/content-management/generative-text.md)
* To generate complete notifications with Generate Content: [Generate full content with AI](/help/using/content-management/generative-full-content.md)
* For the app launched by the Open app behavior: [channel configuration](/help/using/configuration/channel-surfaces.md)
* To select a media asset: [Adobe Experience Manager Assets](/help/using/integrations/assets.md)
* To generate images for push notifications: [engaging images](/help/using/content-management/generative-image.md)
* To set up push notifications in Adobe Experience Platform: [Push Notification flow in Adobe Journey Optimizer](/help/using/push/push-gs.md)
* To create and use decision policies in push notifications: [Get started with decisions policies](/help/using/experience-decisioning/create-decision.md)
* If your push content returns an error code: [Content authoring errors](/help/using/content-management/content-authoring-errors.md)

**Personas:**

* **marketer:** Can choose the Standard or Expanded layout for an Android push notification with the Push Notification Layout picker. Can compose the Title and Body fields with the personalization editor, and insert profile attributes inline by typing `{{` in either field. Can configure the on-click behavior as Open app, Deeplink or Web URL. Can add media and buttons, and select the Silent Notification option to silently notify the application. The page states that for Android, up to three buttons can be added. Where: "Intents".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Select the Title and Body fields to compose your message.

+++

<!-- ai-section-version: 1 | source-hash: 7e904d0d -->
