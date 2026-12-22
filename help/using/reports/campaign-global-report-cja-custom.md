---
solution: Journey Optimizer
product: journey optimizer
title: Campaign report
description: Learn how to use custom channel data from the Campaign report
feature: Reporting
topic: Content Management
role: User
level: Intermediate
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: b49ca41f-eb7a-4f4b-abeb-a97c06fd0c04
    internal-label: Track and monitor
  - id: a9f73820-6899-47c2-a597-3fec28ab756a
    internal-label: Reporting
subfeature_v2:
  - id: b5afe8bf-bda6-41b5-ba06-922638872d63
    internal-label: Metrics catalog
  - id: a7289281-9ae4-47b1-b8cf-4028b98af776
    internal-label: Deliverability
  - id: d145add9-d5b9-481b-aa8a-e15e6bb7f813
    internal-label: Performance monitoring
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
---
# Custom channel campaign report {#campaign-global-report-cja-custom-channel}

>[!BEGINSHADEBOX]

**On this page:** Learn how to read the Custom channel campaign report in Adobe Journey Optimizer to review KPIs, outcomes, latency, and outcome breakdown for your custom channel calls.

>[!ENDSHADEBOX]

>[!BEGINSHADEBOX]

You can access your Custom channel campaign report by clicking the **[!UICONTROL Reports]** button from your campaign, then selecting **[!UICONTROL View all time report]**. [Learn more](report-gs-cja.md)

![Reports menu with the View all time report option in a campaign](assets/report-access.png)

>[!ENDSHADEBOX]

## KPIs {#kpis-custom}

![KPIs section of the Custom channel campaign report](assets/kpis-custom.png)

The **[!UICONTROL KPIs]** section provides a consolidated view of the operational health and reliability of your custom channel calls.

+++ Learn more about KPIs metrics

* **[!UICONTROL Successful calls]**: Total number of HTTP calls that returned a valid response without error.

* **[!UICONTROL 4xx errors]**: Number of failed calls due to client-side errors, highlighting configuration issues or endpoint failures.

* **[!UICONTROL 5xx errors]**: Number of failed calls due to server-side errors, highlighting configuration issues or endpoint failures.

* **[!UICONTROL Timeout calls]**: Number of calls that failed because they exceeded the maximum response time. This helps surface latency or performance issues with external endpoints.

* **[!UICONTROL Pre-call failures]**: Number of custom channel sends that failed before the HTTP call was ever made to the external endpoint. These failures occur in [!DNL Journey Optimizer]'s own infrastructure layer, not in your external system, and include authentication failures, request generation errors, and HTTP parse errors.

* **[!UICONTROL Average latency]**: Average end-to-end response time (in milliseconds) for all HTTP calls, including successful calls, errors, and timeouts.

+++

## Custom channel outcomes {#outcomes-custom}

![Custom channel outcomes graph and outcome breakdown table](assets/outcomes-custom.png)

The **[!UICONTROL Outcomes]** graph shows the HTTP call KPI trend over the selected time period, with a granularity that depends on the selected time range (per day for a 7-day report, per hour for a 1-day time range, or per minute for a 1-hour time range), while the **[!UICONTROL Outcome breakdown]** table provides a hierarchical breakdown of these HTTP call metrics, from overall metrics per endpoint at the top level, to metrics per custom channel using that endpoint, down to the campaigns and journeys that rely on them at the bottom level.

+++ Learn more about Outcome breakdown metrics

* **[!UICONTROL Custom channel successful]**: Total number of HTTP calls that returned a valid response without error.

* **[!UICONTROL 4xx errors]**: Number of failed calls due to client-side errors, highlighting configuration issues or endpoint failures.

* **[!UICONTROL 5xx errors]**: Number of failed calls due to server-side errors, highlighting configuration issues or endpoint failures.

* **[!UICONTROL Timeout calls]**: Number of calls that failed because they exceeded the maximum response time. This helps surface latency or performance issues with external endpoints.

* **[!UICONTROL Pre-call failures]**: Number of custom channel sends that failed before the HTTP call was ever made to the external endpoint. These failures occur in [!DNL Journey Optimizer]'s own infrastructure layer, not in your external system, and include authentication failures, request generation errors, and HTTP parse errors.

* **[!UICONTROL Calls]**: Total number of HTTP calls, including successful calls, errors, and timeouts.

+++

## Latency {#latency-custom}

![Custom channel latency graph and latency breakdown table](assets/latency-custom.png)

The **[!UICONTROL Latency]** graph and tables visualize the trend of latency metrics. These views allow you to track performance patterns, identify peak latency periods, and monitor the impact of optimizations or system changes over time.

+++ Learn more about Latency metrics

* **[!UICONTROL Average latency]**: Average end-to-end response time (in milliseconds) for all HTTP calls, including successful calls, errors, and timeouts.

* **[!UICONTROL Average successful latency]**: Average end-to-end response time (in milliseconds) for HTTP calls that returned a valid response without error.

+++

{{$include /help/_includes/do-not-localize/reports/ai-augmented-campaign-global-report-cja-custom.md}}
