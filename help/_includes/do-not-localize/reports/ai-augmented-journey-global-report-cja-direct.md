---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to read the direct mail metrics in the journey report, including sending statistics, delivery status, error reasons and exclusion reasons for direct mail messages.

**Intents:**

* Access the Direct mail journey report by selecting the View report button within a journey.
* Use the Sending Statistics table to see key metrics such as the number of targeted recipients and successfully delivered pieces, to gauge the reach and effectiveness of direct mail mailings.
* Analyze the direct mail messages sending process in detail with the Delivery status graph, which gives a comprehensive view of data related to sent direct mail messages in the journey.
* Identify the specific errors that occurred during the sending process of direct mail messages with the Error Reasons table.
* See the factors that led to the exclusion of user profiles from the targeted audience, preventing them from receiving direct mail messages, with the Exclude Reasons table.

**Glossary:**

* People *(product-specific)*: in the Sending Statistics table, the number of user profiles who qualify as target profiles for your messages.
* Targeted *(product-specific)*: in the Sending Statistics table, the number of profiles that qualified for the audience before exclusions, suppressions, or consent removals were applied. In journeys with re-entrance enabled, a profile may be targeted multiple times.
* Sends *(product-specific)*: in the Sending Statistics table, the total number of sends for your direct mail messages.
* Delivered *(product-specific)*: in the Sending Statistics table and the Delivery status graph, the number of direct mail messages successfully sent, in relation to the total number of sent direct mail messages.
* Outbound Errors (Sending Statistics table), Outbound errors (Delivery status graph) *(product-specific)*: the total number of errors that occurred during the sending process, preventing direct mail messages from being sent to profiles.
* Outbound Exclusions (Sending Statistics table), Outbound exclusions (Delivery status graph) *(product-specific)*: the number of profiles that have been excluded by Adobe Journey Optimizer.

**Guardrails:**

* Direct mail channel-level metrics appear only after the scheduled file export, not immediately when profiles enter or exit the Action activity with the Direct mail channel selected.
* For Direct mail, feedback events are generated after the export, so the reporting delay depends on the export frequency configured for journeys.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO
* Canonical name: Exclude Reasons table — variants: Excluded reasons

**FAQ:**

* **How do I access the Direct mail journey report?** Select the View report button within your journey.
* **Why do Direct mail channel-level metrics not appear as soon as profiles enter or exit the Action activity with the Direct mail channel selected?** They appear only after the scheduled file export. Feedback events are generated after export, so the reporting delay depends on the export frequency configured for journeys.
* **Can a profile be targeted more than once?** In journeys with re-entrance enabled, a profile may be targeted multiple times.
* **Where can I see the specific errors that occurred during the sending process of direct mail messages?** In the Error Reasons table.
* **Which part of the report shows why user profiles were excluded from the targeted audience?** The Exclude Reasons table depicts the factors that led to the exclusion of user profiles from the targeted audience, preventing them from receiving your direct mail messages.

**Related pages:**

* To learn more about accessing the Direct mail journey report: [Get started with all time report](/help/using/reports/report-gs-cja.md)
* For the Direct mail reporting delay: [export frequency configured for journeys](/help/using/direct-mail/direct-mail-configuration.md)
* For the comprehensive list of exclusion reasons: [Exclusion reasons](/help/using/reports/exclusion-list.md)

**Personas:**

* **marketer:** Can access the Direct mail journey report by selecting the View report button within a journey. Can use the Sending Statistics table to gauge the reach and effectiveness of direct mail mailings. Can analyze the direct mail messages sending process in detail with the Delivery status graph. Can identify the specific errors that occurred during the sending process in the Error Reasons table. Can see the factors that led to the exclusion of user profiles from the targeted audience in the Exclude Reasons table. Can see Direct mail channel-level metrics only after the scheduled file export. Where: "Direct mail journey report".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Select the View report button within your journey to access the Direct mail journey report.
* **Next:** The Direct mail reporting delay depends on the export frequency configured for journeys: [export frequency configured for journeys](/help/using/direct-mail/direct-mail-configuration.md)

+++

<!-- ai-section-version: 1 | source-hash: 6e4d37a9 -->
