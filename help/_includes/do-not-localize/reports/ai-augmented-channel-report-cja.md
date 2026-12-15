---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The Overview report offers a summary of traffic and engagement metrics for all campaigns and journeys within your environment, combined into unified values for actions coming from different channels, and is displayed with the Journeys, Campaigns, Channels, Rule sets and Optimization models tabs.

**Intents:**

* Access the Overview report by navigating to the Reports menu within the Journey Management section.
* Select the name of any journey listed in the Journey table, or of any campaign listed in the Campaign table, to access its report in a new tab.
* Use the Channels table, which breaks down your profiles' engagement with your messages at the channel level, to gain insights into how different channels are performing.
* Use the Outbound errors table to pinpoint the errors that occurred throughout the sending process, and the Outbound exclusions table to view the factors that resulted in the exclusion of user profiles from the targeted audience.
* Use the Journey Capping and Conflicts table to see how journey arbitration rule sets are performing, with journey entrances and exclusions based on the capping rules and priority scores applied to your journeys.
* Use the Send-Time Optimization tables to compare key metrics of Optimized and Control Email or Push messages, such as sends, opens, clicks and bounces, and inform your optimization decisions.

**Glossary:**

* **Highlights KPIs**: Dashboard offering a breakdown of key metrics for all campaigns and journeys within your environment, to quickly assess performance and identify areas for improvement.
* **Journey engagement** (Highlights KPIs), **Journey Engagement** (Journey table) *(product-specific)*: Total number of unique individuals who received messages sent through the journey, representing distinct profiles that reached a designated action point in the journey.
* **Journey Enters** (Highlights KPIs, Journey table) *(product-specific)*: Total number of individuals who reached the entry event of the journey.
* **Journey Exits** (Journey table) *(product-specific)*: Total number of individuals who exited the journey.
* **Journey Failures** (Highlights KPIs, Journey table) *(product-specific)*: Total number of individual journeys that were not successfully executed.
* **People** (Highlights KPIs, Campaign table, Channels table): Number of user profiles who qualify as target profiles for your messages.
* **Click through rate** (Highlights KPIs), **Click through rate (CTR)** (Campaign table, Channels table): Percentage of clicks in your messages.
* **Clicks** (Highlights KPIs, Campaign table, Channels table): Number of times content was clicked on in your messages.
* **Spam complaints** (Highlights KPIs): Number of times a message was declared as spam or junk.
* **Unsubscribes** (Highlights KPIs): Number of clicks on the unsubscription link.
* **Sends** (Campaign table): Total number of sends for each campaign.
* **Delivered** (Campaign table, Channels table): Number of messages successfully sent.
* **Displays** (Campaign table, Channels table): Number of times the message was opened.
* **Estimated Clicks** (Campaign table, Channels table) *(product-specific)*: Number of times content was clicked on in your message, excluding identified bot and non-human interaction (NHI) traffic.
* **Estimated CTR** (Campaign table, Channels table) *(product-specific)*: Click-through rate calculated as estimated clicks relative to the total number of delivered messages.
* **Journey Entries by Rule Set** (Journey Capping and Conflicts table) *(product-specific)*: Column that shows the number of profiles that entered the journey, with three types of entrances: No conflict, Higher priority and Not enforced.
* **No conflict** (entrance type in the Journey Entries by Rule Set column): The profile entered the journey without any rule set conflicts; no active rule sets prevented this entry, and the journey entry occurred regardless of arbitration rules.
* **Higher priority** (entrance type in the Journey Entries by Rule Set column): The profile entered the journey due to its higher priority than other competing journeys; even though there was a conflict (the profile qualified for multiple journeys), this journey was selected due to its higher priority score.
* **Not enforced** (entrance type in the Journey Entries by Rule Set column): The profile entered the journey, but the rule set was not active or not applied to this journey entry at the time of entry.
* **Exclusions** (Journey Capping and Conflicts table) *(product-specific)*: Column that shows the number of profiles that were excluded from entering the journey. Profiles can be excluded for two reasons: Cap reached and Lower priority.
* **Cap reached** (exclusion reason in the Exclusions column): The profile has reached the maximum number of journey entries or concurrent journeys allowed by the capping rule.
* **Lower priority** (exclusion reason in the Exclusions column): The cap has not been reached, but other higher priority journeys meet the constraints; the profile was excluded from this journey and entered a higher priority journey instead.
* **Sends** (Send-Time Optimization tables): Total number of times each message variant was sent.
* **Open** (Send-Time Optimization tables): Total number of open events recorded for the message.
* **Open rate** (Send-Time Optimization tables): The percentage of sent messages for which the profile opened the message at least once.
* **Lift** (Send-Time Optimization tables): Percentage improvement in conversion rate for a given treatment relative to the baseline variant. Lift quantifies the magnitude of a difference; interpret it together with Confidence.
* **Confidence** (Send-Time Optimization tables): Statistical strength of evidence that the Send-Time Optimized variant's open or click rate differs from the Control variant (send time assigned at random). It is computed with a two-proportion Z-test.

**Guardrails:**

* In the Optimization models tab, the metrics of the Send-Time Optimization tables, including Lift and Confidence, are calculated from 60 days of sends and engagement.

**Terminology:**

* Canonical name: Clickthrough rate — Acronym: CTR
* Canonical name: Clickthrough open rate — Acronym: CTOR
* Canonical name: non-human interaction — Acronym: NHI
* Canonical name: Send-Time Optimization — Acronym: STO
* Canonical name: Customer Journey Analytics — Acronym: CJA
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform

**FAQ:**

* **Where do I access the Overview report?** From the Reports menu within the Journey Management section.
* **How do I access the report of a single journey or campaign?** Select the name of the journey in the Journey table, or of the campaign in the Campaign table, to access its report in a new tab.
* **How do Estimated Clicks differ from Clicks in the Campaign and Channels tables?** Estimated Clicks exclude identified bot and non-human interaction (NHI) traffic.
* **For what reasons can a profile be excluded from entering the journey (Exclusions column of the Journey Capping and Conflicts table)?** Profiles can be excluded for two reasons: Cap reached (the profile has reached the maximum number of journey entries or concurrent journeys allowed by the capping rule) and Lower priority (the cap has not been reached, but other higher priority journeys meet the constraints).
* **What does the Not enforced entrance type mean in the Journey Capping and Conflicts table?** The profile entered the journey, but the rule set was not active or not applied to this journey entry at the time of entry.
* **How many days of sends and engagement are Lift and Confidence calculated from?** In the Optimization models tab, the metrics of the Send-Time Optimization tables, including Lift and Confidence, are calculated from 60 days of sends and engagement.

**Related pages:**

* To investigate Journey Capping and Conflicts exclusions at the Data Lake level using Adobe Experience Platform Query Service: [Business rules queries](/help/using/reports/query-examples.md)
* To learn more about journey capping and arbitration: [Learn more about journey capping & arbitration](/help/using/conflict-prioritization/journey-capping.md)

**Personas:**

* **marketer:** Can access the Overview report from the Reports menu within the Journey Management section. Can use the Highlights KPIs to quickly assess performance for all campaigns and journeys and identify areas for improvement. Can select any journey name in the Journey table, or campaign name in the Campaign table, to access its comprehensive report in a new tab. Can use the Channels table to break down profile engagement with messages at the channel level and see how different channels are performing. Can pinpoint the precise errors that occurred throughout the sending process in the Outbound errors table. Can view the factors that resulted in the exclusion of user profiles from the targeted audience in the Outbound exclusions table. Can see how journey arbitration rule sets are performing in the Journey Capping and Conflicts table. Can review journey entrances and exclusions in that table, based on the capping rules and priority scores applied to journeys. Can compare key metrics of Optimized and Control Email or Push messages in the Send-Time Optimization tables to inform optimization decisions. Can interpret Lift together with Confidence, both calculated from 60 days of sends and engagement. Where: "Overview report".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Navigate to the Reports menu within the Journey Management section to access the Overview report.
* **Success check:** The report page is displayed with the Journeys, Campaigns, Channels, Rule sets and Optimization models tabs.
* **Next:** To investigate Journey Capping and Conflicts exclusions at the Data Lake level using Adobe Experience Platform Query Service: [Business rules queries](/help/using/reports/query-examples.md); To learn more about journey capping and arbitration: [Learn more about journey capping & arbitration](/help/using/conflict-prioritization/journey-capping.md)

+++

<!-- ai-section-version: 1 | source-hash: e97a73e9 -->
