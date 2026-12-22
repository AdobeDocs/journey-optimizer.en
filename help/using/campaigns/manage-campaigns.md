---
solution: Journey Optimizer
product: journey optimizer
title: Access & manage campaigns
description: Learn how to access and manage your campaigns in Journey Optimizer.
feature: Campaigns
topic: Content Management
role: User
mini-toc-levels: 1
level: Beginner
keywords: manage campaigns, status, schedule, access, optimizer
exl-id: 1b88c84e-9d92-4cc1-b9bf-27a2f1d29569
TQID: https://experienceleague.adobe.com/k-BZOO4BOzdW2TVlBrDx1CH-Wte7KEXffXqZYRvUI7w
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: a653cc2e-bc85-4353-a306-399e5b247978
    internal-label: Journey Optimizer campaigns
subfeature_v2:
  - id: f7479fa1-474b-479d-8c98-f6cee5865a38
    internal-label: API triggered campaigns
  - id: ee67bd4a-25ee-4cdd-9eab-0d7549fde0c6
    internal-label: Campaign management
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: cdd65e7e-8839-44a2-bc21-0e03623b5dd1
    internal-label: Optimization
---
# Access & manage campaigns {#manage-campaigns}

>[!BEGINSHADEBOX]

**On this page:** Access, search, and organize your campaigns, understand each lifecycle status, and use the calendar and common operations so you can keep your campaign workspace efficient and act on each campaign at the right time.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_targeting_workflow_list"
>title="Orchestrated campaigns inventory"
>abstract="In this screen, you can access the full list of Orchestrated campaigns, check their current status, last/next execution dates, and create a new Orchestrated campaign."

>[!CONTEXTUALHELP]
>id="ajo_orchestration_campaign_action"
>title="Action"
>abstract="This section lists all the actions used inside the Orchestrated campaign."

Learn how to access, organize, and manage your campaigns in Adobe Journey Optimizer. This guide covers everything from finding campaigns to understanding statuses, performing common operations, and maintaining your campaign workspace.

>[!BEGINSHADEBOX]

**Jump directly to what you need:**

* **Create a new campaign** - [Choose your campaign type](get-started-with-campaigns.md#campaign-types) | [Create Action campaign](create-campaign.md) | [Create API-triggered campaign](api-triggered-campaigns.md) | [Create Orchestrated campaign](../orchestrated/gs-orchestrated-campaigns.md)
* **Find existing campaigns** - [Search and filter](#access) | [Organize with folders](#folders)
* **View campaign performance** - [Campaign reports](../reports/campaign-global-report-cja.md)
* **Schedule campaigns** - [Use the calendar](#calendar)
* **Manage conflicts** - [Conflict management guide](../conflict-prioritization/gs-conflict-prioritization.md)

>[!ENDSHADEBOX]

## Access and browse campaigns {#access}

Campaigns are accessible from the **[!UICONTROL Campaigns]** menu. Use the tabs to browse campaigns by type: **[!UICONTROL Action]**, **[!UICONTROL API triggered]**, and **[!UICONTROL Orchestration]**. Learn more about the [types of campaigns](get-started-with-campaigns.md#campaign-types). Available types depend on your license agreement and your permissions.

>[!BEGINTABS]

>[!TAB Action campaigns]

Select the **[!UICONTROL Action]** tab to access the list of Action campaigns.

By default, the list shows all campaigns with the **[!UICONTROL Draft]**, **[!UICONTROL Scheduled]**, and **[!UICONTROL Live]** statuses. To display stopped, completed, and archived campaigns, you need to clear the filter.

![Action tab of the Campaigns inventory with default status filters](assets/create-campaign-list.png)

>[!TAB API triggered campaigns]

Select the **[!UICONTROL API triggered]** tab to access the list of API triggered campaigns.

By default, the list shows all campaigns with the **[!UICONTROL Draft]**, **[!UICONTROL Scheduled]**, and **[!UICONTROL Live]** statuses. To display stopped, completed, and archived campaigns, you need to clear the filter.

![API triggered tab of the Campaigns inventory](assets/api-triggered-list.png)

>[!TAB Orchestrated campaigns]

Select the **[!UICONTROL Orchestration]** tab to access the list of Orchestrated campaigns.

![Orchestration tab of the Campaigns inventory listing Orchestrated campaigns](assets/inventory.png){zoomable="yes"}

Each Orchestrated campaign in the list displays information such as the campaign's current [status](#statuses), the associated channel and tags, or the last time it was modified. You can customize the displayed columns by clicking the ![Configure layout button](assets/do-not-localize/inventory-configure-layout.svg) button.

>[!ENDTABS]

### Search and filter campaigns {#search-filter}

In addition, a search bar and filters are available to facilitate easy searching within the list. For example, you can filter campaigns to display only those associated to a given channel or tag, or those created during a specific date range.

>[!BEGINSHADEBOX]

![Coworker icon](../start/assets/coworker-icon.png){width="20"} **Ask Coworker** - If you have access to Coworker, you can also list, search, filter, and count your Orchestrated campaigns with the **Orchestrated Campaign Workflow** skill.

Try this prompt: *List all my orchestrated campaigns.*

[Explore Coworker skills for campaigns](campaigns-coworker-skills.md#orchestrated-campaign-workflow)

>[!ENDSHADEBOX]

### Organize campaigns with folders {#folders}

In the Campaigns inventory, click the **[!UICONTROL Show folders]** icon to open the folder view and organize your campaigns. [Learn how to work with folders](../start/search-filter-categorize.md#organize-folders) in *Search, filter, organize*.

![Show folders icon in the Campaigns inventory](assets/folders-view-campaigns.png)

>[!AVAILABILITY]
>
>Folders for journeys and campaigns are in limited availability. For current release status, see the [Journey Optimizer release cycle](../rn/releases.md).

## Campaign operations {#operations}

The ![More actions](assets/do-not-localize/rule-builder-icon-more.svg) button in the campaigns inventory allows you to perform various operations.

![More actions menu for a campaign in the Campaigns inventory](assets/inventory-actions.png)

### Available actions

**For all campaign types:**

* **[!UICONTROL View all time report]** / **[!UICONTROL View last 24 hours report]** - Access reports to measure and visualize the impact and performances of your campaigns. [Learn more about campaign reports →](../reports/campaign-global-report-cja.md)
* **[!UICONTROL Edit tags]** - Edit the tags associated to the campaign. [Learn how to use tags →](../start/search-filter-categorize.md#add-tags)
* **[!UICONTROL Duplicate]** - Use this option to duplicate a campaign, for example to execute an Orchestrated campaign that has been stopped. [Learn more about duplicating →](#duplicate-a-campaign)
* **[!UICONTROL Delete]** - Use this option to delete a campaign. [Learn more about deleting →](#delete-a-campaign)
* **[!UICONTROL Archive]** - Archive the campaign. All archived campaigns are deleted on a rolling schedule 30 days after their last modified date. This action is available for **[!UICONTROL Completed]**, **[!UICONTROL Stopped]**, and **[!UICONTROL Failed]** campaigns. [Learn more about archiving →](#archive-a-campaign)

**For Action and API triggered campaigns only:**

* **[!UICONTROL Subscribe to alerts]** - Choose which campaign lifecycle system alerts apply to this campaign only (in addition to any sandbox-wide alert subscriptions). [Learn more about system alerts →](../reports/alerts.md#subscribe-alerts)
* **[!UICONTROL Add to package]** - Add the campaign to a package in order to export it to another sandbox. [Learn how to export objects →](../configuration/copy-objects-to-sandbox.md)
* **[!UICONTROL Open draft version]** - If a new version of the campaign has been created and has not been activated yet, you can access its draft version using this action.

**For Orchestrated campaigns only:**

* **[!UICONTROL Back to draft]** - Unpublish and revert a campaign to draft status for error recovery. This action is available when a scheduled campaign has not yet started, or when a live campaign encounters an error before any executions are completed. [Learn more about reverting campaigns →](../orchestrated/start-monitor-campaigns.md#back-to-draft)

### Bulk actions {#bulk-actions-campaigns}

You can select multiple campaigns at once and apply bulk operations to all of them. Available operations include adding items to a package, moving them to a folder, editing tags, managing access, and deleting. [Learn more about bulk actions →](../start/search-filter-categorize.md#bulk-actions)

## Understanding campaign status {#statuses}

Each campaign moves through a lifecycle that is reflected by its status in the interface. Understanding these statuses helps you know what actions are available and what to do next.

| Status | Action campaigns | API-triggered campaigns | Orchestrated campaigns | What it means | Next actions |
|--------|:----------------:|:-----------------------:|:----------------------:|---------------|--------------|
| **[!UICONTROL Draft]** | ✅ | ✅ | ✅ | Being edited, not activated | Continue editing or [activate campaign](review-activate-campaign.md) |
| **[!UICONTROL Scheduled]** | ✅ | ✅ | ✅ | Configured for specific start date | Wait for launch, [modify if needed](#modify), or [view in calendar](#calendar) |
| **[!UICONTROL Live]** | ✅ | ✅ | ✅ | Activated and running | [Monitor performance](../reports/campaign-global-report-cja.md), [create new version](#modify) if needed. For Orchestrated campaigns: [revert to draft](../orchestrated/start-monitor-campaigns.md#back-to-draft) for scheduled campaigns not yet started or campaigns with execution errors before any executions are completed |
| **[!UICONTROL In review]** | ✅ | ✅ | — | Submitted for approval | Wait for [approval](../test-approve/gs-approval.md) or modify |
| **[!UICONTROL Stopped]** | ✅ | ✅ | ✅ | Manually stopped, cannot reactivate (a one-time campaign can be [resumed once](#stop)) | [Duplicate to reuse](#duplicate-a-campaign) or [archive](#archive-a-campaign) |
| **[!UICONTROL Completed]** | ✅ | ✅ | ✅ | Execution complete (auto-assigned 3 days after activation or at end date for recurring) | [View reports](../reports/campaign-global-report-cja.md), [archive](#archive-a-campaign), or [duplicate](#duplicate-a-campaign) |
| **[!UICONTROL Failed]** | ✅ | ✅ | — | Execution failed | Check logs, fix issues, [duplicate to retry](#duplicate-a-campaign), or [archive](#archive-a-campaign) |
| **[!UICONTROL Archived]** | ✅ | ✅ | ✅ | Archived (auto-deleted 30 days after the last modified date) | [Retrieve using filter](#access) if needed |
| **[!UICONTROL Publishing]** | — | — | ✅ | Being published | Wait for publishing to complete |

>[!NOTE]
>
>For Action and API-triggered campaigns, the "Open draft version" icon next to a **[!UICONTROL Live]** or **[!UICONTROL Scheduled]** status indicates that a new version has been created and has not been activated yet.

>[!NOTE]
>
>For Action campaigns that target a batch audience, you can follow the audience export and delivery jobs, and check their details and runs, in the Adobe Experience Platform **Job schedules** view. [Learn about job schedule details](https://experienceleague.adobe.com/en/docs/experience-platform/run-and-operate/job-schedules/job-schedules-details#campaign-details){target="_blank"}

### Error indicators {#error-indicators}

When an error occurs within one of your campaigns, a warning icon appears alongside the campaign's status. Click on it to display information regarding the alert. These alerts may occur in various situations, such as when the campaign message has not been published or if the chosen configuration is incorrect.

![Campaign Notifications dialog with a message not published alert](assets/campaign-alerts.png)

>[!NOTE]
>
>Assets/Images are accessible in delivered content for up to 2 years (730 days) since their first publication in any fragment/inline message. Re-publishing is required after this expiry period (any time after 730 days) to keep them accessible for another 2 years. Any re-publication done within 730 days of the first publication will not extend the expiry of assets/images to the next 730 days.

## Calendar

Campaign schedules are shown in the unified **[!UICONTROL Calendar]** menu with journey schedules. [Learn how to use the Calendar](../start/calendar.md).

## Modify and stop recurring Action campaigns {#modify}

### Modify an Action campaign {#modify-an-action-campaign}

To modify and create a new version of a recurring Action campaign, follow these steps:

1. Open the Action campaign then click the **[!UICONTROL Modify campaign]** button.

1. A new version of the campaign is created. You can check the live version by clicking **[!UICONTROL Open live version]**.

    ![Open live version button in the top bar of a draft campaign](assets/create-campaign-draft.png)

    The draft version has its own version ID. The current live version remains available while you work on the draft; activating the draft replaces the live version.

    For campaigns with a decision policy that includes a content experiment, a campaign version can contain a cloned decision policy and a separate experiment. Treatment assignments, including test and control group membership, may be re-segmented between versions, so do not assume assignments or results are continuous across versions. Account for the version boundary when interpreting experiment results.

    In the campaigns list, activated campaigns with a draft version in progress display with a specific icon in the **[!UICONTROL Status]** column. Click this icon to open the draft version of the campaign.

    ![Draft version in progress icon in the Status column of a Live campaign](assets/create-campaign-edit-list.png)

1. Once your changes are ready, you can activate the new version of the campaign (see [Review and activate a campaign](review-activate-campaign.md)).

    >[!IMPORTANT]
    >
    >Activating the draft will replace the live version of the campaign.

**Related topics:**
* [Campaign properties](campaign-properties.md)
* [Campaign actions](campaign-action.md)
* [Campaign content](campaign-content.md)
* [Campaign audience](campaign-audience.md)
* [Campaign schedule](campaign-schedule.md)

### Edit a published message {#edit-published-message}

When a campaign is activated, its messages are published and the campaign is **[!UICONTROL Live]**. For Action and API-triggered campaigns:

* A published message cannot be updated directly. To change it, create a new version of the campaign, edit the draft version, then activate it. See [Modify an Action campaign](#modify-an-action-campaign).
* A new version can only be created from a published (Live) message. A message that is still a draft is edited directly.
* A published message cannot be set back to **[!UICONTROL Draft]**. Create a new version instead.

### Stop an Action campaign {#stop}

To stop a recurring campaign, open it then click the **[!UICONTROL Stop campaign]** button.

![Stop campaign button in the top bar of a live campaign](assets/create-campaign-stop.png)

>[!IMPORTANT]
>
>Stopping a campaign will not stop an ongoing sending but it will stop a scheduled sending or the next occurrences if sending is already ongoing.

A stopped one-time campaign can be resumed only once, within a limited time after it is stopped. If you stop it again after resuming it, you cannot resume it a second time.

## Archive a campaign {#archive-a-campaign}

With time, the list of campaigns keeps growing and eventually makes it more difficult to browse completed, stopped, and failed campaigns.

To prevent this, you can archive completed, stopped, and failed campaigns that you do not need anymore. To do this, click the ellipsis button then select **[!UICONTROL Archive]**.

![Archive option in the More actions menu of a campaign](assets/create-campaign-archive.png)

Archived campaigns can then be retrieved using the dedicated filter in the list.

## Delete a campaign {#delete-a-campaign}

To delete a campaign, use the ellipsis ![More actions](assets/do-not-localize/rule-builder-icon-more.svg) button and select **[!UICONTROL Delete]**.

![Delete option in the More actions menu of a campaign](assets/delete-a-campaign.png){width="70%"}
 
>[!IMPORTANT]
>
>This option is available for **[!UICONTROL Draft]** campaigns only.

## Duplicate a campaign {#duplicate-a-campaign}

To duplicate a campaign, for example if it has been stopped, use the ellipsis ![More actions](assets/do-not-localize/rule-builder-icon-more.svg) button and select **[!UICONTROL Duplicate]**.
 
Enter the name of the campaign and confirm.

The campaign is created and added to the campaign list.

## Additional resources

* **Getting started** - [Get started with campaigns](get-started-with-campaigns.md) | [Create your first Action campaign](create-campaign.md) | [API-triggered campaigns guide](api-triggered-campaigns.md) | [Orchestrated campaigns guide](../orchestrated/gs-orchestrated-campaigns.md)

* **Campaign configuration** - [Campaign properties](campaign-properties.md) | [Campaign actions and channels](campaign-action.md) | [Campaign content design](campaign-content.md) | [Campaign audience selection](campaign-audience.md) | [Campaign scheduling](campaign-schedule.md)

* **Advanced features** - [Approval workflows](../test-approve/gs-approval.md) | [Conflict management & prioritization](../conflict-prioritization/gs-conflict-prioritization.md) | [Frequency capping by channel](../conflict-prioritization/channel-capping.md) | [Priority scores](../conflict-prioritization/priority-scores.md) | [Export campaigns to other sandboxes](../configuration/copy-objects-to-sandbox.md)

* **Monitoring & optimization** - [Campaign reports (CJA)](../reports/campaign-global-report-cja.md) | [Set up alerts](../reports/alerts.md) | [Job schedules (Adobe Experience Platform)](https://experienceleague.adobe.com/en/docs/experience-platform/run-and-operate/job-schedules/job-schedules-details#campaign-details){target="_blank"}

* **Organization** - [Work with tags](../start/search-filter-categorize.md) | [Manage permissions](../administration/ootb-product-profiles.md)

{{$include /help/_includes/do-not-localize/campaigns/ai-augmented-manage-campaigns.md}}
