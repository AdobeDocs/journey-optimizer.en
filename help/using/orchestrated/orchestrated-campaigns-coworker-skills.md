---
solution: Journey Optimizer
product: journey optimizer
title: Coworker for Orchestrated campaigns
description: Discover the CX Enterprise Coworker skill for finding and inspecting Orchestrated campaigns in Adobe Journey Optimizer, with sample prompts.
feature: Campaigns
topic: Artificial Intelligence
role: User
level: Beginner
version: Campaign Orchestration
mini-toc-levels: 1
exl-id: 4e155d9d-4f5d-4acf-af3c-5b0b50e885ef
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: b423a773-0a58-4a77-b65d-3dd4ae6ef841
    internal-label: Campaign Orchestration
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
---

# Coworker for Orchestrated campaigns {#orchestrated-campaigns-coworker-skills}

>[!BEGINSHADEBOX]

**On this page:** Explore Coworker capabilities in Adobe Journey Optimizer for finding Orchestrated campaigns and inspecting their details, history, and activity graph.

>[!ENDSHADEBOX]

Coworker brings natural-language tools into Adobe Journey Optimizer to help you find and inspect your Orchestrated campaigns. Use the Orchestrated Campaign Workflow skill to browse, search, filter, and count your campaigns, retrieve the details of a single campaign, and draw its activity graph. You get live visibility into your campaign data without using the API or navigating the Journey Optimizer UI.

This skill is read-only. Creating, editing, publishing, or deleting Orchestrated campaigns through Coworker is not supported.

Learn more:

* [Coworker skills for Journey Optimizer](../start/ai-features.md#cx-coworker-skills) — overview of Coworker skills across Journeys, Loyalty, Content Management, Decisioning, Channels, and Orchestrated campaigns in Journey Optimizer.
* [Coworker documentation](https://experienceleague.adobe.com/en/docs/cx-enterprise-ai/experience-cloud-ai/coworker/overview){target="_blank"} — overview of Coworker's Campaigns, Chat, and Projects capabilities.
* [Coworker Chat UI guide](https://experienceleague.adobe.com/en/docs/cx-enterprise-ai/experience-cloud-ai/coworker/chat/ui-guide){target="_blank"} — how to access and navigate Coworker Chat.

## Orchestrated Campaign Workflow {#orchestrated-campaign-workflow}

Orchestrated Campaign Workflow (`orchestrated-campaign-workflow`) lets you read your Orchestrated campaigns. You can list, filter by tag name, search, or count your campaigns, and Coworker renders the results as a rich dashboard with metric cards, charts, and a campaign table. You can also fetch a single campaign by name or ID to see its details, status, lifecycle, execution history, embedded campaigns, deep link, or activity graph. This skill replaces the Orchestrated Campaign List, Orchestrated Campaign Get, and Orchestrated Campaign Workflow Renderer skills.

### Key use cases

<table style="table-layout: fixed; width: 100%; border-collapse: collapse; border: 1px solid #d9d9d9;">
<colgroup>
<col style="width: 40%">
<col style="width: 60%">
</colgroup>
<tr><th style="padding: 12px; border: 1px solid #d9d9d9; background-color: #f5f5f5; text-align: left; vertical-align: top;">Use Case</th><th style="padding: 12px; border: 1px solid #d9d9d9; background-color: #f5f5f5; text-align: left; vertical-align: top;">Sample Prompts</th></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>List and browse your Orchestrated campaigns</strong><br>Get an overview of your Orchestrated campaigns, as a dashboard with metric cards, charts, and a campaign table.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"List all my orchestrated campaigns."</td></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Filter and search campaigns</strong><br>Filter or search campaigns, for example by status, channel, or tag name.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"Show LIVE OCs using email."</td></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Count campaigns</strong><br>Count the campaigns that match a criterion, such as a tag.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"How many orchestrated campaigns are tagged Loyalty?"</td></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Inspect a campaign</strong><br>Retrieve the details, status, metadata, and lifecycle of a specific campaign, such as who published it.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"Show me the details of the Summer Re-engagement OC."<br><br>"Who published the Welcome Series OC?"</td></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Check the execution history</strong><br>See how many times a campaign ran and whether it failed.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"Did the Holiday Promo OC fail?"</td></tr>
<tr><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;"><strong>Visualize the campaign graph</strong><br>Draw the activity graph of a campaign.</td><td style="padding: 12px; border: 1px solid #d9d9d9; vertical-align: top;">"Draw the graph for the Onboarding orchestrated campaign."</td></tr>
</table>

### Limitations

* Creating, editing, publishing, or deleting Orchestrated campaigns is not supported.
* Orchestrated campaign analytics and performance reporting are not supported.
* The skill only covers Orchestrated campaigns, not regular campaigns or journeys.

{{$include /help/_includes/do-not-localize/orchestrated/ai-augmented-orchestrated-campaigns-coworker-skills.md}}
