---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to read the email metrics of the email journey report, including the Delivered vs Click trend and Delivery status graphs, sending and tracking statistics, email domains, tracked links, email subjects, and bounce, exclusion and error reasons.

**Intents:**

* Open the email journey report by selecting the View report button within your journey.
* Analyze your profiles' engagement with your emails, including how various domains interact with your content (Delivered vs Click trend graph), and see at a glance how your emails are performing, with key metrics like deliveries and bounces (Delivery status graph).
* Review metrics such as delivery rates and interactions (Sending Statistics table), and metrics on opens, clicks and other engagement indicators (Email - Tracking statistics table).
* Analyze emails categorized by domain to understand the behavior of different domains in response to your email content (Email Domains table).
* Identify the link labels (Tracked labels table) and the URLs (Tracked link URLs table) in your emails that attract the highest visitor traffic, and the email subjects that have attracted the highest visitor traffic (Email subjects table).
* Find the specific reasons behind email bounces (Bounce Reasons table), the factors that resulted in the exclusion of user profiles from the targeted audience and in the message not being received (Excluded reasons table), and the specific errors that occurred during the sending process (Error Reasons table).

**Glossary:**

* Targeted: Number of profiles that qualified for the audience before exclusions, suppressions, or consent removals were applied. In journeys with re-entrance enabled, a profile may be targeted multiple times.
* Sends: Total number of sends for your email.
* Delivered: Number of emails successfully sent, in relation to the total number of sent emails.
* Unique Delivered: Number of distinct profiles who successfully received at least one email, ensuring duplicates are not counted.
* Bounces for outbound channels *(product-specific)*: Total of errors cumulated during the sending process and automatic return processing in relation to the total number of sent messages.
* Outbound Errors *(product-specific)*: Total number of errors that occurred during the sending process and prevented sending to profiles.
* Excluded: In the Delivery status graph, number of profiles which have been excluded by Adobe Journey Optimizer.
* Outbound Exclusions *(product-specific)*: In the Sending Statistics and Email Domains tables, number of profiles which have been excluded by Adobe Journey Optimizer.
* Click through rate (CTR): Percentage of users who interacted with the email.
* Open rate: Percentage of profiles who opened the email at least once, relative to the number of delivered emails.
* Email Opens: In the Email Domains table, number of times your emails were opened in a journey.
* Estimated Email Opens *(product-specific)*: Estimate of total email opens that accounts for both direct opens by profiles and automated opens triggered by mail servers. It adjusts for opens triggered by mail servers for privacy or security scanning by applying an open rate calculated from recipients who manually opened the email to those whose emails were only opened by mail servers.
* Clicks: Number of times a content was clicked on in your emails.
* Unique Clicks: Number of profiles who clicked on a content in an email.
* Estimated Clicks *(product-specific)*: Number of times a content was clicked on in your message, excluding identified bot and non-human interaction (NHI) traffic.
* Estimated CTR *(product-specific)*: Calculated as estimated clicks relative to the total number of delivered messages.
* Estimated CTOR *(product-specific)*: Calculated as estimated clicks relative to the total number of estimated opens.
* Spam complaints: Number of times a message was declared as spam or junk.
* Unsubscribes: Number of clicks on the unsubscription link or on the associated landing page.

**Guardrails:**

* Since Apple introduced new privacy protection features for its native Mail app, including Mail Privacy Protection, senders are no longer able to use tracking pixels to collect data on profiles who have enabled Apple's Mail Privacy Protection. Consequently, the ability of Adobe Journey Optimizer to track email opens using tracking pixels may be impacted.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO
* Canonical name: Clickthrough rate — Acronym: CTR — variants: Click through rate, Click-through rate
* Canonical name: Clickthrough open rate — Acronym: CTOR — variants: Click through open rate, Click-to-open rate
* Canonical name: non-human interaction — Acronym: NHI
* Canonical name: Outbound Errors — variants: Outbound errors
* Canonical name: Email - Tracking statistics — variants: Tracking statistics
* Canonical name: Tracked labels — variants: Tracked link labels

**FAQ:**

* **How do I access the email journey report?** Select the View report button within your journey.
* **Why may the tracking of email opens be impacted?** Since Apple introduced new privacy protection features for its native Mail app, including Mail Privacy Protection, senders are no longer able to use tracking pixels to collect data on profiles who have enabled Apple's Mail Privacy Protection.
* **What is the difference between Clicks and Estimated Clicks?** Clicks is the number of times a content was clicked on in your emails; Estimated Clicks excludes identified bot and non-human interaction (NHI) traffic.
* **How does Estimated Email Opens account for opens triggered by mail servers?** It applies an open rate calculated from recipients who manually opened the email to those whose emails were only opened by mail servers.
* **Can a profile be targeted multiple times?** In journeys with re-entrance enabled, a profile may be targeted multiple times.
* **Which metrics does the Email - Tracking statistics table include?** It includes Click through rate (CTR), Click through open rate (CTOR), Open rate, Estimated Email Opens, Clicks, Estimated Clicks, Estimated CTR, Estimated CTOR, Spam complaints and Unsubscribes.

**Best practices:**

* Recommendation: focus on clicks and conversion metrics instead of open rates for more accurate insights.

**Related pages:**

* For more on accessing the email journey report: [Get started with all time report](/help/using/reports/report-gs-cja.md)
* For more information on bounces: [Suppression list](/help/using/reports/suppression-list.md)
* For the comprehensive list of exclusion reasons: [Exclusion reasons](/help/using/reports/exclusion-list.md)

**Personas:**

* **marketer:** Can open the email journey report by selecting the View report button within a journey. Can analyze profile engagement with emails in the Delivered vs Click trend graph and see how emails are performing in the Delivery status graph. Can review email performance in the Sending Statistics table and profile activity related to emails in the Email - Tracking statistics table. Can understand the behavior of different domains in response to email content in the Email Domains table. Can identify the link labels that generate the highest visitor traffic in the Tracked labels table. Can identify the URLs that attract the highest visitor traffic in the Tracked link URLs table. Can see the email subjects that have attracted the highest visitor traffic in the Email subjects table. Can find the specific reasons behind email bounces in the Bounce Reasons table. Can see the factors that resulted in the exclusion of user profiles from the targeted audience in the Excluded reasons table. Can see the specific errors that occurred during the sending process in the Error Reasons table. Where: "Intents".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Select the View report button within your journey to access your email journey report.
* **Next:** For more information on bounces: [Suppression list](/help/using/reports/suppression-list.md)

+++

<!-- ai-section-version: 1 | source-hash: e8f3d57f -->
