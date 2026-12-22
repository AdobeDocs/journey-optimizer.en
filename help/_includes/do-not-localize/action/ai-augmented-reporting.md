---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The Custom action reporting page lets you monitor the reliability and performance of API calls made from your journeys to third-party systems, to identify integration issues, latency bottlenecks, or throttling/capping limits that may impact delivery.

**Intents:**

* Open the Custom action reporting page by selecting the icon shown on the page from your Actions homepage.
* Track the Custom action KPIs, such as Successful calls, 4xx/5xx errors, Timeouts, Capped calls and latency metrics.
* Follow the HTTP call KPI trend in the Calls over time graph and the latency trend in the Latency over time graph.
* Break down HTTP call metrics by endpoint, by custom action using each endpoint and by the journeys that rely on them in the Calls breakdown table.
* Identify which specific endpoints or actions are experiencing performance issues in the Latency breakdown table.
* Build queries with Adobe Experience Platform Query Service to report on custom action performance metrics.

**Glossary:**

* **Custom action reporting page** *(product-specific)*: Reporting page that monitors the reliability and performance of API calls made from your journeys to third-party systems. It functions like other All-time reports in Journey Optimizer.
* **Custom action KPIs** *(product-specific)*: Key Performance Indicators that serve as a centralized dashboard, providing a consolidated view of the operational health and reliability of your custom action calls.
* **Successful calls:** Total number of HTTP calls that returned a valid response without error.
* **4xx/5xx errors:** Number of failed calls due to client-side (4xx) or server-side (5xx) errors, highlighting configuration issues or endpoint failures.
* **Timeouts:** Number of calls that failed because they exceeded the maximum response time.
* **Capped calls:** Number of calls that were blocked due to capping limits, ensuring downstream systems are not overloaded.
* **Average RPS:** Number of requests per second processed by the custom action over the selected time range.
* **Average latency:** Average end-to-end response time (in milliseconds) for all HTTP calls, including successful calls, errors, and timeouts.
* **Average successful latency:** Average end-to-end response time (in milliseconds) for successful calls only, excluding failed requests and timeouts.
* **Average queue time:** Average time (in milliseconds) calls spent waiting in the execution queue before being sent.
* **Calls over time** *(product-specific)*: Graph that shows the HTTP call KPI trend over the time period selected for the report.
* **Latency over time** *(product-specific)*: Graph that visualizes the trend of latency metrics over the selected time period.
* **Calls breakdown** *(product-specific)*: Table that provides a hierarchical breakdown of HTTP call metrics, from the overall metrics per endpoint at the top level to the metrics per custom action using each endpoint, down to the journeys that rely on them at the bottom level.
* **Latency breakdown** *(product-specific)*: Table that provides a detailed breakdown of latency metrics across your custom actions.

**Applicability:**

* Average queue time: applies only to throttled endpoints, where Journey Optimizer queues up calls when the throughput limit is reached.

**Terminology:**

* Canonical name: Key Performance Indicators — Acronym: KPIs — variants: Custom action KPIs
* Canonical name: Requests per second — Acronym: RPS — variants: Average RPS
* Canonical name: Calls breakdown — variants: Call breakdown
* Canonical name: Adobe Experience Platform Query Service — variants: Query Service

**FAQ:**

* **How do I access the Custom action reporting page?** Select the icon shown on the page from your Actions homepage.
* **What is the difference between Average latency and Average successful latency?** Average latency covers all HTTP calls, including successful calls, errors, and timeouts. Average successful latency covers successful calls only, excluding failed requests and timeouts.
* **How does the granularity of the Calls over time graph work?** It depends on the selected time range. For example, for a 7-day report each data point shows the KPIs for one day, a 1-day time range shows the KPIs per hour, and a 1-hour time range shows the KPIs per minute.
* **What does the Capped calls KPI count?** The number of calls that were blocked due to capping limits, ensuring downstream systems are not overloaded.
* **Can I report on custom action performance metrics outside the Custom action reporting page?** Yes. You can use Adobe Experience Platform Query Service to build queries to report on custom action performance metrics.

**Related pages:**

* For details on dashboard functionalities: [Manage your reports](/help/using/reports/report-cja-manage.md)
* For custom actions configuration: [Learn more about Custom actions configuration](/help/using/action/about-custom-action-configuration.md)
* For query examples on custom action performance metrics: [Examples of queries](/help/using/reports/query-examples.md)
* To find out why custom actions fail in a journey with the Journey Analyze skill: [Coworker for journeys](/help/using/building-journeys/journeys-coworker-skills.md)

**Personas:**

* **marketer:** Can open the Custom action reporting page from the Actions homepage to monitor the reliability and performance of API calls made from journeys to third-party systems. Can track the operational health and reliability of custom action calls in the Custom action KPIs. Can follow the HTTP call KPI trend in the Calls over time graph. Can track the trend of latency metrics in the Latency over time graph. Can view the hierarchical breakdown of HTTP call metrics in the Calls breakdown table. Can identify which specific endpoints or actions are experiencing performance issues in the Latency breakdown table. Can use Adobe Experience Platform Query Service to build queries to report on custom action performance metrics. Where: "Monitor your custom actions".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Select the icon shown on the page from your Actions homepage to access the Custom action reporting page.

+++

<!-- ai-section-version: 1 | source-hash: 0af587e8 -->
