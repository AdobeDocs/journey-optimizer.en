---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to read the Campaign live report in Adobe Journey Optimizer to monitor real-time campaign performance over the last 24 hours across the Email, In-app, Push, Mobile, Web, and Direct mail channels.

**Intents:**

* Open the Campaign Live report from your campaign: select the Reports button, then select View last 24hrs report.
* Get a detailed breakdown of key metrics from the last 24 hours related to your campaign, such as the number of profiles and the actions delivered, with the Campaign's Statistics KPIs of the Campaign tab.
* Understand the specific reasons and categories behind email bounces with the Bounce reasons and Bounce categories widgets of the Email tab.
* Assess your profiles' engagement with In-app messages in the last 24 hours with the In-app performance KPIs of the In-app tab.
* Get insights into your visitors' engagement with your web pages in the last 24 hours, with key metrics such as Impressions and Interactions, with the Web performance KPIs of the Web tab.
* Analyze the success of your push notifications in the last 24 hours based on your profile's operating system with the Push notification - Breakdown by platform graph and table.

**Glossary:**

* **Live reports** *(product-specific)*: reports, accessible from the Last 24 hrs tab, that display events that took place within the past 24 hours.
* **Campaign Live report** *(product-specific)*: report divided into different widgets detailing your campaign's success and errors. Each widget can be resized and deleted if needed.
* **Audience** (Campaign's Statistics KPIs, Campaign tab): number of targeted profiles.
* **Actions delivered** (Campaign's Statistics KPIs, Campaign tab): total number of unique times an action has been delivered.
* **Targeted**: in the Sending metrics by Email table (Email tab), the Push notification - Statistics table and the Push notification - Breakdown by platform metrics, number of profiles that qualified for the audience before exclusions, suppressions, or consent removals were applied. In the SMS - Statistics table and the Direct Mail - Sending statistics table (Direct mail tab), number of user profiles who qualify as target profiles.
* **Excluded**: in the Sending metrics by Email table (Email tab), the Push notification - Statistics table and the SMS - Statistics table, number of user profiles, excluded from the targeted profiles, who did not receive the message. In the Direct Mail - Sending statistics table (Direct mail tab), number of user profiles, excluded from the targeted profiles, who did not receive your Direct mail. In the Push notification - Breakdown by platform metrics, number of profiles which have been excluded by Adobe Journey Optimizer.
* **Delivered**: in the Email - Sending Performance (Email tab), number of emails successfully sent. In the Sending metrics by Email table and the Email - Performance by date widget (Email tab), the Push notification sending performance graph and the Push notification - Statistics table, number of messages successfully sent. In the Push notification - Sending summary metrics and the Push notification - Breakdown by platform metrics, number of messages successfully sent, in relation to the total number of sent messages.
* **Bounces**: in the Email - Sending Performance, the Sending metrics by Email table and the Email - Performance by date widget (Email tab), the Push notification sending performance graph, the Push notification - Statistics table, the SMS - Statistics table and the SMS Performance by date widget, total of errors cumulated during the sending process and automatic return processing. In the Push notification - Sending summary metrics and the Push notification - Breakdown by platform metrics, total of errors cumulated and automatic return processing in relation to the total number of sent messages.
* **Errors**: in the Campaign's Statistics KPIs (Campaign tab), the Email - Sending Performance, the Sending metrics by Email table and the Email - Performance by date widget (Email tab), the Push notification sending performance graph, the Push notification - Statistics table, the SMS - Statistics table, the SMS Performance by date widget and the Direct Mail - Sending statistics table (Direct mail tab), total number of errors that occurred during the sending process preventing it from being sent to profiles. In the Push notification - Sending summary metrics and the Push notification - Breakdown by platform metrics, total number of errors that occurred preventing it from being sent to profiles.
* **Clicks**: in the Sending metrics by Email table and the Email - Performance by date widget (Email tab), number of times a content was clicked on. In the SMS - Statistics table, total number of URL visits.
* **Estimated Clicks** (Sending metrics by Email table, Email tab): number of times a content was clicked on in your message, excluding identified bot and non-human interaction (NHI) traffic.
* **Estimated CTR** (Click-through rate), in the Sending metrics by Email table (Email tab): calculated as estimated clicks relative to the total number of delivered messages.
* **Retries**: in the Email - Sending Performance and the Sending metrics by Email table (Email tab), number of emails in the queue for retries.
* **Unsubscribe** (Sending metrics by Email table) and **Unsubscriptions** (Email - Performance by date widget), Email tab: number of clicks on the unsubscription link.
* **Execution time**: in the Sending metrics by Email table, the Push notification - Statistics table and the SMS - Statistics table, start time of every execution of your recurring email, push notification or Mobile message, respectively. To target only one or multiple recurring emails, push notifications or Mobile messages, select them from the Execution time drop-down.
* **Hard bounce** (Email - Bounce categories and reasons metrics, Email tab): the total number of permanent errors, such as a wrong email address. This involves an error message that explicitly states that the address is invalid, such as Unknown user.
* **Soft bounce** (Email - Bounce categories and reasons metrics, Email tab): the total number of temporary errors, such as a full inbox.
* **Impressions**: in the In-app performance KPIs (In-app tab), total number of In-app messages sent to all users. In the In-app summary graph (In-app tab), total number of In-app messages delivered to all users. In the Web performance KPIs and the Web summary graph (Web tab), total number of web experiences delivered to all users.
* **Interactions**: in the In-app performance KPIs and the In-app summary graph (In-app tab), total number of engagements with your In-app message, which includes any actions taken by the users, such as clicks, dismissals, or any other interactions. In the Web performance KPIs and the Web summary graph (Web tab), total number of engagements with your Web page, which includes any actions taken by the users, such as clicks or any other interactions.
* **Actions** (Push notification - Sending summary metrics and Push notification - Breakdown by platform metrics): total number of actions on the push notification delivered, for example button click or dismissal.
* **Offers statistic** and **Offers statistics over time** (Email tab): widgets that measure your offer's success and impact on your targeted audience, with the metrics Offer sent (total number of sends for the offer), Offer impression (number of times the offer was opened in your emails) and Offer clicks (number of times an offer was clicked on in your emails).
* **Email - Best recipient domain** (Email tab): graph and table that provide a thorough breakdown of the domains most frequently used by profiles to open your emails in the last 24 hours.
* **Interactions by type** (In-app tab): graphs and table that provide a detailed account of how profiles interacted with your In-app message in the last 24 hours, tracking actions such as clicks, dismissals, or any other forms of engagement.
* **Interactions by element** (Web tab): table that presents information regarding your visitors' engagement with the various elements on your web pages in the last 24 hours.

**Guardrails:**

* Live reports display events with a minimum time interval of two minutes from the event occurrence.

**Applicability:**

* Orchestrated campaigns, In-app and Web channels: does not apply. These channels are not available in Orchestrated campaigns, so they do not appear in the reporting of these campaigns.
* Offers widgets and metrics (Email tab): applies only if a decision was inserted in an email.

**Terminology:**

* Canonical name: Campaign Live report — variants: Campaign live report, live campaign report
* Canonical name: Mobile message — variants: SMS, Mobile
* Canonical name: Push notification — variants: Push
* Canonical name: Adobe Journey Optimizer — Acronym: AJO
* Canonical name: Customer Journey Analytics — Acronym: CJA
* Canonical name: Clickthrough rate — Acronym: CTR
* Canonical name: non-human interaction — Acronym: NHI
* Do not confuse: "Live reports" ≠ "Customer Journey Analytics reports": Customer Journey Analytics reports focus on events that occurred at least two hours ago and cover events over a selected time period.

**FAQ:**

* **How do I access the live campaign report?** From your campaign, select the Reports button, then select View last 24hrs report.
* **How do live reports compare with Customer Journey Analytics reports?** Live reports display events that took place within the past 24 hours, with a minimum time interval of two minutes from the event occurrence. Customer Journey Analytics reports focus on events that occurred at least two hours ago and cover events over a selected time period.
* **Which channels appear in reporting for orchestrated campaigns?** In-app and Web channels are not available in Orchestrated campaigns, so they do not appear in the reporting of these campaigns. The channels that Orchestrated campaigns support are listed in Channels in journeys & campaigns.
* **When are the Offers widgets and metrics available?** The Offers widgets and metrics are only available if a decision was inserted in an email.
* **Where can I see the factors that led to the exclusion of user profiles from the targeted audience?** In the Email tab, in the Excluded Reasons graphs and table. For push notifications, in the Excluded Reasons graphs and table of the Push notification - Excluded reasons section. For Mobile messages, in the Excluded Reasons graphs and table of the SMS - excluded reasons section. In the Direct mail tab, in the Direct Mail - Excluded reasons graphs and table. For the comprehensive list of exclusion reasons, refer to the Exclusions list page.
* **Where can I find data related to bounced messages?** For email, the Bounce reasons and Bounce categories widgets of the Email tab compile the available data from the last 24 hours related to bounced messages. For Mobile messages, the Bounces Reasons graphs and table provide an overview of data related to bounced Mobile messages and the specific reasons behind Mobile message bounces in the last 24 hours.

**Related pages:**

* For more information on resizing and deleting widgets: [Live report, Customize dashboard section](/help/using/reports/live-report.md)
* For more information on bounces: [Suppression list](/help/using/reports/suppression-list.md)
* For the comprehensive list of exclusion reasons: [Exclusions list](/help/using/reports/exclusion-list.md)
* For more information on Decision Management: [Get started with Decision Management](/help/using/offers/get-started/starting-offer-decisioning.md)
* To get started with campaigns: [Get started with campaigns](/help/using/campaigns/get-started-with-campaigns.md)
* To create a campaign: [Create a campaign](/help/using/campaigns/create-campaign.md)
* To create API-triggered campaigns: [Create API-triggered campaigns](/help/using/campaigns/api-triggered-campaigns.md)
* To modify or stop a campaign: [Modify or stop a campaign](/help/using/campaigns/manage-campaigns.md)
* For the channels available in journeys and in each type of campaign: [Channels in journeys & campaigns](/help/using/channels/gs-channels.md)
* For the Campaign report: [Campaign report](/help/using/reports/campaign-global-report-cja.md)

**Personas:**

* **marketer:** Can open the Campaign Live report from a campaign by selecting the Reports button, then View last 24hrs report. Can view events that took place within the past 24 hours, with a minimum time interval of two minutes from the event occurrence. Can review widgets detailing campaign success and errors in the Campaign, Email, In-app, Push, Mobile, Web and Direct mail tabs. Can resize and delete each widget if needed. Can review a breakdown of key campaign metrics from the last 24 hours in the Campaign's Statistics KPIs of the Campaign tab. Can review data from the last 24 hours related to bounced messages in the Bounce reasons and Bounce categories widgets of the Email tab. Can identify the specific errors that occurred during the sending process in the last 24 hours in the Error Reasons graphs and tables. Can review the factors that led to the exclusion of user profiles in the last 24 hours in the Excluded Reasons graphs and table. Can target only one or multiple recurring emails, push notifications or Mobile messages by selecting them from the Execution time drop-down. Can analyze push notification success in the last 24 hours by operating system with the Push notification - Breakdown by platform graph and table. Can assess profile engagement with In-app messages in the last 24 hours with the In-app performance KPIs of the In-app tab. Can review visitor engagement with web pages in the last 24 hours with the Web performance KPIs and the Interactions by element table. Can measure offer success with the Offers widgets of the Email tab, which are only available if a decision was inserted in an email. Where: "Campaign live report".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Select the Reports button from your campaign, then select View last 24hrs report.
* **Success check:** The Campaign Live report page is displayed with the Campaign, Email, In-app, Push, Mobile, Web and Direct mail tabs.
* **Next:** For more information on bounces: [Suppression list](/help/using/reports/suppression-list.md)

+++

<!-- ai-section-version: 1 | source-hash: f02ac9ea -->
