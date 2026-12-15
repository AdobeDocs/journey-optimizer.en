---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The Custom channel campaign report in Adobe Journey Optimizer lets you review KPIs, outcomes, latency, and outcome breakdown for your custom channel calls.

**Intents:**

* Open the Custom channel campaign report by selecting the Reports button from your campaign, then selecting View all time report.
* Get a consolidated view of the operational health and reliability of your custom channel calls in the KPIs section.
* Follow the HTTP call KPI trend over the selected time period in the Outcomes graph, with a granularity that depends on the selected time range: per day for a 7-day report, per hour for a 1-day time range, or per minute for a 1-hour time range.
* Review the hierarchical breakdown of HTTP call metrics in the Outcome breakdown table, from overall metrics per endpoint at the top level, to metrics per custom channel using that endpoint, down to the campaigns and journeys that rely on them at the bottom level.
* Track performance patterns, identify peak latency periods, and monitor the impact of optimizations or system changes over time with the Latency graph and tables.

**Glossary:**

* **Successful calls** (KPIs section): Total number of HTTP calls that returned a valid response without error.
* **Custom channel successful** (Outcome breakdown table): Total number of HTTP calls that returned a valid response without error.
* **4xx errors** (KPIs section and Outcome breakdown table): Number of failed calls due to client-side errors, highlighting configuration issues or endpoint failures.
* **5xx errors** (KPIs section and Outcome breakdown table): Number of failed calls due to server-side errors, highlighting configuration issues or endpoint failures.
* **Timeout calls** (KPIs section and Outcome breakdown table): Number of calls that failed because they exceeded the maximum response time. The Timeout calls metric helps surface latency or performance issues with external endpoints.
* **Pre-call failures** *(product-specific)* (KPIs section and Outcome breakdown table): Number of custom channel sends that failed before the HTTP call was ever made to the external endpoint. These failures occur in Journey Optimizer's own infrastructure layer, not in your external system, and include authentication failures, request generation errors, and HTTP parse errors.
* **Calls** (Outcome breakdown table): Total number of HTTP calls, including successful calls, errors, and timeouts.
* **Average latency** (KPIs section and Latency graph and tables): Average end-to-end response time (in milliseconds) for all HTTP calls, including successful calls, errors, and timeouts.
* **Average successful latency** (Latency graph and tables): Average end-to-end response time (in milliseconds) for HTTP calls that returned a valid response without error.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Do not confuse: "Outcomes" (graph) ≠ "Outcome breakdown" (table)

**FAQ:**

* **How do I access the Custom channel campaign report?** Select the Reports button from your campaign, then select View all time report.
* **What is the difference between 4xx errors and 5xx errors?** In the KPIs section and the Outcome breakdown table, 4xx errors is the number of failed calls due to client-side errors; 5xx errors is the number of failed calls due to server-side errors.
* **What do Pre-call failures count?** In the KPIs section and the Outcome breakdown table, Pre-call failures count custom channel sends that failed before the HTTP call was ever made to the external endpoint, including authentication failures, request generation errors, and HTTP parse errors.
* **What granularity does the Outcomes graph use?** It depends on the selected time range: per day for a 7-day report, per hour for a 1-day time range, or per minute for a 1-hour time range.
* **How is the Outcome breakdown table organized?** From overall metrics per endpoint at the top level, to metrics per custom channel using that endpoint, down to the campaigns and journeys that rely on them at the bottom level.
* **What is the difference between Average latency and Average successful latency?** Average latency (KPIs section and Latency graph and tables) covers all HTTP calls, including successful calls, errors, and timeouts; Average successful latency (Latency graph and tables) covers HTTP calls that returned a valid response without error. Both are in milliseconds.

**Related pages:**

* Accessing the report from your campaign: [Get started with all time report](/help/using/reports/report-gs-cja.md)

**Personas:**

* **marketer:** Can open the Custom channel campaign report by selecting the Reports button from the campaign, then selecting View all time report. Can get a consolidated view of the operational health and reliability of custom channel calls in the KPIs section. Can follow the HTTP call KPI trend over the selected time period in the Outcomes graph. Can review the Outcome breakdown table per endpoint, per custom channel using that endpoint, and down to the campaigns and journeys that rely on them. Can track performance patterns, identify peak latency periods, and monitor the impact of optimizations or system changes over time with the Latency graph and tables. Where: "Custom channel campaign report".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Select the Reports button from your campaign, then select View all time report.
* **Success check:** The Custom channel campaign report shows the KPIs section, the Outcomes graph, the Outcome breakdown table, and the Latency graph and tables.

+++

<!-- ai-section-version: 1 | source-hash: 6b71e5f1 -->
