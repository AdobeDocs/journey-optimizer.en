---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to diagnose why Live activities fail to appear, update, or end, covering profile token, campaign configuration, payload, and delivery issues for unitary and broadcast use cases on iOS and Android.

**Intents:**

* Verify that the profile exists in Adobe Experience Platform and that the required push token is synced to the profile: a Live activity push token on iOS or the standard FCM registration token on Android.
* Check the Live activity configuration of the campaign and validate the API payload structure for unitary and broadcast Live activities.
* Use campaign reports, `message.feedback` profile events, and Assurance to analyze Live activity delivery failures.
* Verify that the per-instance Live activity update token is synced for iOS unitary update and end events.
* Check the processing status of a unitary Live activity request with the GET Message Execution API.
* Investigate production issues or historical delivery by querying the AJO Message Feedback Event Dataset with Adobe Experience Platform Query Service.

**Glossary:**

* **Live activity update token:** A unique token that iOS generates for a specific Live activity instance when the Live activity starts on a device. It is required for sending updates to the Live activity and for ending the Live activity remotely. The `liveActivity.updateToken` event carries it.
* **`liveActivityData`:** A property required by the Adobe SDK `LiveActivityAttributes` protocol, which extends iOS `ActivityAttributes`. It must be included in all implementations. *(product-specific)*
* **`input-push-channel`:** For iOS broadcast Live activities, a unique identifier for a specific broadcast instance. It must exactly match the `channelID` in `liveActivityData`, and it must be created for the `appID` in the Apple Developer Portal.
* **`topic_name`:** For Android broadcast Live activities, the FCM topic subscribed to by the target devices.
* **`executionId`:** The message ID returned in the trigger response, used with the GET Message Execution API. For unitary executions, it is prefixed with `HUOC-`. *(product-specific)*
* **Style provider:** On Android, the app's style provider determines how `content_state` values render in the Live activity notification.

**Guardrails:**

* Keep High Throughput disabled for the Live activity campaign: it is incompatible with Live activities.
* The 8-hour Live activity duration limit applies to iOS only, not Android.
* On iOS, `timestamp` must always be the current Unix epoch time in seconds, for `start`, `update`, and `end` events. A stale or reused timestamp causes update and end requests to fail or be ignored by the device.
* On iOS, the optional `dismissal-date` must be a future timestamp, later than `timestamp`.
* On Android, `timestamp` is in epoch seconds and must strictly increase for each event targeting the same instance or broadcast topic. Older or equal timestamps are ignored.
* For Android broadcasts, a missing or empty `topic_name` is rejected as malformed.
* Batch audiences are evaluated once per day, and the audience snapshot may be up to 24 hours old.
* The AJO Message Feedback Event Dataset stores only ECID in its `identityMap`.

**Prerequisites and permissions:**

* iOS app: iOS 16.1+, `NSSupportsLiveActivities` set to `YES` in `Info.plist`, and `ActivityAttributes` properly implemented.
* iOS Mobile SDK integration: Adobe Experience Platform Mobile SDK (messaging SDK 5.11.0+), with `Messaging.registerLiveActivities` implemented and called with the Live activity push token.
* Android app: Android 16.1 (API level 36.1) or later with `targetSdk` set to `36`, the `POST_NOTIFICATIONS` and `POST_PROMOTED_NOTIFICATIONS` permissions granted, and the notification channel used by the Live activity created.
* Android Mobile SDK integration: Adobe Experience Platform Mobile SDK with Messaging and the Live Activities extension, with the FCM registration token forwarded to the SDK using `MobileCore.setPushIdentifier(token)`.
* Campaign type: API-triggered Transactional for unitary Live activities, API-triggered Marketing for broadcast Live activities.
* For iOS update tokens to be generated and synced, the user must tap "Allow" on the system prompt that iOS displays the first time a Live activity starts on a device. This is a one-time permission per app.
* Dataset queries require SQL access to Journey Optimizer datasets via Adobe Experience Platform Query Service.

**Applicability:**

* Scenario 1 (profile or push token issues), Scenario 2 (campaign configuration and payload issues) and Scenario 3 (delivery failures and error analysis): apply to both unitary and broadcast use cases.
* Scenario 4 (Live activity update token not synced): applies to unitary use cases only, and to iOS only.
* Scenario 5 (checking execution status via the API): applies to unitary use cases only.
* Scenario 6 (broadcast campaign configuration and payload issues) and Scenario 7 (profile not in audience or stale audience snapshot): apply to broadcast use cases only.
* For broadcasts on iOS, profile-token checks apply to remote start events, not to channel-based update or end events.
* The dataset queries apply to both iOS and Android.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Apple Push Notification service — Acronym: APNs
* Do not confuse: `liveActivityPushNotificationDetails` (iOS profile token details, with an `attributeType` field) ≠ `pushNotificationDetails` (used by Android instead; does not require an `attributeType` field).
* Do not confuse: `dismissal-date` (iOS, Unix epoch time in seconds) ≠ `dismiss_after` (Android, a number of seconds the completed Live activity remains visible: a duration, not an epoch timestamp).
* Do not confuse: `timestamp` (Android, epoch seconds, must strictly increase for each event targeting the same instance or broadcast topic) ≠ `when` (Android, optional, the notification's displayed time in epoch seconds; it does not control message ordering).

**FAQ:**

* **Does an accepted trigger API request confirm that the Live activity was delivered?** No. Acceptance of the request (HTTP 202 on Android) does not confirm delivery or device rendering.
* **What does a `feedbackStatus` of `sent` mean?** Journey Optimizer handed the notification to the push provider (APNs on iOS, FCM on Android). It does not confirm that the Live activity was rendered on the device.
* **Why does an iOS unitary Live activity start but not update or end?** A possible cause is that the per-instance Live activity update token has not synced to Adobe's system. If the user taps "Do not Allow" on the iOS system prompt, no update tokens are created and update and end requests fail.
* **Does Android require a separate update token?** No. Android uses the same FCM registration token for the start, update, and end events. To update or end an activity, change `event_type` while keeping `notification_id` unchanged.
* **Why do some audience profiles not receive the broadcast?** This typically occurs when the profile is not a member of the audience linked to the campaign, when the audience is a batch audience with an outdated snapshot, or when the profile's push-token details were updated recently and are not reflected in the audience snapshot yet. Audience membership does not subscribe an Android device to the FCM topic.
* **Which `la_event` value does the dataset record for the initial delivery event?** The dataset records `remotestart`, not `start`, for initial delivery events.

**Troubleshooting:**

* Profile not found in Customer > Profiles: the profile does not exist or ingestion has not completed. Create the profile or wait for ingestion to complete before triggering the Live activity.
* No `liveActivity.pushToStart` events found (iOS): the app is not calling `Messaging.registerLiveActivities` correctly. Fix the SDK integration.
* `liveActivityPushNotificationDetails` (iOS) or `pushNotificationDetails` (Android) missing on the profile: the token has not synced yet. After confirming token registration in Assurance, wait 5-10 minutes, then re-check.
* `liveActivity.updateToken` event not found in the profile (iOS): the event may not have been ingested to the profile yet. Wait 5-10 minutes and re-check; if it is still missing after 15 minutes, there may be an event ingestion issue.
* No `message.feedback` event found: the push notification may not have been attempted. Check whether the profile was excluded in the campaign report.
* `input-push-channel` does not match `channelID` (iOS broadcast): the Live activity will not start. Make sure that both values are identical.
* Changed `notification_id` (Android): the update or end event does not target the original notification. Keep the ID unchanged throughout the lifecycle.
* `DATATYPE_MISMATCH` error in a dataset query: string functions such as `LIKE` were used on `identityMap`, which is a structured MAP type. Use the array and struct accessor syntax.

**Best practices:**

* In iOS payloads, `requestId` is an optional field, recommended as a unique identifier for tracking.

**Related pages:**

* For more payload examples, including Android broadcast payload examples: [Create Live activities](/help/using/mobile-live/create-mobile-live.md)
* To learn more about the Live activity campaign report: [Live activity campaign report page](/help/using/reports/campaign-global-report-cja-activity.md)

**Personas:**

* **marketer:** Can open the Live activity campaign report and select View all time report. Can check the Sending Statistics metrics to understand delivery success. Can check the Error Reasons table when Send errors is greater than 0. Can check the Excluded Reasons table when Send exclusions is greater than 0. Can review the Live activity lifecycle section of the report. The page states that High Throughput is incompatible with Live activities. Where: "Check campaign reports".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** In Journey Optimizer, navigate to Customer > Profiles and search using the namespace and identity value from your API request.

+++

<!-- ai-section-version: 1 | source-hash: fdea19c8 -->
