---
solution: Journey Optimizer
product: journey optimizer
title: Coworker for campaigns
description: Discover the CX Enterprise Coworker skills for creating and managing Action and API-triggered campaigns, and for finding and inspecting Orchestrated campaigns in Adobe Journey Optimizer, with sample prompts.
feature: Campaigns
topic: Artificial Intelligence
role: User
level: Beginner
mini-toc-levels: 1
exl-id: 4e155d9d-4f5d-4acf-af3c-5b0b50e885ef
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: a653cc2e-bc85-4353-a306-399e5b247978
    internal-label: Journey Optimizer campaigns
  - id: b423a773-0a58-4a77-b65d-3dd4ae6ef841
    internal-label: Campaign Orchestration
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
---

# Coworker for campaigns {#campaigns-coworker-skills}

>[!BEGINSHADEBOX]

**On this page:** See what Coworker can do for your campaigns, with prompts to try for each skill.

>[!ENDSHADEBOX]

Describe the campaign you want: Coworker creates it as a draft, checks that it's ready to publish, and helps you edit, copy, or retire it later. For your Orchestrated campaigns, Coworker gives you live visibility into your campaign data, without using the API or navigating the Journey Optimizer UI. New to Coworker? Start with [Use Coworker in Journey Optimizer](../start/coworker.md).

| Skill | What it does |
| --- | --- |
| [Campaign Manage](#campaign-manage) | Creates, finds, edits, checks, copies, and retires your Action and API-triggered campaigns. |
| [Orchestrated Campaign Workflow](#orchestrated-campaign-workflow) | Finds and inspects your Orchestrated campaigns, without changing them. |

## Campaign Manage {#campaign-manage}

Chat with Coworker to create, find, edit, check, copy, and retire your Action and API-triggered campaigns, before and after publication. You can also attach a language setting to a campaign, to get one message variant per locale. Before each change, Coworker shows you a plan and waits for your confirmation. Changes always go to a draft, and you publish the campaign in Journey Optimizer.

| You want to | Ask Coworker |
| --- | --- |
| Create a campaign | *Create an email campaign for VIP customers next Tuesday at 9 am* |
| Find campaigns | *Show me my draft email campaigns* |
| Edit a campaign | *Change the end date of the Summer Sale campaign to August 31* |
| Check a campaign before you publish it | *Is the Q4 launch campaign ready to publish?* |
| Copy a campaign | *Duplicate the Black Friday campaign for Cyber Monday* |
| Retire a campaign | *Archive the spring promo campaign* |
| Make a campaign multilingual | *Make the Spring launch multilingual with our EU languages* |

>[!BEGINSHADEBOX]

**Good to know:**

* Campaign Manage doesn't support Orchestrated campaigns. To find and inspect them, use [Orchestrated Campaign Workflow](#orchestrated-campaign-workflow).
* **Create**: you can create scheduled, API-triggered, or IP warmup campaigns on any channel. Coworker asks for what's missing, such as the audience, channel configuration, send time, and time zone.
* **Edit**: when you change a live campaign, Coworker creates a new draft version, and the live version keeps running until you publish the draft. You can turn off a channel in a campaign, but not remove it, and the campaign type and category can't change after the campaign is created. A one-time campaign that has already been sent can't get a new draft: duplicate it instead.
* **Check**: Coworker checks whether a campaign is ready to publish, or to resume after it was stopped. It explains each error and warning, and proposes a fix when it can.
* **Archive and delete**: you can archive a stopped, completed, or failed campaign, delete a draft that was never published, or discard the unpublished draft of a published campaign. Coworker asks you to confirm each archive or delete.
* **Content and languages**: to write or change message content, Coworker uses its [tools for content management](../content-management/content-management-coworker-skills.md) when they're available. Otherwise, edit the content in [!DNL Journey Optimizer]. New language variants keep the original content until they are translated, and a language setting can't be removed once it's attached.
* **Permissions**: Campaign Manage uses your [!DNL Journey Optimizer] permissions. If one is missing, Coworker tells you which one.
* **Currently not supported**: publishing, activating, stopping, resuming, approving, or simulating campaigns, and managing tags, labels, folders, and content experiments. Check the campaign with Coworker, then take these actions in [!DNL Journey Optimizer].

>[!ENDSHADEBOX]

## Orchestrated Campaign Workflow {#orchestrated-campaign-workflow}

List, filter by tag name, search, or count your Orchestrated campaigns: Coworker renders the results as a dashboard with metric cards, charts, and a campaign table. You can also fetch a single campaign by name or ID to see its details, status, lifecycle, execution history, embedded campaigns, deep link, or activity graph.

| You want to | Ask Coworker |
| --- | --- |
| List and browse your campaigns | *List all my orchestrated campaigns.* |
| Filter and search campaigns | *Show LIVE OCs using email.* |
| Count campaigns | *How many orchestrated campaigns are tagged Loyalty?* |
| Inspect a campaign | *Show me the details of the Summer Re-engagement OC.* |
| See who published a campaign | *Who published the Welcome Series OC?* |
| Check the execution history | *Did the Holiday Promo OC fail?* |
| Visualize the campaign graph | *Draw the graph for the Onboarding orchestrated campaign.* |

>[!BEGINSHADEBOX]

**Good to know:**

* The skill only covers Orchestrated campaigns, not journeys. For Action and API-triggered campaigns, use [Campaign Manage](#campaign-manage).
* This skill replaces the Orchestrated Campaign List, Orchestrated Campaign Get, and Orchestrated Campaign Workflow Renderer skills.
* **Currently not supported**: creating, editing, publishing, or deleting Orchestrated campaigns, and Orchestrated campaign analytics and performance reporting.
* For the manual steps, see [Access and browse campaigns](manage-campaigns.md#access), [Search and filter campaigns](manage-campaigns.md#search-filter), [Campaign lifecycle at a glance](../orchestrated/start-monitor-campaigns.md#lifecycle), [Logs and tasks](../orchestrated/start-monitor-campaigns.md#logs-tasks), and [Orchestrate campaign activities](../orchestrated/orchestrate-activities.md).

>[!ENDSHADEBOX]

{{$include /help/_includes/do-not-localize/orchestrated/ai-augmented-orchestrated-campaigns-coworker-skills.md}}
