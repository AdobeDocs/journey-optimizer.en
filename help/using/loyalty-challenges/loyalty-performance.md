---
solution: Journey Optimizer
product: journey optimizer
title: Explore loyalty performance
description: Learn how to use Loyalty performance dashboards to track challenge performance, opportunities, and trends in Adobe Journey Optimizer.
feature: Journeys
topic: Content Management
role: User
level: Intermediate
exl-id: a1b2c3d4-e5f6-7890-abcd-ef1234567890
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: df64005d-8f9a-422e-ba4d-c6f6dc3454b4
    internal-label: Use cases
  - id: d998adac-2f81-400b-a669-d07bb196e4eb
    internal-label: Journeys
subfeature_v2:
  - id: d48edf2f-7bae-4df0-a9d4-7cabfb867d23
    internal-label: Loyalty challenges
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
---
# Explore loyalty performance {#loyalty-performance}

>[!BEGINSHADEBOX]

**On this page:** Learn how to use Loyalty Challenges Reports, Opportunities, and Trends to monitor member activity, challenge performance, reward outcomes, and revenue.

>[!ENDSHADEBOX]

Use Loyalty Challenges reporting to see how your challenges are performing. Check who is signing up, who is completing challenges, and how much revenue your program is generating — all in one place. Data comes from Adobe Customer Journey Analytics.

To open the reporting dashboards, go to **[!UICONTROL Loyalty Challenges]** in Journey Optimizer and select **[!UICONTROL Performance]** in the left navigation.

➡️ [Watch how to measure challenge performance with challenge reports](#video)

The reporting interface has three tabs:

* **[Reports](#reports-view)**: Numbers and charts for your challenges.
* **[Opportunities](#opportunities-view)**: Surfaces grounded, specific challenge opportunities based on loyalty program trends and performance data. View a draft challenge to solve the issue raised by the opportunity, and create the challenge automatically using Coworker.
* **[Trends](#trends-view)**: Insight cards with an **[!UICONTROL Ask AI]** button that opens Coworker with a request for a concise summary.

## Reports view {#reports-view}

The **Reports** tab gives you an overview of how your program is doing for the selected period. Use the date picker at the top of the page and select the **[!UICONTROL Apply filter]** button to change the reporting period and see updated numbers and charts. 

![Reports tab of the Loyalty performance page with Key metrics](assets/reporting-challenge-key.png)

The **Key metrics** area shows four numbers at a glance. Each metric also displays a percentage change compared to the previous period.

* **Loyalty members**: How many loyalty members were active during the period.
* **Challenge signups**: How many times members enrolled in a challenge.
* **Revenue**: Total revenue tied to challenge activity.
* **Average completion rate**: The percentage of enrolled members who finished at least one challenge.

The **Latest insights** panel on the right shows the most recent insights from your program. Select **[!UICONTROL View all]** to open the **[!UICONTROL Opportunities]** tab.

Below the key metrics, the **Challenges** section gives you two views of challenge activity.

![Challenges section with Challenge engagement chart and Challenge reports table](assets/reporting-challenge-challenges.png)

* **Challenge engagement**: A timeline showing how many members started, are in progress, and completed challenges over the period.
* **Challenge reports**: A table of all your challenges with details like type, status, and enrollment numbers. Use the search bar to find a specific challenge. Select a challenge to see its full report with engagement trends and performance details.

    +++Challenge report example

    ![Challenge report example with engagement trends and performance details](assets/reporting-challenge-report.png)

    +++

>[!BEGINSHADEBOX]

![Coworker icon](../start/assets/coworker-icon.png){width="20"} **Ask Coworker** - If you have access to Coworker, you can also analyze loyalty points, tiers, revenue, and discounts with the **Loyalty Insights** skill.

Try this prompt: *What was the total order revenue for each loyalty tier during August 2026?*

[Explore Coworker skills for Loyalty](loyalty-coworker-skills.md#loyalty-data-insight)

>[!ENDSHADEBOX]

## Opportunities tab {#opportunities-view}

The **[!UICONTROL Opportunities]** tab surfaces grounded, specific challenge opportunities based on loyalty program trends and performance data. Opportunities can focus on increasing member spend, winning back inactive members, improving underperforming challenges, focusing on products or categories, or addressing points expiry.

Opportunities are surfaced only when the analysis identifies a statistically significant trend and a solution that can address it.

![Opportunity cards with category tags in the Opportunities tab](assets/reporting-opportunities.png)

Opportunity cards include a category tag that identifies which part of your program the opportunity relates to.

| Category | What it covers |
| --- | --- |
| **Program-wide** | Overall health and performance of your loyalty program |
| **Tier-level** | Earn rates, movement, and distribution across member tiers |
| **Challenge** | Activity, completion rates, and anomalies for a specific challenge or across challenges |
| **Product** | Product catalog performance, including views, redemptions, and catalog-level trends |
| **Member lifecycle** | How members progress through enrollment, engagement, and churn stages |
| **Trend** | Time-based patterns such as weekly cycles, seasonal spikes, or trend reversals |

From the **Opportunities** tab, you can take the following actions on each card:

* **Review the opportunity details** - Select **[!UICONTROL View details]** to open a dialog that previews the AI-drafted challenge, including its summary, tasks, rewards, and the rationale for the opportunity.

  ![Opportunity details dialog previewing the AI-drafted challenge](assets/reporting-opportunity-details.png)

* **Create or edit a challenge with Coworker** - Select **[!UICONTROL Create with AI]** to open Coworker in the right rail. Use the [Coworker's Loyalty Challenge Management skill](loyalty-coworker-skills.md#loyalty-challenge-management) to create or edit a challenge based on the selected opportunity, provide any missing details, and continue without leaving the reporting page.

  Once the challenge is created, select the **Open in Loyalty Challenges** link in the chat to open the draft challenge and verify the challenge dates, tasks, and other fields before publishing.

  ![Coworker in the right rail with the Open in Loyalty Challenges link](assets/reporting-opportunity-create.png)

>[!BEGINSHADEBOX]

![Coworker icon](../start/assets/coworker-icon.png){width="20"} **Ask Coworker** - If you have access to Coworker, you can also ask for challenge opportunities with the **Loyalty Opportunities** skill.

Try this prompt: *Show me opportunities to increase member spend.*

[Explore Coworker skills for Loyalty](loyalty-coworker-skills.md#loyalty-opportunities)

>[!ENDSHADEBOX]

## Trends tab {#trends-view}

The **[!UICONTROL Trends]** tab displays loyalty insights and performance patterns that ground the opportunities in the **[!UICONTROL Opportunities]** tab.

To explore a trend with AI, select **[!UICONTROL Ask AI]** on a trend card. This opens Coworker in the right rail with a prefilled request to provide a concise summary of the selected insight. You can then ask follow-up questions or explore its implications.

![Trends tab with Ask AI buttons on trend cards and Coworker in the right rail](assets/reporting-challenge-trends.png)

## How-to videos {#video}

➡️ Watch how to measure challenge performance with challenge reports

>[!VIDEO](https://video.tv.adobe.com/v/3497534?quality=12)

{{$include /help/_includes/do-not-localize/loyalty-challenges/ai-augmented-loyalty-performance.md}}
