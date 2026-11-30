---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The journey Live report lets you measure your journey's performance in real time, covering journey, email, push, mobile, and in-app metrics.

**Intents:**

* Open the live report of a journey: from the Journeys menu, open your journey's More actions menu and select View last 24hrs report.
* In the Journey tab, see the path of your targeted profiles step by step through your journey with Journey Performance, and review the Journey Statistics KPIs, the actions executed, the errors in actions and which of your events were successfully executed.
* In the Email tab, analyze the emails sent in your journey with Email - Sending performance, Email - Statistics, Email - Performance by date, Bounce Reasons, Bounce categories, Error Reasons, Excluded Reasons and Email - Best recipient domain.
* Analyze the push notifications sent in your journey with Push notification - Statistics, Push notification - Breakdown by platform, Error Reasons and Excluded Reasons.
* In the Mobile tab, analyze your Mobile messages with SMS - Statistics, SMS - Performance by date, SMS - Bounces reasons, SMS - Error Reasons and SMS - Excluded Reasons.
* In the In-app tab, measure your profiles' engagement with In-app messages with In-app performance, In-app summary and Interactions by type.

**Glossary:**

* Live report *(product-specific)*: the report of your journey, accessible from the Last 24 hrs tab, divided into different widgets detailing your journey's success and errors.
* Entered profiles: total number of individuals who reached the entry event of the journey.
* Exited profiles: total number of individuals who exited the journey.
* Failed individual journeys: total number of individual journeys that were not successfully executed.
* Actions executed: total number of actions successfully executed for a journey.
* Error in actions: total number of errors that occurred for actions.
* Targeted (Email - Statistics table): number of profiles that qualified for the audience before exclusions, suppressions, or consent removals were applied. In journeys with re-entrance enabled, a profile may be targeted multiple times.
* Bounces: total of errors cumulated during the sending process and automatic return processing. In the Email - Statistics table and in the Send time optimization and Optimized vs non optimized widgets, Bounces is given in relation to the total number of sent messages.
* Errors: total number of errors that occurred during the sending process preventing it from being sent to profiles.
* Retries: number of emails in the queue for retries.
* Hard bounce: total number of permanent errors, such as a wrong email address. This involves an error message that explicitly states that the address is invalid, such as Unknown user.
* Soft bounce: total number of temporary errors, such as a full inbox.
* Offer impression: number of times the offer was opened in your emails.
* Impressions (In-app): total number of In-app messages delivered to all users.
* Interactions (In-app): total number of engagements with your In-app message, including any actions taken by the users, such as clicks, dismissals, or any other interactions.

**Guardrails:**

* Live reports display events that took place within the past 24 hours, with a minimum time interval of two minutes from the event occurrence.
* Direct mail channel-level metrics appear only after the scheduled file export, not immediately when profiles enter or exit an Action activity with the Direct mail channel selected. Feedback events are generated after export, so the reporting delay depends on the export frequency configured for journeys.
* In Journey Performance, the profile count for a node is only updated after the profile completes the node, not upon entering it. For instance, a profile on a Wait node is only counted once the specified date is reached and the profile has exited the node.
* The Offers widgets and metrics are only available if a decision was inserted in an email.
* The Send time optimization and Optimized vs non optimized widgets are only available if the Send-Time Optimization option is activated for your delivery.
* To ensure that an In-app Impression is counted, the user must meet two criteria: qualification within the In-app experience, achieved by reaching the specific Action activity with the In-app channel selected in their journey, and meeting the conditions specified in the Trigger rules. Due to the Trigger rules criterion, there may be notable variations between the number of targeted profiles and the count of unique impressions.

**Terminology:**

* Canonical name: Journey live report — variants: live Journey report, journey Live report
* Canonical name: Adobe Journey Optimizer — Acronym: AJO
* Canonical name: Customer Journey Analytics — Acronym: CJA
* Canonical name: Key Performance Indicators — Acronym: KPIs
* Canonical name: Send-Time Optimization — Acronym: STO
* Canonical name: Mobile message — variants: SMS
* Do not confuse: "Live reports" ≠ "Customer Journey Analytics reports": Customer Journey Analytics reports focus on events that occurred at least two hours ago and cover events over a selected time period.

**FAQ:**

* **Which events does the journey live report display?** Events that took place within the past 24 hours, with a minimum time interval of two minutes from the event occurrence.
* **When is the profile count of a node updated in Journey Performance?** Only after the profile completes the node, not upon entering it. A profile on a Wait node is only counted once the specified date is reached and the profile has exited the node.
* **When do Direct mail channel-level metrics appear?** Only after the scheduled file export. The reporting delay depends on the export frequency configured for journeys.
* **Why can the number of targeted profiles differ from the count of unique In-app impressions?** To ensure that an Impression is counted, the user must meet two criteria, one of which is meeting the conditions specified in the Trigger rules. Due to that criterion, there may be notable variations between the number of targeted profiles and the count of unique impressions.
* **When are the Offers widgets and metrics available?** Only if a decision was inserted in an email.
* **Can the widgets of the journey Live report be resized or deleted?** Each widget can be resized and deleted if needed.

**Related pages:**

* Direct mail reporting delay: export frequency configured for journeys (direct-mail/direct-mail-configuration.md)
* To resize or delete widgets: Get started with live report (reports/live-report.md)
* For a detailed list of every metric available in Adobe Journey Optimizer: Get started with live report (reports/live-report.md)
* For more information on bounces: Suppression list (reports/suppression-list.md)
* For the comprehensive list of exclusion reasons: Exclusion reasons (reports/exclusion-list.md)
* For more information on Decision Management: Get started with decision management (offers/get-started/starting-offer-decisioning.md)
* For more information on Send-Time Optimization: Send-Time Optimization (building-journeys/send-time-optimization.md)

**Personas:**

* **marketer:** Can open the journey Live report from the Journeys menu by opening the journey's More actions menu and selecting View last 24hrs report. Can resize and delete each widget of the journey Live report if needed. Can see the path of the targeted profiles step-by-step through the journey with Journey Performance. Can get an analysis of essential metrics associated with the journey over the last 24 hours from the Journey Statistics KPIs. Can identify which of the events was successfully executed within the last 24 hours with the Event executed over the last 24 hours widget. Can get a comprehensive summary of essential data regarding emails in the journeys over the last 24 hours from the Email - Statistics table. Can analyze the success of push notifications based on the profile's operating system in the Push notification - Breakdown by platform graph and table. Can identify the specific errors that occurred during the sending process of Mobile messages in the SMS - Error Reasons graphs and table. Can see in detail how users interacted with the In-app message in the Interactions by type graphs and table. Where: "Intents".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Access the live Journey report from the Journeys menu by opening your journey's More actions menu and selecting View last 24hrs report.
* **Success check:** The journey Live report page will be displayed with the Journey, Email, Push, Mobile and In-app tabs.
* **Next:** For more information on bounces: Suppression list (reports/suppression-list.md); To see the export frequency configured for journeys, on which the Direct mail reporting delay depends: export frequency configured for journeys (direct-mail/direct-mail-configuration.md)

+++

<!-- ai-section-version: 1 | source-hash: f92dfcf4 -->
