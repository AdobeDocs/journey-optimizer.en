---
solution: Journey Optimizer
product: journey optimizer
title: Monitor your custom actions
description: Learn how to use data from the journey report
feature: Reporting, Journeys
topic: Content Management
role: User
level: Intermediate
exl-id: 908f553a-6d2b-45e5-bdb2-eb685f5e1165
TQID: 'https://experienceleague.adobe.com/LhxU-3DQ-FDIENfVtadz5nURxZideeUFE9K5MciA93w'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: d998adac-2f81-400b-a669-d07bb196e4eb
    internal-label: Journeys
  - id: a9f73820-6899-47c2-a597-3fec28ab756a
    internal-label: Reporting
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
---
# Monitor your custom actions {#reporting}

>[!BEGINSHADEBOX]

**On this page:** Monitor the reliability and performance of the API calls your journeys make to third-party systems so you can quickly spot integration issues, latency, and throttling limits.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_campaigns_custom_actions_monitor"
>title="Monitor your custom actions"
>abstract="The **[!UICONTROL Custom action]** reporting page lets you track the performance and reliability of API calls your journeys make to third-party systems."

The **[!UICONTROL Custom action]** reporting page allows you to monitor the reliability and performance of API calls made from your journeys to third-party systems. These reports help you quickly identify integration issues, latency bottlenecks, or throttling/capping limits that may impact delivery.

The Custom action reporting page functions like other All-time reports in Journey Optimizer. For details on dashboard functionalities, refer to [this documentation](../reports/report-cja-manage.md).

To access the **[!UICONTROL Custom action]** reporting page, click ![Monitoring](assets/do-not-localize/Smock_Monitoring_18_N.svg) from your **[!UICONTROL Actions]** homepage.

![Monitoring button at the top right of the Actions homepage](assets/monitor-1.png)

➡️ [Learn more about Custom actions configuration](../action/about-custom-action-configuration.md)

In addition to the **[!UICONTROL Custom action]** reporting page, you can use **[!DNL Adobe Experience Platform Query Service]** to build queries to report on custom action performance metrics. Query examples are available in [this section](../reports/query-examples.md).

## KPIs {#kpis}

![Custom action KPI tiles for HTTP call and latency metrics](assets/monitor-2.png)

The **[!UICONTROL Custom action]** Key Performance Indicators (KPIs) serve as a centralized dashboard, providing a consolidated view of the operational health and reliability of your custom action calls. These metrics allow you to evaluate performance, identify bottlenecks, and ensure stable integrations with external systems.

+++ Learn more about Custom action KPIs

* **[!UICONTROL Successful calls]**: Total number of HTTP calls that returned a valid response without error.

* **[!UICONTROL 4xx/5xx errors]**: Number of failed calls due to client-side (4xx) or server-side (5xx) errors, highlighting configuration issues or endpoint failures.

* **[!UICONTROL Timeouts]**: Number of calls that failed because they exceeded the maximum response time. This helps surface latency or performance issues with external endpoints.

* **[!UICONTROL Capped calls]**: Number of calls that were blocked due to capping limits, ensuring downstream systems are not overloaded.

* **[!UICONTROL Average RPS]**: Number of requests per second processed by the custom action over the selected time range.

* **[!UICONTROL Average latency]**: Average end-to-end response time (in milliseconds) for all HTTP calls, including successful calls, errors, and timeouts.

* **[!UICONTROL Average successful latency]**: Average end-to-end response time (in milliseconds) for successful calls only, excluding failed requests and timeouts.

* **[!UICONTROL Average queue time]**: Average time (in milliseconds) calls spent waiting in the execution queue before being sent. This only applies to throttled endpoints, where Journey Optimizer queues up calls when the throughput limit is reached.

+++

## Calls over time {#calls}

![Calls over time line graph of HTTP call KPI trends](assets/monitor-3.png)

The **[!UICONTROL Calls over time]** graph shows the HTTP call KPI trend over the time period selected for the report. The granularity of the time series depends on the selected time range. For example:

* For a 7-day report, each data point will show the KPIs for one day. 
* If you select a 1-day time range, the graph will show the KPIs per hour.
* If you select a 1-hour time range, the graph will show the KPIs per minute.

➡️[See the KPIs section for a description of the HTTP call metrics](#kpis)

## Latency over time {#latency-overtime}

![Latency over time line graph of latency metrics in milliseconds](assets/monitor-6.png)

The **[!UICONTROL Latency over time]** graph visualizes the trend of latency metrics over the selected time period. This time-series view allows you to track performance patterns, identify peak latency periods, and monitor the impact of optimizations or system changes over time.

➡️[See the KPIs section for a description of the Latency metrics](#kpis)


## Call breakdown {#breakdown}

![Calls breakdown table of HTTP call metrics per endpoint, action and journey](assets/monitor-4.png)

The **[!UICONTROL Calls breakdown]** table provides a hierarchical breakdown of HTTP call metrics, from the overall metrics per endpoint at the top level to the metrics per Custom Action using each endpoint down to the journeys that rely on them at the bottom level.

➡️[See the KPIs section for a description of the HTTP call metrics](#kpis)

## Latency breakdown {#latency-breakdown}

![Latency breakdown table of latency metrics per endpoint, action and journey](assets/monitor-5.png)

The **[!UICONTROL Latency breakdown]** table provides a detailed breakdown of latency metrics across your custom actions. This view helps you identify which specific endpoints or actions are experiencing performance issues, enabling you to pinpoint and address latency bottlenecks effectively.

➡️[See the KPIs section for a description of the Latency metrics](#kpis)

>[!BEGINSHADEBOX]

![Coworker icon](../start/assets/coworker-icon.png){width="20"} **Ask Coworker** - If you have access to Coworker, you can also find out why custom actions fail in a journey with the **Journey Analyze** skill.

Try this prompt: *Why are custom actions failing in journey [Journey Name]?*

[Explore Coworker skills for journeys](../building-journeys/journeys-coworker-skills.md#journey-analyze)

>[!ENDSHADEBOX]

## How-to video {#video}

The video below shows how to monitor the reliability and performance of API calls made from your journeys to third-party systems.

+++See video

>[!VIDEO](https://video.tv.adobe.com/v/3479541?quality=12&learn=on)

+++

{{$include /help/_includes/do-not-localize/action/ai-augmented-reporting.md}}
