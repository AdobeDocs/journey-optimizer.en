---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The Email campaign report in Adobe Journey Optimizer presents email KPIs, graphs and tables of sending, delivery and tracking statistics, engagement by domain, subject and link, and exclusion, bounce and error reasons.

**Intents:**

* Open the Email campaign report of a campaign: select the Reports button from the campaign, then select View all time report.
* Check the performance and engagement levels of your email campaigns in the Email KPIs.
* Analyze the sending and delivery of your emails with the Delivery status graph, the Unique Send Statistics table and the Sending Statistics table.
* Analyze how profiles engage with your emails with the Click funnel graph, the Delivered vs Click trend graph, the Unique Tracking statistics table and the Email - Tracking statistics table.
* Analyze engagement by domain, subject and link with the Email Domains, Email subjects, Tracked labels and Tracked link URLs tables, and identify and prioritize the most popular links with the Tracked labels and Tracked link URLs tables.
* Find out why profiles were excluded, why emails bounced and which errors occurred during the sending process with the Excluded reasons, Bounce Reasons and Error Reasons tables respectively.

**Glossary:**

* **Email KPIs** *(product-specific)*: Email Key Performance Indicators that provide a focused dashboard of unique and aggregated metrics reflecting the performance and engagement levels of your email campaigns.
* **Click funnel** graph *(product-specific)*: analysis of how profiles engaged with your email content at each stage of interaction, from delivery to clicks.
* **Delivery status** graph *(product-specific)*: view of data related to sent emails in your campaign, with key metrics such as delivered and bounces.
* **Delivered vs Click trend** graph *(product-specific)*: analysis of your profiles' engagement with your emails that uses two axes to show delivered emails and clicks side by side, making it easier to spot unusual patterns or changes in engagement compared to how many emails were sent.
* **Unique Send Statistics** table *(product-specific)*: overview of unique email performance metrics that focuses on individual profiles, such as those uniquely targeted, delivered to, bounced, or excluded.
* **Unique Tracking statistics** table *(product-specific)*: view of profile-level engagement with the emails in your campaign, highlighting unique metrics.
* **Sending Statistics** table *(product-specific)*: summary of data regarding emails in your campaigns, with key metrics such as the interactions with your emails and number of emails successfully delivered.
* **Email - Tracking statistics** table *(product-specific)*: account of profile activity related to emails included in your campaign, including metrics on opens, clicks, and other relevant engagement indicators.
* **Email Domains** table *(product-specific)*: breakdown of emails categorized by domain, to understand the behavior of different domains in response to your email content.
* **Tracked labels** table *(product-specific)*: overview of the link labels within your emails, highlighting those that generate the highest visitor traffic.
* **Tracked link URLs** table *(product-specific)*: overview of the URLs within your email that attract the highest visitor traffic.
* **Email subjects** table *(product-specific)*: overview of email subjects that have attracted the highest visitor traffic.
* **Excluded reasons** table *(product-specific)*: view of the different factors that resulted in the exclusion of user profiles from the targeted audience, resulting in the message not being received.
* **Bounce Reasons** table *(product-specific)*: compilation of the available data related to bounced messages, with the specific reasons behind email bounces.
* **Error Reasons** table *(product-specific)*: view of the specific errors that occurred during the sending process, with information on the nature and occurrence of errors.
* **Unique Click-through rate** (Email KPIs) and **Unique Click through rate (CTR)** (Unique Tracking statistics table): each defined as the percentage of unique profiles who clicked on at least one link in the email, relative to the number of unique delivered emails.
* **Unique Click through open rate (CTOR)** (Unique Tracking statistics table): percentage of unique profiles who clicked on a link after opening the email, based on unique opens.
* **Click through rate (CTR)** (Email - Tracking statistics table): percentage of users who interacted with the email.
* **Unique Open rate** (Email KPIs) and **Unique Open Rate** (Unique Tracking statistics and Email subjects tables): each defined as the percentage of unique profiles who opened the email at least once, relative to the number of unique delivered emails.
* **Estimated Opens** (Email KPIs) and **Estimated Email Opens** (Email - Tracking statistics, Email Domains and Email subjects tables) *(product-specific)*: each defined as an estimate of total email opens that accounts for both direct opens by profiles and automated opens triggered by mail servers; the metric adjusts for opens triggered by mail servers for privacy or security scanning by applying an open rate calculated from recipients who manually opened the email to those whose emails were only opened by mail servers.
* **Unique Estimated Opens** (Email KPIs), **Unique estimated opens** (Click funnel graph) and **Unique Estimated Email Opens** (Unique Tracking statistics and Email subjects tables) *(product-specific)*: each defined as an estimate of the number of unique email recipients who likely opened the email; the metric aims to provide a more accurate count of individual engagement triggered by mail servers for privacy or security scanning by applying a unique open rate calculated from unique profiles who manually opened the email to those whose emails were only opened by mail servers.
* **Clicks**: in the Email KPIs, total number of times any link in the message was clicked, including multiple clicks by the same profile; in the Delivered vs Click trend graph and the Email - Tracking statistics, Tracked labels and Tracked link URLs tables, number of times a content was clicked on in your emails.
* **Unique clicks** (Email KPIs, Click funnel graph): number of unique profiles who clicked on a content in your message.
* **Unique Clicks**: in the Unique Tracking statistics and Email Domains tables, number of unique profiles who clicked on at least one piece of content in the email; in the Tracked labels and Tracked link URLs tables, number of profiles who clicked on a content in an email.
* **Estimated Clicks** (Email - Tracking statistics, Tracked labels and Tracked link URLs tables) *(product-specific)*: number of times a content was clicked on in your message, excluding identified bot and non-human interaction (NHI) traffic.
* **Estimated CTR** (Email - Tracking statistics table) *(product-specific)*: click-through rate calculated as estimated clicks relative to the total number of delivered messages.
* **Delivered**: in the Email KPIs, number of emails successfully sent, in relation to the total number of sent messages; in the Delivered vs Click trend graph, number of emails successfully sent, in relation to the total number of sent emails; in the Sending Statistics table, total number of emails successfully sent, in relation to the total number of sent messages.
* **Unique delivered** (Email KPIs, Click funnel graph, Delivery status graph): number of unique profiles that successfully received at least one message.
* **Unique Delivered** (Unique Send Statistics and Email Domains tables): number of unique profiles who successfully received at least one email.
* **Unique Targeted** (Click funnel graph, Unique Send Statistics table): number of unique profiles that qualified for the audience before exclusions, suppressions, or consent removals were applied.
* **Targeted** (Sending Statistics table): number of profiles that qualified for the audience before exclusions, suppressions, or consent removals were applied; in journeys with re-entrance enabled, a profile may be targeted multiple times.
* **Unique Sends** (Click funnel graph, Unique Send Statistics table): number of unique profiles for whom at least one email was attempted to be sent.
* **Sends** (Sending Statistics table): total number of sends for your email.
* **Unique bounces** (Delivery status graph): number of unique profiles for which at least one message bounced during the sending process.
* **Unique Bounces** (Unique Send Statistics and Email Domains tables): number of unique profiles for whom at least one email resulted in a bounce.
* **Bounces** (Sending Statistics table): total of errors cumulated during the sending process and automatic return processing in relation to the total number of sent messages.
* **Unique Bounce rate** (Email KPIs) and **Unique Bounce Rate** (Unique Send Statistics table): each defined as the percentage of unique profiles whose email bounced at least once, based on the total number of unique sends.
* **Bounce rate** (Sending Statistics table): percentage of emails that resulted in a bounce, relative to the total number of sent emails.
* **Unique send errors** (Delivery status graph): number of unique profiles that experienced at least one sending error during the outbound process.
* **Unique Send Errors** (Unique Send Statistics and Email Domains tables): number of unique profiles that encountered at least one sending error during the outbound process.
* **Send Errors** (Sending Statistics table): total number of errors that occurred during the sending process, preventing sending to profiles.
* **Unique send exclusions** (Delivery status graph): number of unique profiles excluded from receiving messages due to predefined rules or audience criteria.
* **Unique Send Exclusions** (Unique Send Statistics and Email Domains tables): number of unique profiles excluded from receiving messages due to eligibility rules, audience segmentation, or profile status.
* **Send Exclusions** (Sending Statistics table): total number of profiles which have been excluded by Adobe Journey Optimizer.
* **Unique Email Unsubscribes** (Unique Tracking statistics table): number of unique profiles who clicked the unsubscribe link in your emails or on the associated landing page.
* **Unsubscribes** (Email - Tracking statistics table): number of clicks on the unsubscription link or on the associated landing page.
* **Spam complaints** (Email - Tracking statistics table): number of times a message was declared as spam or junk.

**Guardrails:**

* Since Apple introduced new privacy protection features for its native Mail app, including Mail Privacy Protection, senders are no longer able to use tracking pixels to collect data on profiles who have enabled Apple's Mail Privacy Protection; consequently, the ability of Adobe Journey Optimizer to track email opens using tracking pixels may be impacted.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO
* Canonical name: Key Performance Indicators — Acronym: KPIs
* Canonical name: Clickthrough rate — Acronym: CTR
* Canonical name: Clickthrough open rate — Acronym: CTOR
* Canonical name: non-human interaction — Acronym: NHI

**FAQ:**

* **How do I access the Email campaign report?** Select the Reports button from your campaign, then select View all time report.
* **How does Apple's Mail Privacy Protection affect email open tracking?** Senders are no longer able to use tracking pixels to collect data on profiles who have enabled Apple's Mail Privacy Protection, so the ability of Adobe Journey Optimizer to track email opens using tracking pixels may be impacted. Focusing on clicks and conversion metrics instead of open rates is recommended for more accurate insights.
* **What is the difference between Clicks and Unique clicks in the Email KPIs?** Clicks is the total number of times any link in the message was clicked, including multiple clicks by the same profile; Unique clicks is the number of unique profiles who clicked on a content in your message.
* **What is the difference between Clicks and Estimated Clicks?** In the Email - Tracking statistics, Tracked labels and Tracked link URLs tables, Clicks is the number of times a content was clicked on in your emails, and Estimated Clicks is the number of times a content was clicked on in your message, excluding identified bot and non-human interaction (NHI) traffic.
* **How do Estimated Opens account for opens triggered by mail servers?** Estimated Opens (Email KPIs) and Estimated Email Opens (Email - Tracking statistics, Email Domains and Email subjects tables) adjust for opens triggered by mail servers for privacy or security scanning by applying an open rate calculated from recipients who manually opened the email to those whose emails were only opened by mail servers.
* **Can a profile be targeted more than once?** In the Sending Statistics table, Targeted counts profiles that qualified for the audience before exclusions, suppressions, or consent removals were applied, and in journeys with re-entrance enabled, a profile may be targeted multiple times.

**Best practices:**

* Recommendation: focus on clicks and conversion metrics instead of open rates for more accurate insights.

**Related pages:**

* For more on accessing the Email campaign report from a campaign: [Get started with all time report](/help/using/reports/report-gs-cja.md)
* For the comprehensive list of exclusion reasons: [Exclusion reasons](/help/using/reports/exclusion-list.md)
* For more information on bounces: [Suppression list](/help/using/reports/suppression-list.md)

**Personas:**

* **marketer:** Can open the Email campaign report by selecting the Reports button from the campaign, then selecting View all time report. Can check the performance and engagement levels of email campaigns in the Email KPIs. Can analyze how profiles engaged with email content at each stage of interaction, from delivery to clicks, in the Click funnel graph. Can compare delivered emails and clicks side by side on two axes in the Delivered vs Click trend graph. Can review data related to sent emails, such as delivered and bounces, in the Delivery status graph. Can review unique email performance metrics focused on individual profiles in the Unique Send Statistics table. Can review a summary of email data, such as interactions and emails successfully delivered, in the Sending Statistics table. Can review profile-level engagement in the Unique Tracking statistics table and profile activity related to emails in the Email - Tracking statistics table. Can understand the behavior of different domains in response to email content in the Email Domains table. Can identify and prioritize the most popular links in the Tracked labels and Tracked link URLs tables. Can see which email subjects have attracted the highest visitor traffic in the Email subjects table. Can see why profiles were excluded, why emails bounced and which sending errors occurred in the Excluded reasons, Bounce Reasons and Error Reasons tables respectively. The page states that Apple's Mail Privacy Protection may impact email open tracking, and recommends focusing on clicks and conversion metrics instead of open rates. Where: "Intents".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Select the Reports button from your campaign, then select View all time report.
* **Next:** For more information on bounces: [Suppression list](/help/using/reports/suppression-list.md)

+++

<!-- ai-section-version: 1 | source-hash: 07123d05 -->
