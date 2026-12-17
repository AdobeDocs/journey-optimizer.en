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

>[!BEGINSHADEBOX]

**On this page:** Learn how to hold out a share of your sandbox profiles from your marketing activity, and compare their results with the rest of your profiles to measure the incremental impact of [!DNL Journey Optimizer].

>[!ENDSHADEBOX]

>[!AVAILABILITY]
>
>This capability is currently in Private Beta. To request access, contact your Adobe representative.

>[!CONTEXTUALHELP]
>id="ajo_business_performance_always_on"
>title="Always-on measurement"
>abstract="A sandbox-wide control group held out across every journey and campaign, used to measure the overall incremental impact of marketing activity."

**[!UICONTROL Business performance]** helps you answer one question: how much of your results would have happened without your marketing? A **global control group** holds out a random share of the profiles in your sandbox, who receive no communication from [!DNL Journey Optimizer]. By comparing their results with those of the other profiles, you measure the incremental lift that [!DNL Journey Optimizer] drives on the metrics that matter to your business, such as revenue, retention, or engagement.

The global control group is always on: it applies to the whole sandbox, with no setup in each journey or campaign. It runs in measurement periods of 30, 90, or 180 days. At the end of each period, a new period starts automatically and the profiles in the control group are reshuffled, so that the same profiles are not held out indefinitely.

>[!NOTE]
>
>During the Private Beta, the global control group only applies to journeys. Profiles in the control group can still receive your campaigns.

## Access business performance {#access}

In the left navigation, under **[!UICONTROL Journey Management]**, select **[!UICONTROL Business performance]**. The page has two tabs:

* **[!UICONTROL Overview]**: the status of your always-on measurement and the list of its measurement periods. [Learn more](#overview)
* **[!UICONTROL Performance]**: the results of the global control group for each of your metrics. [Learn more](#performance)

## Configure the global control group {#configure}

>[!CONTEXTUALHELP]
>id="ajo_business_performance_next_period"
>title="Next measurement period"
>abstract="Choose when your changes take effect: at the start of the next scheduled period, or immediately. If you start immediately, the current period ends today and a new period starts with your changes."

>[!CONTEXTUALHELP]
>id="ajo_business_performance_control_group_size"
>title="Control group size"
>abstract="The share of your audience held out of engagements so their results can be compared with everyone else."

To change the size, duration, or metrics of the global control group, follow these steps:

1. In the **[!UICONTROL Overview]** tab, click **[!UICONTROL View details]** in the **[!UICONTROL Always-on measurement]** card.

1. Click **[!UICONTROL Edit]**.

1. In the **[!UICONTROL Sizing & duration]** section, choose when your changes take effect:

    * **[!UICONTROL Start at the next scheduled period]**: your changes apply when the current period ends.
    * **[!UICONTROL Starts immediately]**: the current period ends today, and a new period starts now with your changes.

1. Set the **[!UICONTROL Control group size]**: the percentage of your sandbox profiles to hold out, from 1% to 10%.

1. Select the **[!UICONTROL Measurement period duration]**: 30, 90, or 180 days. A new period starts automatically at the end of each duration.

1. In the **[!UICONTROL Reporting]** section, select the **[!UICONTROL Primary metric]** used to measure the lift against the control group, then add up to 10 **[!UICONTROL Secondary metrics]** to track alongside it. [Learn more about metrics](#metrics)

1. Click **[!UICONTROL Save changes]**.

To pause or stop the global control group, click **[!UICONTROL Pause or stop]** in the same screen, next to **[!UICONTROL Edit]**. Changes to the global control group are recorded in the [audit logs](../privacy/audit-logs.md#business-rules-experimentation).

## Choose your metrics {#metrics}

The **[!UICONTROL Primary metric]** is the metric shown in the **[!UICONTROL Business performance]** tiles. Secondary metrics are shown with the primary metric in the **[!UICONTROL Performance]** tab.

The metrics you can select depend on your licenses and on the datasets configured for reporting in your sandbox:

* With a [!DNL Journey Optimizer] license, you can select the built-in metrics. Some metrics require a dataset with a specific field group, such as **Commerce Details** for purchases. Check the list of metrics and the field group each one needs in [Configure and track your journey metrics](../building-journeys/success-metrics.md#metrics), then add the corresponding datasets to your reporting configuration as described in [this section](reporting-configuration.md#add-datasets). This is the only way to add metrics without a [!DNL Customer Journey Analytics] license.

* With a [!DNL Customer Journey Analytics] license, you can also create your own metrics. Learn how to set up [!DNL Customer Journey Analytics] with [!DNL Journey Optimizer] in [this page](cja-ajo.md).

## Monitor your measurement periods {#overview}

>[!CONTEXTUALHELP]
>id="ajo_business_performance_measurement_period"
>title="Measurement period"
>abstract="How long each period runs before profiles reshuffle into a new control group."

The **[!UICONTROL Overview]** tab shows the **[!UICONTROL Always-on measurement]** card, with the control group size, the measurement period duration, the start date of the next period, and the status of the global control group.

Below the [result tiles](#results), the list of measurement periods shows the dates, size, and status of each period:

* **[!UICONTROL Live]**: the current period.
* **[!UICONTROL Expired]**: the period reached its end date.
* **[!UICONTROL Stopped]**: the period was stopped.

Click **[!UICONTROL View details]** in the **[!UICONTROL Always-on measurement]** card to see the current period, with its progress and the number of days before the control group reshuffles, and the settings of the next period.

## Check the results {#performance}

The **[!UICONTROL Performance]** tab shows the results of the global control group:

* The [result tiles](#results) for the primary metric.
* A chart of the daily trend of a metric, with values shown per profile. Use the list on the right of the chart to display another metric.
* The **[!UICONTROL Metric performance]** table, with the value per profile, lift, and confidence of each metric. The primary metric is marked **[!UICONTROL Primary]**.

### Result tiles {#results}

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

Both tabs show the following tiles:

|Tile|Description|
|-|-|
|**[!UICONTROL Total reach]**|The number of unique profiles that received at least one eligible engagement during the measurement period.|
|Name of the primary metric|The selected primary metric total divided by the number of profiles reached during the measurement period.|
|**[!UICONTROL Lift]**|The percentage difference in the primary metric between the treatment group and the control group. Positive values indicate improvement.|
|**[!UICONTROL Confidence]**|How certain the system is that the measured lift reflects a real difference rather than random variation.|

## Use case: measure the revenue driven by your holiday marketing {#use-case}

Dana is the CMO of Alder & Oak, a fictional home goods retailer. Her team runs holiday campaigns and journeys in [!DNL Journey Optimizer]: abandoned cart, browse recovery, and a seasonal promotion blast. Dashboards show strong revenue from messaged customers. Her CFO asks: *"How much of this revenue would have happened anyway, even if we'd sent nothing?"* Without a holdout, nobody can answer reliably.

**Setup** (sandbox admin, about one minute):

1. Open **[!UICONTROL Business performance]** and then **[!UICONTROL Always-on measurement]**, and set a global control group with a 5% holdout.
1. Pick a 30-day measurement period that starts at the next scheduled period, with the **Revenue** metric.

The 5% is randomly held out from every campaign and journey in the sandbox, with no per-artifact setup. A new period rotates in automatically every 30 days.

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
