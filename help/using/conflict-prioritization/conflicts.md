---
title: Identify potential conflicts in journeys & campaigns
description: Learn how to identify potential conflicts in journeys & campaigns.
role: User
level: Beginner
exl-id: efbb5ac4-4c07-4c62-9460-39eb4fed129a
TQID: https://experienceleague.adobe.com/aHKVhTvmIDcKAshlobAfBBOt8XtpA-cFWdHJxLfovQo
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: fd59660e-de8a-4bfb-85dc-7fa546030c49
    internal-label: Conflict & prioritization
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
subfeature_v2:
  - id: f3fe4813-f254-4f8f-99cc-24bd67f119e1
    internal-label: Rules set configuration
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: bce87dde-a4ab-44c9-8a18-ad66e4ddb377
    internal-label: Customer experience
---
# Detect potential conflicts in journeys & campaigns {#conflict}

>[!BEGINSHADEBOX]

**On this page:** Spot overlapping journeys and campaigns before they go live so you can avoid bombarding customers with too many communications at once.

>[!ENDSHADEBOX]

As marketers increase the volume of Campaigns and Journeys in Journey Optimizer, it becomes increasingly difficult for a marketer to know if they are bombarding their customers with too many marketing interactions. It is therefore essential to easily identify when there are overlapping campaigns and journeys to ensure they are striking the right balance of marketing communications while mitigating the risk of customer fatigue.  

Key areas to monitor for potential overlap are:

* **Timeline** (start and end dates): Are too many journeys running simultaneously? 
* **Audience**: What percentage of my journey audience is also part of other journeys? 
* **Channel**: Are there other communications scheduled for the same timeframe, and if so, how many?  
* **Capping Rule Set**: Which types of journeys am I capping and is there overlap within those? 
* **Channel Configuration**: Are there other journeys or campaigns using any channel configuration that is being used in the same journey or campaign that might prevent the journey or campaign from being shown to the end user?

➡️ [Discover this feature in video](#video)

## How Journey Optimizer detects conflicts {#detection}

Below is a summary of how Journey Optimizer identifies potential conflicts for journeys and campaigns:

* **Conflict identification scope**: Conflicts are shown only for live or scheduled campaigns and journeys.
* **Unitary journeys**: If the selected journey is unitary, other journeys that start with the same event are displayed, as this event will trigger all such journeys.
* **Audience qualification and Read Audience/Business Event** journeys: If the selected journey is either an Audience qualification or a Read Audience/Business Event journey, all other journeys of the same type with a valid audience are displayed, as there can be overlaps between the audiences.
* **Campaigns**: Since all campaigns are targeting audiences and there is no concept of events, all campaigns potentially conflict with segment-triggered journeys (starting with a Read audience activity).
* **Live/Scheduled campaigns**: Live and scheduled campaigns may conflict with one another due to potential audience overlap. For any given campaign, all live or scheduled campaigns are listed in the conflict viewer.

## View identified conflicts for a given journey or campaign {#view}

>[!CONTEXTUALHELP]
>id="ajo_campaigns_campaign_conflict"
>title="View potential conflicts"
>abstract="Check whenever there’s a possibility of overlap with other campaigns. Conflicts are shown for live and scheduled campaigns only. Note that the button becomes available as soon as you have assigned any of the following settings: **[!UICONTROL Start / end date]**, **[!UICONTROL Audience]**, **[!UICONTROL Channel]**, **[!UICONTROL Channel configuration]**, and **[!UICONTROL Rule set]**."

>[!CONTEXTUALHELP]
>id="ajo_journey_conflict"
>title="View potential conflicts"
>abstract="Check whenever there’s a possibility of overlap with other journeys. Conflicts are shown for live and scheduled journeys only. Note that the button becomes available as soon as you have assigned any of the following settings: **[!UICONTROL Start / end date]**, **[!UICONTROL Audience]**, **[!UICONTROL Channel]**, **[!UICONTROL Channel configuration]**, and **[!UICONTROL Rule set]**."

When authoring a journey or campaign, Journey Optimizer allows you to check whenever there’s a possibility of overlap with other journeys or campaigns. To do this, follow these steps:

1. At the time of authoring a journey or campaign, click the **[!UICONTROL View Potential Conflicts]** button in the journey or campaign properties.

    ![View potential conflicts button in the journey properties pane](assets/view-conflicts.png)

    >[!NOTE]
    >
    >The **[!UICONTROL View potential conflicts]** button becomes available to select as soon as you have assigned any of the following settings: **[!UICONTROL Start / end date]**, **[!UICONTROL Audience]**, **[!UICONTROL Channel]**, **[!UICONTROL Channel configuration]**, and **[!UICONTROL Rule set]**. Ensure you select **[!UICONTROL Save]** after assigning these settings, as the button will not be selectable until changes are saved.

1. The **[!UICONTROL Potential conflicts]** window opens, allowing you to visualize all elements that are overlapping the current journey/campaign. 

    You can open an overlapping journey or campaign directly from this screen by selecting its name.

    ![Potential conflicts window listing the elements that overlap a journey](assets/potential-conflicts.png)

    >[!NOTE]
    >
    >Newly published journeys and campaigns might take up to 3-7 minutes to show up in the conflict viewer, due to caching implemented.

To further refine your search for potential overlaps, you can filter your list of campaigns and journeys based on whichever field(s) are relevant. To do this, select the filter icon in the inventory view. [Learn how to work with filters](../start/search-filter-categorize.md#filter-lists)

>[!BEGINSHADEBOX]

![Coworker icon](../start/assets/coworker-icon.png){width="20"} **Ask Coworker** - If you have access to Coworker, you can also check audience and schedule overlaps between journeys with the **Journey Analyze** skill.

Try this prompt: *Is journey [Journey Name] running in conflict with any other journey?*

[Explore Coworker skills for journeys](../building-journeys/journeys-coworker-skills.md#journey-analyze)

>[!ENDSHADEBOX]

## Resolve conflicts {#resolve}

Here are some tips to reduce the potential conflicts once they have been identified:

* Adjust the **start/end dates** to avoid overlapping campaigns or journeys.
* Refine **audience targeting** to minimize overlap between journeys.
* Implement **frequency caps** to prevent customers from receiving too many communications.
* Reduce the number of **active journeys** to manage customer experience more effectively.
* Set **priorities** on inbound actions to ensure the most important action is displayed to customers.

By leveraging these capabilities, you can ensure your marketing efforts are aligned and that you maintain the right balance in your communications strategy.

## How-to video {#video}

>[!VIDEO](https://video.tv.adobe.com/v/3435528?quality=12)

{{$include /help/_includes/do-not-localize/conflict-prioritization/ai-augmented-conflicts.md}}
