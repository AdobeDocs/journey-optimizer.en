---
solution: Journey Optimizer
product: journey optimizer
title: Campaign report
description: Learn how to use In-app data from the Campaign report
feature: Reporting
topic: Content Management
role: User
level: Intermediate
exl-id: 51cbe27f-3f3f-471e-a5d9-e3a88fcfdd68
TQID: 'https://experienceleague.adobe.com/d-n-lFEV-NuTi4mbCjiMgDil5whSWZRX02xp2S2jJ0M'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: b49ca41f-eb7a-4f4b-abeb-a97c06fd0c04
    internal-label: Track and monitor
  - id: a9f73820-6899-47c2-a597-3fec28ab756a
    internal-label: Reporting
subfeature_v2:
  - id: d145add9-d5b9-481b-aa8a-e15e6bb7f813
    internal-label: Performance monitoring
  - id: a7289281-9ae4-47b1-b8cf-4028b98af776
    internal-label: Deliverability
  - id: b5afe8bf-bda6-41b5-ba06-922638872d63
    internal-label: Metrics catalog
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: bcc5edb5-84c3-4940-9f84-ed88b6c16274
    internal-label: Experimentation
  - id: e1e0219c-f879-479f-8427-888ed2a6e9c2
    internal-label: Insights
---
# In-app campaign report {#campaign-global-report-cja-inapp}

>[!BEGINSHADEBOX]

**On this page:** Learn how to read the In-app campaign report in Adobe Journey Optimizer to analyze display and click trends, tracking data, and tracked links for your in-app messages.

>[!ENDSHADEBOX]

>[!IMPORTANT]
>
>Before you can report on your In-App campaigns and journeys, make sure to follow the reporting prerequisites provided on [this page](../in-app/inapp-configuration.md#experiment-prerequisites).

>[!BEGINSHADEBOX]

You can access your In-app campaign report by clicking the **[!UICONTROL Reports]** button from your campaign, then selecting **[!UICONTROL View all time report]**. [Learn more](report-gs-cja.md)

![Reports menu with the View all time report option in a campaign](assets/report-access.png)

>[!ENDSHADEBOX]

## Display & click trend {#impression-click-trend}

![Display & Click trend graph of the In-app campaign report](assets/cja-inapp-impressions-click.png)

The **[!UICONTROL Impression & Click trend]** graph presents a detailed analysis of your profiles' engagement with your In-app messages, offering valuable insights into how profiles interact with your content.

+++ Learn more about Impression & Click trend metrics

* **[!UICONTROL Clicks]**: Number of times the user interacted with the In-app messages.

* **[!UICONTROL Displays]**: Number of times the In-app message was shown to the user.

+++

## Clicks {#clicks-inapp}

![Clicks bar chart for total and unique clicks of an In-app campaign](assets/cja-campaign-inapp-clicks.png)

The **[!UICONTROL Clicks]** graph displays In-app click metrics, illustrating both the total number of content clicks and the number of unique profiles who clicked on the content. 

+++ Learn more about Clicks metrics

* **[!UICONTROL Unique Clicks]**: Number of profiles who clicked on a content in your In-app messages

* **[!UICONTROL Clicks]**: Number of times the user interacted with the In-app messages.

+++

## Display {#display-inapp}

![Bar chart of displays and unique displays in the Displays panel of the In-app campaign report](assets/cja-campaign-inapp-displays.png)

The **[!UICONTROL Displays]** graph helps you understand both the overall reach of the message and the number of unique profiles engaging with it.

+++ Learn more about Display metrics

* **[!UICONTROL Displays]**: Number of times the In-app message was shown to the user.

* **[!UICONTROL Unique displays]**: Number of times the message was opened, multiple interactions of one profile are not taken into account.

+++

## Tracking data {#tracking-data-inapp}

![Tracking Data table of the In-app campaign report](assets/cja-campaign-inapp-tracking-data.png)

The **[!UICONTROL Tracking data]** table offers a detailed snapshot of profile activity tied to your In-app messages, providing essential insights into engagement and In-app messages effectiveness.

+++ Learn more about Tracking data metrics

* **[!UICONTROL People]**: Number of user profiles who qualify as target profiles for your In-app messages.

* **[!UICONTROL Click through rate (CTR)]**: Percentage of users who interacted with the In-app messages.

* **[!UICONTROL Click through open rate (CTOR)]**: Number of times the In-app message was opened.

* **[!UICONTROL Clicks]**: Number of times the user interacted with the In-app messages.

* **[!UICONTROL Unique Clicks]**: Number of profiles who clicked on a content in your In-app messages.

* **[!UICONTROL Displays]**: Number of times the In-app message was shown to the user.

* **[!UICONTROL Unique displays]**: Number of times the message was opened, multiple interactions of one profile are not taken into account.

* **[!UICONTROL Sends]**: Number of times the app requested the In-app campaign. Multiple requests per user session (e.g., on launch or reload) can cause this value to exceed unique user counts if campaign data is not cached.

* **[!UICONTROL Inbound triggered]**: Number of times the app considered displaying the In-app message. This number may be lower than the total sends if app-side rules prevented the message from appearing.

* **[!UICONTROL Inbound dismisses]**: Number of times users dismissed the In-app message without interacting with it.


+++

## Tracked link labels {#track-link-label-inapp}

![Tracked Link Labels table of the In-app campaign report](assets/cja-inapp-tracked-link-labels.png)

The **[!UICONTROL Tracked link labels]** table offers a comprehensive overview of the link labels within your In-app messages, highlighting those that generate the highest visitor traffic. This feature empowers you to identify and prioritize the most popular links.

+++ Learn more about Tracked link labels metrics

* **[!UICONTROL Unique Clicks]**: Number of profiles who clicked on a content in your In-app messages.

* **[!UICONTROL Clicks]**: Number of times the user interacted with the In-app messages.

* **[!UICONTROL Displays]**: Number of times the In-app message was shown to the user.

* **[!UICONTROL Unique displays]**: Number of times the message was opened, multiple interactions of one profile are not taken into account.

+++

## Tracked link URLs {#track-link-url-inapp}

![Tracked link URLs table of the In-app campaign report](assets/cja-inapp-tracked-link-urls.png)

The **[!UICONTROL Tracked link URLs]** table provides a comprehensive overview of the URLs within your In-app messages that attract the highest visitor traffic. This enables you to identify and prioritize the most popular links, enhancing your understanding of profile engagement with specific content in your In-app messages.

+++ Learn more about Tracked link URLs metrics

* **[!UICONTROL Unique Clicks]**: Number of profiles who clicked on a content in your In-app messages.

* **[!UICONTROL Clicks]**: Number of times the user interacted with the In-app messages.

+++

{{$include /help/_includes/do-not-localize/reports/ai-augmented-campaign-global-report-cja-inapp.md}}
