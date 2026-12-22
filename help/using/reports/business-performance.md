---
solution: Journey Optimizer
product: journey optimizer
title: Measure business performance with a global control group
description: Learn how to hold out a share of your sandbox profiles with an always-on global control group to measure the incremental impact of Journey Optimizer on your business metrics.
feature: Reporting
topic: Administration
role: User
level: Intermediate
badge: label="Private Beta" type="Informative"
hide: true
hidefromtoc: yes
exl-tag: PrivateBeta
keywords: business performance, global control group, holdout, always-on measurement, incremental lift, measurement period
---

# Measure business performance with a global control group {#business-performance}

>[!CONTEXTUALHELP]
>id="ajo_business_performance_always_on"
>title="Always-on measurement"
>abstract="A sandbox-wide control group held out across every journey and campaign, used to measure the overall incremental impact of marketing activity."

>[!BEGINSHADEBOX]

**On this page:** Learn how to hold out a share of your sandbox profiles from your marketing activity, and compare their results with the rest of your profiles to measure the incremental impact of [!DNL Journey Optimizer].

>[!ENDSHADEBOX]

>[!AVAILABILITY]
>
>This capability is currently in Private Beta. To gain access, contact your Adobe representative. For full details about the release cycle and availability phases, see [Journey Optimizer release cycle](../rn/releases.md).

**[!UICONTROL Business performance]** helps you answer the question: how much of your results would have happened without your marketing? A **global control group** holds out a random share of the profiles in your sandbox, who receive no communication from the journeys and campaigns where it is applied. By comparing their results with those of the other profiles, you measure the incremental lift that [!DNL Journey Optimizer] drives on the metrics that matter to your business, such as revenue, retention, or engagement.

The global control group is always on: it runs in measurement periods of 30, 90, or 180 days. At the end of each period, a new period starts automatically and the profiles in the control group are reshuffled, so that the same profiles are not held out indefinitely. Each sandbox has one global control group, and you choose the journeys and campaigns to apply it to.

To access **[!UICONTROL Business performance]**, select it in the left navigation, under **[!UICONTROL Journey Management]**. It has two tabs:

* **[!UICONTROL Overview]**: the status of your always-on measurement and the list of its measurement periods. [Learn more](#periods)
* **[!UICONTROL Performance]**: the results of the global control group for each of your metrics. [Learn more](#results)

![The Overview tab of Business performance, with the Always-on measurement card, the result tiles, and the list of measurement periods](assets/business-performance-overview.png)

## Guardrails and limitations {#guardrails}

* **Supported objects** - The global control group is only available for journeys and action campaigns. API-triggered campaigns and orchestrated campaigns are not supported.
* **Campaign category** - The global control group can only be applied to action campaigns with the Marketing category.
* **One per sandbox** - Each sandbox has one global control group.
* **Before publishing** - You apply the global control group to a journey or a campaign before you publish it. Once it is published, you can no longer change this setting. To change it, create a new version of the journey or of the campaign.

## Set up the global control group {#set-up}

To set up the global control group, configure its size and duration, choose the metrics it measures, and apply it to your journeys and campaigns.

### Configure the global control group {#configure}

>[!CONTEXTUALHELP]
>id="ajo_business_performance_next_period"
>title="Next measurement period"
>abstract="Choose when your changes take effect: at the start of the next scheduled period, or immediately. If you start immediately, the current period ends today and a new period starts with your changes."

>[!CONTEXTUALHELP]
>id="ajo_business_performance_control_group_size"
>title="Control group size"
>abstract="The share of your audience held out of engagements so their results can be compared with everyone else."

To set or change the size, duration, and metrics of the global control group, follow these steps:

1. In the **[!UICONTROL Overview]** tab, click **[!UICONTROL View details]** in the **[!UICONTROL Always-on measurement]** card. If no global control group is configured in the sandbox, click **[!UICONTROL Set up]** instead.

    ![The View details button in the Always-on measurement card of the Overview tab](assets/business-performance-view-details.png)

1. Select the **[!UICONTROL Edit]** button.

1. In the **[!UICONTROL Sizing & duration]** section, choose when your changes take effect:

    * **[!UICONTROL Start at the next scheduled period]**: your changes apply when the current period ends.
    * **[!UICONTROL Starts immediately]**: the current period ends today, and a new period starts now with your changes.

    ![The Sizing & duration section of the Always-on measurement edit screen](assets/business-performance-edit.png)

1. Set the **[!UICONTROL Control group size]**: the percentage of your sandbox profiles to hold out, from 1% to 10%.

1. Select the **[!UICONTROL Measurement period duration]**: 30, 90, or 180 days. A new period starts automatically at the end of each duration.

1. In the **[!UICONTROL Reporting]** section, select the **[!UICONTROL Primary metric]** used to measure the lift against the control group, then add up to 10 **[!UICONTROL Secondary metrics]** to track alongside it. [Learn more about metrics](#metrics)

1. Select the **[!UICONTROL Save changes]** button.

### Choose your metrics {#metrics}

You set the metrics measured by the global control group in the **[!UICONTROL Reporting]** section of its settings, as described in [this section](#configure):

* **[!UICONTROL Primary metric]** (required): the metric used to measure the lift against the control group. It is shown in the [tiles](#results) of both tabs.
* **[!UICONTROL Secondary metrics]**: up to 10 metrics to track alongside the primary metric. Their results are shown in the **[!UICONTROL Performance]** tab.

![The Reporting section of the Always-on measurement edit screen, with the Primary metric and Secondary metrics fields](assets/business-performance-reporting.png)

The metrics you can select depend on your licenses and on the datasets configured for reporting in your sandbox:

* **With a [!DNL Journey Optimizer] license**, you can select the built-in metrics. Some metrics require a dataset with a specific field group, such as **Commerce Details** for purchases. Check the list of metrics and the field group each one needs in [Configure and track your journey metrics](../building-journeys/success-metrics.md#metrics), then add the corresponding datasets to your reporting configuration as described in [this section](reporting-configuration.md#add-datasets).

* **With a [!DNL Customer Journey Analytics] license**, you can also create your own metrics. Learn how to set up [!DNL Customer Journey Analytics] with [!DNL Journey Optimizer] in [this page](cja-ajo.md).

### Apply to journeys and campaigns {#include}

>[!CONTEXTUALHELP]
>id="ajo_journey_properties_global_control_group"
>title="Global control group"
>abstract="When this option is on, profiles in the global control group receive no communication from this journey. You cannot change this option once the journey is published."

>[!CONTEXTUALHELP]
>id="ajo_campaigns_global_control_group"
>title="Global control group"
>abstract="When this option is on, profiles in the global control group receive no communication from this campaign. You cannot change this option once the campaign is published."

Profiles are held out only from the journeys and campaigns where the global control group is applied. Turn it on for each of them before you publish it:

* **Journey**: in the journey properties, turn on **[!UICONTROL Apply the global control group holdout to this journey]** in the **[!UICONTROL Performance measurement]** section. [Learn more about journey properties](../building-journeys/journey-properties.md#performance-management)

    ![The Apply the global control group holdout to this journey option in the Performance measurement section of the journey properties](assets/business-performance-journey-option.png)

* **Action campaign**: in the **[!UICONTROL Actions]** tab of the campaign, turn on **[!UICONTROL Apply the global control group holdout to this campaign]** in the **[!UICONTROL Global control group]** section. This option is only available for Marketing action campaigns.

    ![The Apply the global control group holdout to this campaign option in the Global control group section of the campaign Actions tab](assets/business-performance-campaign-option.png)

>[!NOTE]
>
>The option is available when the global control group of the sandbox is active or paused. Once the journey or campaign is published, you can no longer change it.

## Monitor periods and results {#overview}

Use the **[!UICONTROL Overview]** tab to follow the measurement periods, and the **[!UICONTROL Performance]** tab to check the results of the global control group. You can also export the held-out profiles to analyze them in another tool.

### Follow the measurement periods {#periods}

>[!CONTEXTUALHELP]
>id="ajo_business_performance_measurement_period"
>title="Measurement period"
>abstract="How long each period runs before profiles reshuffle into a new control group."

The **[!UICONTROL Overview]** tab shows the **[!UICONTROL Always-on measurement]** card, with the control group size, the measurement period duration, the start date of the next period, and the status of the global control group. Below the card, the tiles show the results of the primary metric, and the list of measurement periods shows the dates, size, and status of each period:

* **[!UICONTROL Live]**: the current period.
* **[!UICONTROL Expired]**: the period reached its end date.
* **[!UICONTROL Stopped]**: the period was stopped.

Click **[!UICONTROL View details]** in the **[!UICONTROL Always-on measurement]** card to see the current period, with its progress and the number of days before the control group reshuffles, and the settings of the next period.

![The Always-on measurement details, with the current period and the next period](assets/business-performance-details.png)

### Check the results {#results}

>[!CONTEXTUALHELP]
>id="ajo_business_performance_total_reach"
>title="Unique profiles reached"
>abstract="The number of unique profiles that received at least one eligible engagement during the measurement period."

>[!CONTEXTUALHELP]
>id="ajo_business_performance_metric_per_profile"
>title="Primary metric per profile"
>abstract="The selected primary metric total divided by the number of profiles reached during the measurement period."

>[!CONTEXTUALHELP]
>id="ajo_business_performance_lift"
>title="Compared with control group"
>abstract="The percentage difference in the primary metric between the treatment group and the control group. Positive values indicate improvement."

>[!CONTEXTUALHELP]
>id="ajo_business_performance_confidence"
>title="Conclusive"
>abstract="How certain the system is that the measured lift reflects a real difference rather than random variation."

The **[!UICONTROL Performance]** tab shows the results of the global control group:

* The tiles for the primary metric, described below.
* A chart of the daily trend of the selected metric, with values shown per profile. Use the list on the right of the chart to switch between the primary metric and the secondary metrics.
* The **[!UICONTROL Metric performance]** table, with the value per profile, lift, and confidence of each metric. The primary metric is marked **[!UICONTROL Primary]**.

![The Performance tab of Business performance, with the result tiles, the daily trend chart and its list of metrics, and the Metric performance table](assets/business-performance-results.png)

Both tabs show the following tiles, for the primary metric:

![The Business performance tiles: Total reach, the primary metric, Lift, and Confidence](assets/business-performance-tiles.png)

|Tile|Description|
|-|-|
|**[!UICONTROL Total reach]**|The number of unique profiles that received at least one eligible engagement during the measurement period.|
|**Name of the primary metric**|The selected primary metric total divided by the number of profiles reached during the measurement period.|
|**[!UICONTROL Lift]**|The percentage difference in the primary metric between the treatment group and the control group. Positive values indicate improvement.|
|**[!UICONTROL Confidence]**|How certain the system is that the measured lift reflects a real difference rather than random variation.|

### Export the held-out profiles {#export}

To analyze the incremental lift outside of [!DNL Journey Optimizer], for example in another analytics tool, you can retrieve the profiles held out by the global control group with [Query Service](https://experienceleague.adobe.com/en/docs/experience-platform/query/home){target="_blank"}.

The following query returns the profiles held out from your journeys during a given time window, with the first and last time each profile was held out:

```sql
SELECT
  _experience.journeyOrchestration.stepEvents.profileNamespace AS profile_namespace,
  _experience.journeyOrchestration.stepEvents.profileID AS profile_id,
  MIN(timestamp) AS first_held_out,
  MAX(timestamp) AS last_held_out
FROM journey_step_events
WHERE timestamp >= TIMESTAMP '<START_UTC>'
  AND timestamp < TIMESTAMP '<END_UTC>'
  AND _experience.journeyOrchestration.serviceEvents.dispatcher.eventType = 'GLOBAL_CONTROL_EXCLUSION'
GROUP BY 1, 2
ORDER BY 1, 2;
```

Replace `<START_UTC>` and `<END_UTC>` with UTC timestamps in the `YYYY-MM-DD HH:MM:SS` format, for example `2026-11-03 00:00:00`. The start of the window is included and the end is excluded.

When you read the results, keep in mind that:

* The query returns the profiles that were held out from a journey during the time window, not every profile of the control group. If it returns no results, widen the time window, for example to cover several measurement periods.
* The query covers journeys only. Profiles held out from campaigns are recorded in the message feedback dataset and are not returned.
* The query has no limit, but the Query Editor only previews large results. To keep the full list, save the results in a new dataset with a [CREATE TABLE AS SELECT](https://experienceleague.adobe.com/en/docs/experience-platform/query/sql/syntax#create-table-as-select){target="_blank"} query.

## Pause or stop the global control group {#pause-stop}

To pause or stop the global control group, click **[!UICONTROL Pause or stop]** in the **[!UICONTROL Always-on measurement]** details, next to **[!UICONTROL Edit]**, then select an option:

* **[!UICONTROL Pause measurement]**: set the duration of the pause. During the pause, no profiles are held out and measurement stops. At the end of the pause, the global control group resumes automatically. You can still apply it to new journeys and campaigns while it is paused.
* **[!UICONTROL Stop measurement]**: no profiles are held out until you reactivate the global control group. You can no longer apply it to new journeys and campaigns.

![The Pause or stop menu with the Pause measurement and Stop measurement options](assets/business-performance-pause-stop.png)

To reactivate a paused or stopped global control group, set its control group size and measurement period duration again. Changes to the global control group are recorded in the [audit logs](../privacy/audit-logs.md#business-rules-experimentation).

## Use case: measure the revenue driven by your holiday marketing {#use-case}

Dana is the CMO of Luma, a fictional lifestyle retail brand. Her team runs holiday campaigns and journeys in [!DNL Journey Optimizer]: abandoned cart, browse recovery, and a seasonal promotion blast. Dashboards show strong revenue from messaged customers. Her CFO asks: *"How much of this revenue would have happened anyway, even if we'd sent nothing?"* Without a holdout, nobody can answer reliably.

**Setup** (sandbox admin, about one minute):

1. Open **[!UICONTROL Business performance]** and then **[!UICONTROL Always-on measurement]**, and set a global control group with a 5% holdout.
1. Pick a 30-day measurement period that starts at the next scheduled period, with the **Revenue** metric.
1. Apply the global control group to the holiday journeys and campaigns before publishing them.

The 5% is randomly held out from all these journeys and campaigns. A new period rotates in automatically every 30 days.

**Result:**

|Indicator|Holdout (control)|Exposed to [!DNL Journey Optimizer]|
|-|-|-|
|Profiles|50,000 (5%)|950,000 (95%)|
|Revenue per profile|$3.50|$4.20|
|Total revenue|$175K|$3.99M|

* **Lift**: +20% (($4.20 − $3.50) / $3.50), with a **Conclusive** confidence.
* **Incremental revenue**: about $665K ($0.70 × 950,000).
* **Revenue that would have happened anyway**: about $3.33M, or 83% of the $3.99M.

Without a control group, the team can only say that customers touched by [!DNL Journey Optimizer] generated $3.99M. With it, Dana can show that customers who got nothing still spent $3.50 each, and that the true incremental impact is $665K, a 20% lift. She now has a credible number to justify budget, and she can see which part of her revenue is baseline and which is incremental.

## Related topics {#related-topics}

* [Measure journey lift with a holdout group](../building-journeys/journey-properties.md#performance-management)
* [Configure and track your journey metrics](../building-journeys/success-metrics.md)
* [Reporting & experimentation prerequisites](reporting-configuration.md)
