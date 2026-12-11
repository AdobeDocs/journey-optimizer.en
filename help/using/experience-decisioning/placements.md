---
title: Create email placements
description: Learn how to create placements to associate to decision policies in emails.
feature: Decisioning
topic: Integrations
role: User
level: Experienced
exl-id: 20246512-ab7e-451a-83de-49cc339c481a
version: Journey Orchestration
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: a4cb03e1-327e-499d-9de8-e0c0db8a63a2
    internal-label: Decision capabilities
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
subfeature_v2:
  - id: a7a194a0-75e2-4913-8a83-14714fbf68e6
    internal-label: Decisioning API
  - id: eb547372-2a95-4d13-b0fd-f720c9895880
    internal-label: Edge Decisioning
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
---
# Work with placements {#create-decision}

>[!BEGINSHADEBOX]

**On this page:** Create placements and associate them with decision policies in your emails so the right decision items appear in the right location and you can track their performance.

>[!ENDSHADEBOX]

## About placements {#about}

A placement is a container that is used to showcase decision items. It helps ensure that the right offer content shows up in the right location within your message.

When you add a decision policy to an email, you need to associate a placement to the component that will showcase the returned decision items. This allows you, for example, to track decision item performances across different placements in reporting.

The list of placements is accessible in the **[!UICONTROL Strategy setup]** menu. Filters are available to help you retrieve placements according to a specific channel surface or tags.

![Placements list with the Email channel selected in the side panel, showing one active email placement, columns from Name to Modified, and the Create placement button at the top right.](assets/placements-list.png)

>[!NOTE]
>
>For now  placements are available for the email channel only.

## Create a placement {#create}

To create a placement, follow these steps:

1. Browse to the **[!UICONTROL Strategy setup]** menu, select **[!UICONTROL Email]**, and click the **[!UICONTROL Create placement]** button.

    You can also create a placement directly from the email designer when adding a decision policy. [Learn how to associate a placement to an email component](../experience-decisioning/create-decision.md#save)

1. Define the placement's properties:

    ![Create placement form with the Name, Description and Tags fields, the Channel options with Email selected, the Channel configuration field, and the Cancel and Create buttons at the top.](assets/placement-create.png)

    * **[!UICONTROL Name]**: The name of the placement. Make sure to define a meaningful name to retrieve it more easily.
    * **[!UICONTROL Description]**: A description of the placement.
    * **[!UICONTROL Tags]**: Assign Adobe Experience Platform Unified Tags to the placement. This allows you to easily classify them and improve search. [Learn how to work with tags](../start/search-filter-categorize.md#tags) 
    * **[!UICONTROL Channel]**: The channel for which the placement will be used. For now placements are only available for emails.
    * **[!UICONTROL Channel configuration]**: Associate a channel configuration to the placement. [Learn how to set up channel configurations](../configuration/channel-surfaces.md).

1. Click **[!UICONTROL Create]**.

Once the placement is created, it displays in the placements list when adding a decision policy into an email. You can select it to display its properties and edit it. [Learn how to create decision policies](../experience-decisioning/create-decision.md)

![Select a placement to build syntax dialog in the email designer, listing placements with status, channel, tags and creator columns, with the Refresh and Create new buttons and a disabled Assign button.](assets/placement-list.png)

{{$include /help/_includes/do-not-localize/experience-decisioning/ai-augmented-placements.md}}
