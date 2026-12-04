---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to read the Code-based campaign report in Adobe Journey Optimizer to analyze display and click engagement, tracking data, tracked link labels, and decisioning performance for your code-based experiences.

**Intents:**

* Open the Code-based campaign report by selecting the Reports button from your campaign, then selecting View all time report.
* Analyze your profiles' engagement with your code-based experiences in the Display & Click graphs.
* Review profile activity tied to your Code-based experiences in the Tracking data table.
* Identify and prioritize the most popular links with the Tracked link labels table, which highlights the link labels that generate the highest visitor traffic.
* Monitor decisioning performance with the Decisioning KPIs and the Engagement Funnel, Top decision items by CTR, Engagement Funnel by Selection Strategy and Decision Items Performance tables.
* Review the performance of AI-driven ranking models for Model Driven and Holdout traffic in the Ranking Strategy table, and the conversion rate over time for both traffic types in the Conversion rate for Holdout and Model Driven traffic graph.

**Glossary:**

* **Unique Clicks:** In the Display & Click graphs, the Tracking data table and the Tracked link labels table, the number of profiles who clicked on content in your experiences.
* **Clicks (Display & Click graphs, Tracking data table, Tracked link labels table):** Number of times content was clicked on in your experiences.
* **Clicks (Engagement Funnel, Engagement Funnel by Selection Strategy, Decision Items Performance and Ranking Strategy tables):** Total number of times users clicked on personalized experiences that were displayed to them.
* **Displays (Display & Click graphs, Tracking data table, Tracked link labels table):** Number of times the experience was opened.
* **Displays (Engagement Funnel, Engagement Funnel by Selection Strategy, Decision Items Performance and Ranking Strategy tables):** Total number of times personalized experiences were shown or presented to users across various touchpoints.
* **Unique displays:** In the Display & Click graphs, the Tracking data table and the Tracked link labels table, the number of times the experience was opened, where multiple interactions of one profile are not taken into account.
* **People:** In the Tracking data table, the number of user profiles who qualify as target profiles for your experiences.
* **Click through rate (CTR):** In the Tracking data table, the percentage of users who interacted with your experiences.
* **Click-through Rate (CTR):** In the Top decision items by CTR table, the percentage of users who click on a link, ad, or recommendation compared to the number of times it was displayed.
* **Total items:** In the Decisioning KPIs, the total number of individual items that were part of a personalized experience or decisioning process within a specified period.
* **Total clicks:** In the Decisioning KPIs, the total number of times users clicked on items, links, products, or other interactive elements during a specified period of time.
* **Fallback rate:** In the Decisioning KPIs, the percentage of instances where no selection strategies qualified, resulting in the display of a generic or less-specific option.
* **Conversion rate:** In the Ranking Strategy table, the percentage of displays that resulted in user actions (for example, clicks), indicating the model's success in engaging users.
* **Model Driven:** *(product-specific)* In the Ranking Strategy table and the Conversion rate for Holdout and Model Driven traffic graph, the traffic type in which users receive content ranked by the AI model, optimized for relevance and engagement.
* **Holdout:** *(product-specific)* In the Ranking Strategy table and the Conversion rate for Holdout and Model Driven traffic graph, the traffic type in which users receive content served randomly during the model's exploration phase.

**Guardrails:**

* Targeted or Audience metrics, which track profiles chosen for outbound message delivery, are not incremented for code-based campaigns, because code-based experiences function as inbound interactions in which users opt in by accessing your site or app.
* The Ranking Strategy table becomes available only when an AI model is incorporated into the campaign.
* The Conversion rate for Holdout and Model Driven traffic graph becomes available only when an AI model is incorporated into the campaign.
* Currently, the Lift Measurement report is only available for the Personalized optimization AI model. If you require lift measurement reporting, use the Personalized optimization model instead.
* When using an AI model incorporated into a ranking formula, data are not reflected in the Conversion rate report.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO
* Canonical name: Clickthrough rate — Acronym: CTR
* Do not confuse: "Click through rate (CTR)" in the Tracking data table ≠ "Click-through Rate (CTR)" in the Top decision items by CTR table (the page defines each differently; see Glossary).
* "Top decision items by Clickthrough rate" = "Top decision items by CTR"

**FAQ:**

* **How do I access the Code-based campaign report?** Select the Reports button from your campaign, then select View all time report.
* **Why are Targeted or Audience metrics not incremented for code-based campaigns?** Code-based experiences function as inbound interactions in which users opt in by accessing your site or app. Consequently, Targeted or Audience metrics, which track profiles chosen for outbound message delivery, are not incremented for code-based campaigns.
* **When do the Ranking Strategy table and the Conversion rate for Holdout and Model Driven traffic graph become available?** Each becomes available only when an AI model is incorporated into the campaign.
* **Which AI model is the Lift Measurement report available for?** Currently, the Lift Measurement report is only available for the Personalized optimization AI model. If you require lift measurement reporting, use the Personalized optimization model instead.
* **Are data reflected in the Conversion rate report when using an AI model incorporated into a ranking formula?** No. When using an AI model incorporated into a ranking formula, data are not reflected in the Conversion rate report.
* **Which metrics do the Decisioning KPIs include?** The Decisioning KPIs include metrics such as Total items, Total displays, Total clicks and Fallback rate.

**Related pages:**

* To learn more about accessing the report: [Get started with all time report](/help/using/reports/report-gs-cja.md)
* For AI models incorporated into the campaign: [AI model](/help/using/experience-decisioning/ranking/ai-models.md)
* For the Lift Measurement report: [Monitor your AI models](/help/using/experience-decisioning/ranking/ai-model-observability.md)
* For the Personalized optimization AI model: [Personalized optimization](/help/using/experience-decisioning/ranking/personalized-optimization-model.md)
* For AI models incorporated into a ranking formula: [ranking formula](/help/using/experience-decisioning/ranking/ranking-formulas.md)

**Personas:**

* **marketer:** Can access the Code-based campaign report by selecting the Reports button from the campaign, then selecting View all time report. Can analyze profiles' engagement with code-based experiences in the Display & Click graphs, and review profile activity tied to code-based experiences in the Tracking data table. Can identify and prioritize the most popular links with the Tracked link labels table, which highlights link labels that generate the highest visitor traffic. Can review visitors' engagement with experiences in the Decisioning KPIs, including metrics such as Total items, Total displays, Total clicks and Fallback rate. Can assess how effectively each stage of the funnel drives user interactions in the Engagement Funnel table. Can assess which items are most effective at engaging users with the Top decision items by CTR table, based on Click-through Rate (CTR). Can analyze how effectively different selection strategies engage users in the Engagement Funnel by Selection Strategy table. Can evaluate how well each item performs in engaging users and driving desired actions in the Decision Items Performance table. Can compare Model Driven and Holdout traffic for AI-driven ranking models in the Ranking Strategy table. Can view the conversion rate over time for both traffic types in the Conversion rate for Holdout and Model Driven traffic graph. The Ranking Strategy table and this graph become available only when an AI model is incorporated into the campaign. Where: "Code-based campaign report".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Select the Reports button from your campaign, then select View all time report.
* **Next:** For AI models incorporated into the campaign, which make the Ranking Strategy table available: [AI model](/help/using/experience-decisioning/ranking/ai-models.md); If you require lift measurement reporting: [Personalized optimization](/help/using/experience-decisioning/ranking/personalized-optimization-model.md)

+++

<!-- ai-section-version: 1 | source-hash: dad959bc -->
