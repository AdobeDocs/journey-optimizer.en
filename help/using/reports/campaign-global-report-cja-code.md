---
solution: Journey Optimizer
product: journey optimizer
title: Campaign report
description: Learn how to use Code-based data from the Campaign report
feature: Reporting
topic: Content Management
role: User
level: Intermediate
exl-id: d35a0e1c-2376-4cc5-88fc-5f8dfcfae666
TQID: 'https://experienceleague.adobe.com/dWz8XhbrYGbKdl79WrxLjRZvB-E2E-f-WS2RaFGFLW4'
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
  - id: c2be0313-b3ae-45e0-b454-d20bf54b23f2
    internal-label: Measurement
  - id: cdd65e7e-8839-44a2-bc21-0e03623b5dd1
    internal-label: Optimization
  - id: e1e0219c-f879-479f-8427-888ed2a6e9c2
    internal-label: Insights
---
# Code-based campaign report {#campaign-global-report-cja-code}

>[!BEGINSHADEBOX]

**On this page:** Learn how to read the Code-based campaign report in Adobe Journey Optimizer to analyze display and click engagement, tracking data, tracked link labels, and decisioning performance for your code-based experiences.

>[!ENDSHADEBOX]

>[!BEGINSHADEBOX]

You can access your Code-based campaign report by clicking the **[!UICONTROL Reports]** button from your campaign, then selecting **[!UICONTROL View all time report]**. [Learn more](report-gs-cja.md)

![Reports button menu with View all time report in the campaign top bar](assets/report-access.png)

>[!ENDSHADEBOX]

>[!NOTE]
>
>Code-based experiences function as inbound interactions in which users opt in by accessing your site or app. Consequently, **Targeted** or **Audience** metrics, which track profiles chosen for outbound message delivery, are not incremented for code-based campaigns.

## Display & click {#impressions-code}

![Display & Click graphs of the Code-based campaign report](assets/code-based-display-campaign.png)

The **[!UICONTROL Display & Click]** graphs present a detailed analysis of your profiles' engagement with your code-based experiences, offering valuable insights into how profiles interact with your content.

+++ Learn more about Impression & Click metrics

* **[!UICONTROL Unique Clicks]**: Number of profiles who clicked on a content in your experiences.

* **[!UICONTROL Clicks]**: Number of times a content was clicked on in your experiences.

* **[!UICONTROL Displays]**: Number of times the experience was opened.

* **[!UICONTROL Unique displays]**: Number of times the experience was opened, multiple interactions of one profile are not taken into account.

+++

## Tracking data {#track-data-code}

![Tracking data table of the Code-based campaign report](assets/code-based-tracking-data-campaign.png)

The **[!UICONTROL Tracking data]** table offers a detailed snapshot of profile activity tied to your Code-based experiences, providing essential insights into engagement and experience effectiveness.

+++ Learn more about Tracking data metrics

* **[!UICONTROL People]**: Number of user profiles who qualify as target profiles for your experiences.

* **[!UICONTROL Click through rate (CTR)]**: Percentage of users who interacted with your experiences.

* **[!UICONTROL Clicks]**: Number of times a content was clicked on in your experiences.

* **[!UICONTROL Unique Clicks]**: Number of profiles who clicked on a content in your experiences.

* **[!UICONTROL Displays]**: Number of times your experience was opened.

* **[!UICONTROL Unique displays]**: Number of times your experience was opened, multiple interactions of one profile are not taken into account.

+++

## Tracked link labels {#track-link-code}

The **[!UICONTROL Tracked link labels]** table offers a comprehensive overview of the link labels within your Code-based experiences, highlighting those that generate the highest visitor traffic. This feature empowers you to identify and prioritize the most popular links.

+++ Learn more about Tracked link labels metrics

* **[!UICONTROL Unique Clicks]**: Number of profiles who clicked on a content in your Code-based experiences.

* **[!UICONTROL Clicks]**: Number of times a content was clicked on in your Code-based experiences.

* **[!UICONTROL Displays]**: Number of times the experience was opened.

* **[!UICONTROL Unique displays]**: Number of times the experience was opened, multiple interactions of one profile are not taken into account.

+++

## Decisioning reporting {#decisioning-reporting}

### Decisioning KPIs {#decisioning-kpis}

![Decisioning KPI tiles with delivery and engagement totals plus fallback rate](assets/cja-decisioning-kpis.png)

The **Decisioning KPIs** provide key insights into your visitors' engagement with your experiences, including metrics such as:

* **[!UICONTROL Total items]**: total number of individual items that were part of a personalized experience or decisioning process within a specified period.

* **[!UICONTROL Total displays]**: 

* **[!UICONTROL Total clicks]**: total number of times users clicked on items, links, products, or other interactive elements during a specified period of time.

* **[!UICONTROL Fallback rate]**: percentage of instances where no selection strategies qualified, resulting in the display of a generic or less-specific option.

### Engagement funnel {#engagement-funnel}

![Engagement Funnel bar chart comparing displays and clicks](assets/cja-engagement-funnel.png)

The **[!UICONTROL Engagement Funnel]** table monitors the performance of personalized experiences by assessing how effectively each stage of the funnel drives user interactions.

* **[!UICONTROL Displays]**: total number of times personalized experiences were shown or presented to users across various touchpoints.

* **[!UICONTROL Clicks]**: total number of times users clicked on personalized experiences that were displayed to them.

### Top decision items by Clickthrough rate {#top-decision}

![Top decision items by Clickthrough rate bar chart](assets/cja-top-decisions-ctr.png)

The **[!UICONTROL Top decision items by CTR]** table highlights the performance of individual items based on their Click-through Rate. This metric helps assess which items are most effective at engaging users and driving interactions.

* **[!UICONTROL Click-through Rate (CTR)]**: percentage of users who click on a link, ad, or recommendation compared to the number of times it was displayed.

### Engagement funnel by selection strategy {#engagement-funnel-selection}

![Engagement Funnel by Selection Strategy bar chart of displays and clicks](assets/cja-engagement-funnel-selection.png)

The **[!UICONTROL Engagement Funnel by Selection Strategy]** table helps you monitor and analyze how effectively different selection strategies are engaging users with personalized experiences.

* **[!UICONTROL Displays]**: total number of times personalized experiences were shown or presented to users across various touchpoints.

* **[!UICONTROL Clicks]**: total number of times users clicked on personalized experiences that were displayed to them.

### Decision items performance {#decision-items-performance}

![Decision Item Performance table with displays and clicks for each item](assets/cja-decisioning-item-performance.png)

The **[!UICONTROL Decision Items Performance]** table evaluates how well each item performs in engaging users and driving desired actions, such as purchases, clicks, or other responses.

* **[!UICONTROL Displays]**: total number of times personalized experiences were shown or presented to users across various touchpoints.

* **[!UICONTROL Clicks]**: total number of times users clicked on personalized experiences that were displayed to them.

### Ranking strategy {#ranking-strategy}

>[!NOTE]
>
>The **[!UICONTROL Ranking Strategy]** table becomes available only when an [AI model](../experience-decisioning/ranking/ai-models.md) is incorporated into the campaign. <!--[Learn more](../experience-decisioning/ranking/ranking-formulas.md)-->

![Ranking Strategy table comparing Model Driven and Holdout traffic](assets/cja-decision-ranking-strategy.png)

The **[!UICONTROL Ranking Strategy]** table provides insights into the performance of AI-driven ranking models within personalized experiences comparing two traffic types: 
    
* **Model Driven**: users receive content ranked by the AI model, optimized for relevance and engagement.

* **Holdout**: users receive content served randomly during the model's exploration phase.

Key metrics displayed include:

* **[!UICONTROL Displays]**: total number of times personalized experiences were shown or presented to users across various touchpoints.

* **[!UICONTROL Clicks]**: total number of times users clicked on personalized experiences that were displayed to them.

* **[!UICONTROL Conversion rate]**: percentage of displays that resulted in user actions (e.g., clicks), indicating the model's success in engaging users.

>[!NOTE]
>
>Currently the [Lift Measurement](../experience-decisioning/ranking/ai-model-observability.md#access-ai-model-details) report is only available for the [Personalized optimization](../experience-decisioning/ranking/personalized-optimization-model.md) AI model. If you require lift measurement reporting, use the Personalized optimization model instead.

### Conversion rate for holdout and model driven traffic {#conversion-rate}

>[!NOTE]
>
>The **[!UICONTROL Conversion rate for Holdout and Model Driven traffic]** graph becomes available only when an [AI model](../experience-decisioning/ranking/ai-models.md) is incorporated into the campaign. <!--[Learn more](../experience-decisioning/ranking/ranking-formulas.md)-->

![Line chart of conversion rate over time for Holdout and Model Driven traffic](assets/cja-decisioning-conversion.png)

The **[!UICONTROL Conversion rate for Holdout and Model Driven traffic]** graph shows the conversion rate over time for two types of traffic: 

* **Model Driven**: users receive content ranked by the AI model, optimized for relevance and engagement.

* **Holdout**: users receive content served randomly during the model's exploration phase.

>[!CAUTION]
>
>When using an AI model incorporated into a [ranking formula](../experience-decisioning/ranking/ranking-formulas.md), data are not reflected in the Conversion rate report.

{{$include /help/_includes/do-not-localize/reports/ai-augmented-campaign-global-report-cja-code.md}}
