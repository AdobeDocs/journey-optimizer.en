---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to read the Live activity campaign report in Adobe Journey Optimizer to track sending statistics, Live activity lifecycle events, error reasons, and exclusion reasons.

**Intents:**

* Access the Live activity campaign report by selecting the Reports button from your campaign, then selecting View all time report.
* Assess the overall reach and performance of a Live activity with the Sending Statistics table, which displays information such as the size of the targeted audience and the number of live activities successfully delivered.
* Understand how a Live activity progresses over time with the Live activity lifecycle table, which provides visibility into key events such as when the activity is started, updated, or ended. For a Transactional campaign, the Live activity campaign report shows all lifecycle events, including remote starts, local starts, updates, and ends.
* For Live activity in Marketing campaigns (broadcast use cases), obtain Updates and End counts through headless API calls, as an alternative to using Apple's Push Notification console.
* Identify the specific errors that occurred during the sending process of a Live activity with the Error Reasons table.
* Review the factors that led to the exclusion of user profiles from the targeted audience, preventing them from receiving your Live activity, with the Excluded Reasons table.

**Glossary:**

* **Targeted** (Sending Statistics metric): Number of profiles that qualified for the audience before exclusions, suppressions, or consent removals were applied.
* **Sends** (Sending Statistics metric): Total number of live activity events attempted to be sent to targeted profiles.
* **Delivered** (Sending Statistics metric): Number of live activity events successfully delivered to devices, relative to the total number of attempted sends.
* **Send errors** (Sending Statistics metric): Total number of live activity events that could not be sent due to errors (for example, invalid tokens or connectivity issues).
* **Send exclusions** (Sending Statistics metric): Number of profiles excluded from sending by Adobe Journey Optimizer (for example, due to opt-out status or eligibility rules).
* **Remote starts** (Live activity lifecycle metric with Transactional and Marketing campaigns): Total number of Live activity start events initiated remotely, typically triggered by the server or backend systems.
* **Local starts** (Live activity lifecycle metric with Transactional campaigns): Total number of Live activity start events initiated locally on a user's device, often resulting from user interaction or client-side triggers.
* **Updates** (Live activity lifecycle metric with Transactional campaigns): Total number of Live activity updates sent to devices. Updates can include status changes, new content, or progress notifications.
* **Ends** (Live activity lifecycle metric with Transactional campaigns): Total number of Live activity end events sent to devices.
* **Totals count** (Live activity lifecycle metric with Transactional campaigns): Overall total of all Live activity lifecycle events, including starts, updates, and ends, providing a complete measure of Live activity volume.
* **Remote starts errors** (Live activity lifecycle metric with Marketing campaigns): Total number of errors that occurred when attempting to start Live activity remotely (for example, invalid tokens or connectivity issues).
* **controlBreakdown** *(product-specific)*: section that the response of update or end API calls for broadcast use cases includes, with counters indicating how many update and end calls were executed for the live activity execution. This section is absent for legacy executions without lifecycle data.

**Guardrails:**

* For iOS Live activity in Marketing campaigns, the report shows only Remote starts events and Remote starts errors at start.
* For iOS Live activity in Marketing campaigns, Updates and Ends events are not tracked because APNs distributes updates to all devices without providing feedback. To view Updates and Ends events, use Apple's Push Notification console.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO
* Do not confuse: "Transactional Live activity" ≠ "Marketing Live activity": the Live activity lifecycle reporting differs depending on whether you are using Transactional or Marketing campaigns, and Marketing campaigns use Live activity for broadcast use cases, sending updates to multiple devices simultaneously.

**FAQ:**

* **How do I access the Live activity campaign report?** Select the Reports button from your campaign, then select View all time report.
* **Which metrics does the Sending Statistics table include?** The Sending Statistics metrics include Targeted, Sends, Delivered, Send errors, and Send exclusions.
* **Why does the report not show Updates and Ends events for iOS Live activity in Marketing campaigns?** Updates and Ends events are not tracked because APNs distributes updates to all devices without providing feedback. To view them, use Apple's Push Notification console.
* **For Live activity in Marketing campaigns, how can Updates and End counts be obtained as an alternative to Apple's Push Notification console?** Through headless API calls. When executing update or end API calls for broadcast use cases, the response includes a `controlBreakdown` section with counters indicating how many update and end calls were executed for the live activity execution.
* **For update or end API calls for broadcast use cases, how can the execution status of the live activity execution be retrieved explicitly?** Use the GET endpoint `GET /im/executions/audience/{executionId}` when needed.
* **What does the Excluded Reasons table show?** The diverse factors that led to the exclusion of user profiles from the targeted audience, preventing them from receiving your Live activity.

**Examples:**

* UPDATE / END Response (200 OK) for update or end API calls for broadcast use cases: a sample response with `executionId`, `campaignId`, `campaignVersionId`, `audienceId`, `status` (`"processing"`), `targetedProfileCount` (`150000`), `createdAt`, and `executionLifecycle`, which holds `lastControlAt` and `controlBreakdown` (`"update": 5`, `"end": 1`).
* Execution Status (GET), to retrieve the execution status of the live activity execution explicitly when needed, for update or end API calls for broadcast use cases: `GET /im/executions/audience/{executionId}`

**Related pages:**

* To learn more about accessing your campaign report: [Get started with all time report](/help/using/reports/report-gs-cja.md)

**Personas:**

* **marketer:** Can access the Live activity campaign report by selecting the Reports button from a campaign, then selecting View all time report. Can assess overall reach and performance with the Targeted, Sends, Delivered, Send errors and Send exclusions metrics of the Sending Statistics table. Can track Remote starts, Local starts, Updates, Ends and Totals count in the Live activity lifecycle table for Transactional campaigns. Can view Updates and Ends events for iOS Live activity in Marketing campaigns in Apple's Push Notification console. Can obtain Updates and End counts through headless API calls for broadcast use cases in Marketing campaigns, as an alternative to Apple's Push Notification console. Can identify the specific errors that occurred during the sending process of a Live activity with the Error Reasons table. Can review the factors that led to the exclusion of user profiles from the targeted audience with the Excluded Reasons table. The page states that, for iOS Live activity in Marketing campaigns, the report shows only Remote starts events and Remote starts errors at start. Where: "Intents".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Select the Reports button from your campaign, then select View all time report.
* **Success check:** The Sending Statistics table displays the size of the targeted audience and the number of live activities successfully delivered.

+++

<!-- ai-section-version: 1 | source-hash: bd83676f -->
