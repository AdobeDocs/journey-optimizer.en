---
solution: Journey Optimizer
product: journey optimizer
title: License usage dashboard
description: Learn about the Journey Optimizer License usage dashboard
feature: Audiences, Profiles
topic: Content Management
role: User
level: Beginner
exl-id: 7e91face-c8f4-4e70-9123-9e36bae7e67e
TQID: 'https://experienceleague.adobe.com/KrsJKfvAPAE5yW2Lgrc-MrMUtoxi336rsmQIglfs7Mc'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: baecb07f-ce89-4ebb-9cd9-0f7c053f944f
    internal-label: Journey management
  - id: d2971708-e780-44bb-9e2a-72f139796afd
    internal-label: Customer
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
subfeature_v2:
  - id: fdac7813-bd56-47ae-9f6d-fa94ad1c5dee
    internal-label: Overview
  - id: b32bb433-f8c6-4931-8e52-e657230a3bf2
    internal-label: Audiences
  - id: ef9a83ca-eefa-47cf-aa34-f1a34715583a
    internal-label: Profiles
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: bcc5edb5-84c3-4940-9f84-ed88b6c16274
    internal-label: Experimentation
  - id: c1579802-ddd4-4214-8a91-97b2066abe11
    internal-label: Troubleshooting
  - id: eddd9b14-83bd-4ff4-9072-54a4a484abb7
    internal-label: Administration
---
# License usage dashboard {#license-usage}

>[!BEGINSHADEBOX]

**On this page:** Learn how to navigate the Adobe Journey Optimizer license usage dashboard and troubleshoot unexpected increases in your Engageable Profiles count.

>[!ENDSHADEBOX]

The [!DNL Adobe Journey Optimizer] [user interface](../start/user-interface.md) provides a dashboard that displays important information about your organization's license usage, as captured during a daily snapshot. The dashboard is not updated in real time: changes appear after the next snapshot.

To access this dashboard, go to **[!UICONTROL Administration]** > **[!UICONTROL License Usage]**. This opens the **[!UICONTROL Overview]** tab, which displays the dashboard.

![License usage dashboard overview](assets/license-usage-dashboard.png)

>[!NOTE]
>
>* To view the dashboard, you must have the [View License Usage Dashboard](https://experienceleague.adobe.com/docs/experience-platform/dashboards/permissions.html#available-permissions){target="_blank"} permission.
>
>* Certain metrics (e.g., compute hours, emails) are not displayed for development sandboxes, as indicated by `N/A` in the quota column. Only non-null values are displayed in the dashboard: when metrics are zero or close to zero, they are not populated.

For [!DNL Adobe Journey Optimizer], the dashboard allows you to check the number of **Engageable Profiles** — unique profiles engaged through journeys, campaigns, or decisioning over a rolling 12-month window. For a full explanation of how Engageable Profiles are defined and calculated, see [Engageable Profiles and license usage](get-started-profiles.md#engageable-profiles).

>[!NOTE]
>
>If you observe a sudden spike in your Engageable Profiles count, refer to the [Troubleshooting section](#troubleshooting-engageable-profiles) below for detailed guidance on understanding and resolving the issue.

## Troubleshooting: significant increase in engageable profiles count {#troubleshooting-engageable-profiles}

If you observe a sudden spike in the Engageable Profiles count (for example, profiles increasing from hundreds of thousands to millions within a day), this section provides guidance to understand and address the issue.

### Understanding the increase

The Engageable Profiles metric reflects the number of unique profiles engaged by journeys, campaigns, or decisioning over the past 12 months. A sudden increase may result from:

* Large audiences being targeted by new journeys or campaigns
* Changes in datasets enabled for Profile Service
* Batch processing of audiences that have not been engaged recently

### Resolution steps

To address this issue, follow these steps:

1. **Understand profile counting logic:**

    * Engageable Profiles are calculated based on unique profiles engaged by journeys, campaigns, or decisioning over the past 12 months.
    * If a profile enters multiple journeys, it is counted as one Engageable Profile for that sandbox.
    * The metric cannot decrease unless there is no engagement with certain profiles for over 12 months or if pseudonymous profiles are stitched to known ones.
    * Engageable Profiles are calculated using a customer's Addressable Audience.
    * The audience engaged in the past 12 months using any of Journey Optimizer's capabilities, out of the total Addressable Audience, determines the count of Engageable Profiles.

2. **Investigate journeys, campaigns and decisioning targeting large audiences:**

    * Review recent journeys and campaigns targeting large numbers of profiles using [Engageable Profiles queries](../reports/query-examples.md#engageable-profiles-queries) or [Query Service](https://experienceleague.adobe.com/en/docs/experience-platform/query/home){target="_blank"}.
    * Identify specific journey versions that contributed to the spike in profile counts.
    * Journeys, Campaigns and Decisioning involving new profiles are likely to lead to an increase in event counts in the Journeys datasets, contributing to the rise in the Engageable Profiles count.

3. **Filter audiences at journey and campaigns level:**

    * Apply filters at the audience level before initiating journeys or campaigns to prevent unnecessary increases in Engageable Profiles.
    * Ensure only relevant audiences are targeted during engagements.

4. **Reduce addressable audience size:**

    * Delete pseudonymous profiles if necessary. Note that this action affects both Journey Optimizer and Real-Time Customer Data Platform.
    * Learn more about [Pseudonymous Profile data expiration](https://experienceleague.adobe.com/en/docs/experience-platform/profile/pseudonymous-profiles){target="_blank"} in the Real-Time Customer Profile Guide.
    * **Note:** You can set Pseudonymous Profile data expiration from the **[!UICONTROL Settings]** of the Profile dashboard in Experience Platform. Profile deletion is permanent.

5. **Monitor dataset changes:**

    * Verify datasets enabled for profiling and ensure they do not contain excessive ECIDs (Experience Cloud IDs).
    * If needed, delete datasets with high ECID counts and recreate them with reduced records.

6. **Develop a long-term reduction strategy:**

    * The Engageable Profiles count will naturally decrease if certain profiles remain unengaged for more than 12 months.

**See also:**

* [Engageable Profiles query examples](../reports/query-examples.md#engageable-profiles-queries) - Sample queries to monitor and analyze your Engageable Profiles
* [Adobe Experience Platform Query Service overview](https://experienceleague.adobe.com/en/docs/experience-platform/query/home){target="_blank"}

## Related documentation {#related-documentation}

Learn more in the Adobe Experience Platform documentation:

* [License usage dashboard overview](https://experienceleague.adobe.com/docs/experience-platform/dashboards/guides/license-usage.html){target="_blank"}
* [Exploring the license usage dashboard](https://experienceleague.adobe.com/docs/experience-platform/dashboards/guides/license-usage.html#exploring-the-license-usage-dashboard){target="_blank"}
* [Available metrics](https://experienceleague.adobe.com/docs/experience-platform/dashboards/guides/license-usage.html#available-metrics){target="_blank"}
* [Pseudonymous Profile data expiration](https://experienceleague.adobe.com/docs/experience-platform/profile/pseudonymous-profiles.html){target="_blank"}

{{$include /help/_includes/do-not-localize/audience/ai-augmented-license-usage.md}}
