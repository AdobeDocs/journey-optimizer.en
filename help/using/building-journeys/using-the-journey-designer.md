---
solution: Journey Optimizer
product: journey optimizer
title: Design your journey
description: Learn how to design your journey
feature: Journeys, Activities
topic: Content Management
role: User
level: Intermediate
keywords: design, canvas, journey, interface, drag, drop
exl-id: 1998f6fc-60fd-4038-8669-39cd55bc02d1
version: Journey Orchestration
TQID: https://experienceleague.adobe.com/Mn8oR-jsUTbkXoohAgCulA-SBY8xRVy75z6H7j9ETvE
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: b3538224-471e-4c63-a444-9b19d89ae29c
    internal-label: Activities
  - id: d998adac-2f81-400b-a669-d07bb196e4eb
    internal-label: Journeys
subfeature_v2:
  - id: d8353d85-5da7-453d-bd68-40ad33fa0ab7
    internal-label: Action activities
  - id: b5e335a9-0e5f-4dda-8845-c4ac5dca2be4
    internal-label: Orchestration activities
  - id: c3f67a94-f1ff-4f5e-bf6f-bc22405930a3
    internal-label: Wait activity
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: b5520579-b31f-4df7-9281-f0d9f91e2edc
    internal-label: Customer engagement
  - id: bce87dde-a4ab-44c9-8a18-ad66e4ddb377
    internal-label: Customer experience
---
# Design your journey {#design-your-journey}

>[!BEGINSHADEBOX]

**On this page:** Learn how to use the journey designer canvas and palette to drag and drop events, orchestration, and action activities into a sequenced flow that builds your journey.

>[!ENDSHADEBOX]

[!DNL Adobe Journey Optimizer] includes an omnichannel orchestration canvas which allows marketers to harmonize marketing outreach with one-to-one customer engagement. The user interface allows you to easily drag and drop activities from the palette into the canvas to build your journey. Note that you can also double-click on an activity to add it in the canvas, at the next available step. 

Events, orchestration and action activities have a specific role and place in the process. The activities are sequenced: when an activity is finished, the flow continues and processes the next activity, and so on. 

## Get started with journey design {#gs-journey-design}

The **palette** is on the left-hand side of the screen. All available activities are sorted into several categories: [Events](#jo-event), [Orchestration](#jo-orch) and [Actions](#jo-actions). You can expand/collapse the different categories by clicking on their name. To use an activity in your journey, drag and drop it from the palette into your canvas. 

When starting a new journey, elements that cannot be dropped in the canvas as the first step are hidden. This concerns all actions, the condition activity, the wait and the reaction.

![Journey designer interface with palette, canvas, and properties pane](assets/journey38.png)

The **[!UICONTROL Filter items]** icon in the top left corner allows you to display the following filters:

* **Show only available items**: hide or display unavailable elements in the palette, for example the events that use a different namespace than the ones used in your journey. By default, unavailable items are hidden. If you choose to display them, they will appear greyed out. 

* **Show only recent items**: this filter allows you to only display the last five events and actions used, in addition to out-of-the-box ones. This is specific to each user. By default, all items are displayed.

You can also use the **[!UICONTROL Search]** field. Only events and actions are filtered.

The **canvas** is the central zone in the journey designer. It is in this zone that you can drop your activities and configure them. Click on an activity in the canvas to configure it. This opens the activity configuration pane on the right-hand side. 

![Journey canvas with activity configuration pane open on the right](assets/journey39.png)

The **toolbar**, located in the top right corner of the canvas, allows you to show/hide the grid, zoom in/out and download a screenshot of the canvas. See this [section](../building-journeys/journey-properties.md#timeout_and_error).

<!--and show/hide timeout and error paths-->

![Journey toolbar with zoom, grid, and screenshot controls](assets/toolbar.png){width="70%"}

>[!NOTE]
>
>If you are using the new canvas experience, see [Use the toolbar icons](#use-the-toolbar-icons) instead.

The **activity configuration pane** appears when you click on an activity in the palette. Fill in the required fields. Click the **[!UICONTROL Delete]** icon to delete the activity. Click **[!UICONTROL Cancel]** to cancel the modifications or **[!UICONTROL Ok]** to confirm. To delete activities, you can also select one activity (or several) and press the backspace key. Pressing the escape key will close the activity configuration pane. 

By default, read-only fields are hidden. To show read-only fields, click the **Show read-only fields** icon at the top left of the activity configuration pane. This setting applies to all activities in all journeys. 

![Activity configuration pane with Show read-only fields option](assets/journey59bis.png)

Depending on the journey's status, you can perform different actions on your journey using the buttons available in the top right corner: **[!UICONTROL Publish]**, **[!UICONTROL Duplicate]**, **[!UICONTROL Delete]**, **[!UICONTROL Test mode]**, **[!UICONTROL Manage access]**, **[!UICONTROL Alerts]**. These buttons appear when no activity is selected. Some buttons will appear contextually. The test mode log button appears when test mode is activated. 

![Journey action buttons: Publish, Duplicate, Delete, Test mode, Manage access, Alerts](assets/journey41.png)

For a **[!UICONTROL Draft]** journey, the **[!UICONTROL Validate]** button in the journey header runs configuration checks before testing, simulation, a dry run, publication, or an approval request. It replaces **[!UICONTROL Publish]** until the journey has a current, passed validation. Review errors and warnings in the Alerts panel, resolve any errors, and validate again before continuing. [Learn about journey validation](publish-journey.md#validate).

## New journey canvas experience {#canvas-capabilities}

A **new user interface** is available for the journey canvas, built to scale with your most complex use cases:

* **Performance** — Handles large journeys with many steps and branches efficiently.
* **Automatic layout** — Automatically organizes activities for better readability.
* **Guided authoring** — Provides a structured authoring experience to help you build journeys with ease and efficiency.

![New journey canvas experience](assets/journey-new-canvas.png)

Newly created journeys use the new canvas experience. For journeys created before this change, you can switch to the new experience by clicking the **[!UICONTROL New experience]** button in the journey canvas. To revert to the old experience, click the **[!UICONTROL Old experience]** button.

![Switch between the old and new journey canvas experience](assets/journey-new-experience-switch.png)

Watch this [how-to video](#video) for a full walkthrough of the new canvas experience.

### Add activities to your journey

To add an activity to your canvas, click the plus (+) icon between two activities and select an activity from the list to add it to your journey.

  ![Add an activity from the canvas using the plus icon](assets/journey-canvas-add-activity.png)

The list automatically filters to show only the activities that can be added at that specific location in your journey, rather than every activity available in the palette. If you want to see every activity regardless of location, click the **[!UICONTROL Filter items]** icon and clear the **[!UICONTROL Show only available items]** option.

### Use the toolbar icons

The toolbar in the top right corner of the canvas provides quick access to essential functions. Use these tools to customize your canvas view and manage complex journey layouts.

![Canvas toolbar](assets/journey-canvas-toolbar.png)

| Toolbar icon | Description |
|--- |--- |
| Expand all | Expand all channel activities to show a thumbnail preview of their content directly on the canvas. Click any thumbnail to open a fullscreen preview. |
| Download canvas image | Capture your current canvas view as an image and save it on your computer. |
| Share feedback | Open a feedback form to let us know if you are missing something on the new canvas or have an idea to make it better. |
| Multiple selection | Switch to selection mode to select multiple activities. |
| Rotate | Change the orientation of your canvas layout. |
| Fit to screen | Automatically adjust the zoom level to fit your entire journey in view. |
| Zoom out | Decrease the zoom level. |
| Zoom in | Increase the zoom level. |

### Preview content in the canvas {#content-preview}

Review what every channel activity will send without opening each one individually. Content preview renders each activity's content right on the canvas, so you can check an entire cross-channel journey at a glance instead of clicking into activities one by one.

In the canvas toolbar, click the **[!UICONTROL Expand all]** (eye) icon. Every channel activity expands inline to show a thumbnail of its content.

![Preview channel content directly in the journey canvas](assets/journey-canvas-content-preview.png)

To see an activity more closely, click its thumbnail. The content opens in a centered preview where you can switch between treatments and variants when the activity uses personalization.

![Preview of an email activity's content in a centered frame](assets/journey-canvas-content-preview-email.png)

The preview adapts to each channel. For example, mobile messages display in a device mockup.

![Preview of a mobile message activity's content in a centered frame](assets/journey-canvas-content-preview-message.png)

Content preview is available in three contexts, each showing content the way it applies at that stage:

* **When you design a journey** — Preview the content you authored for each activity as you build, so you can catch layout or content issues early, before you test.
* **During a simulation** — Preview the content rendered for the selected test user, reflecting the personalization values and the path that user follows through the journey. [Learn how to run a simulation](simulate-journey.md).
* **In test mode** — Preview the content for the journey you are testing. The content is visible, but it is not personalized for the test profile you target.

### Select multiple activities for bulk actions

You can select multiple activities at once and run a bulk action on them.

To select multiple activities, use one of these methods:

* **Shift + drag** — Hold **Shift** and drag your mouse across the activities you want to select.
* **Ctrl/Cmd + click** — Select the first activity, then hold **Ctrl** (or **Command** on Mac) and click additional activities to select them individually.
* **Toolbar** — Click the **Multiple selection** icon in the toolbar, then click each activity you want to select.

Once selected, you can perform these bulk actions:

* **Copy** — Copy all selected activities to use in the same journey or paste into another journey.
* **Delete** — Remove all selected activities at once.
* **Save as journey fragment** — Convert the selected activities into a reusable journey fragment for use in other journeys.

![Select multiple activities to run a bulk action](assets/journey-canvas-bulk.png)

### Copy and paste activities

To reuse activities or entire journey sequences:

1. Select the activities you want to copy.
1. Select **Copy** or press **Ctrl+C** (or Command+C on Mac) to copy.

      ![Copy button at the bottom of the canvas with two activities selected](assets/journey-canvas-copy.png)

1. Navigate to the destination, either the same journey or a different journey in your sandbox.
1. Click the plus **(+)** icon and select **[!UICONTROL Paste]** from the dropdown.

    ![Paste 2 activities option in the plus icon dropdown on the journey canvas](assets/journey-canvas-paste.png)

You can paste activities in the same order they were copied, and they will maintain their configuration. For more detailed information on copy/paste constraints and best practices, see [Copy and paste activities](#copy-paste).

To copy a single activity, select it then click the **[!UICONTROL Copy]** icon in the activity configuration pane on the right, or press **Ctrl+C** (or Command+C on Mac) to copy.

![Copy button at the top of the Email activity configuration pane](assets/journey-canvas-copy-single.png)

To paste it, click the plus **(+)** icon and select **[!UICONTROL Paste]** from the dropdown.


### Join and detach branches

You can detach a branch to disconnect it from the rest of your journey without deleting it, and join it back later to reconnect it at a different point.

To detach a branch, use one of these methods:

* Click directly on the edge leading into the activity you want to detach, then select **[!UICONTROL Detach edge]**.

  ![Detach an edge by clicking on it](assets/journey-canvas-detach.png)

* Click the plus **(+)** icon on that edge and select **[!UICONTROL Detach edge]**.

  ![Detach an edge from the plus icon menu](assets/journey-canvas-detach2.png)

Either method reconnects the edge to a new **[!UICONTROL End]** activity, capping the chain above the detach point. The detached activity, along with anything downstream of it, is not deleted. It becomes its own disconnected branch on the canvas that you can reuse later.

  ![Detached branch on the canvas](assets/journey-canvas-detached-branch.png)

>[!NOTE]
>
>**[!UICONTROL Detach edge]** only appears where detaching makes sense. For example, it is not available on an edge whose target is an **[!UICONTROL End]** activity shared by more than one branch.

To join branches, click the plus **(+)** icon on the edge where you want the connection to continue, then open the **[!UICONTROL Join]** section in the dropdown. From there:

* Select a branch from the **[!UICONTROL Disconnected]** list (branches not yet connected anywhere in the journey) or the **[!UICONTROL Branches]** list (branches already used elsewhere in the journey). Use the search field if you have a large number of activities.
* Choose **[!UICONTROL Select from canvas]** to highlight every eligible activity on the canvas, then click the one you want to connect to.

![Join a branch by selecting it from the canvas](assets/journey-canvas-join.png)

## How-to video {#video}

Learn how to use the new journey canvas experience.

>[!VIDEO](https://video.tv.adobe.com/v/3496193)

## Start your journey {#start-your-journey}

When you design your journey, the first question you want to ask is how profiles will enter the journey. 

There are two possibilities:

1. **Start with an event**: when a journey is set to listen to events, individuals enter the journey **unitarily** in real-time. Messages included in your journey are sent to the person currently flowing into the journey. [Learn more about events](../event/about-events.md)
1. **Start with a Read Audience**: you can set your journey to listen to [!DNL Adobe Experience Platform] audiences. In this case, all individuals belonging to the specified audience enter the journey. Messages included in your journey are sent to the individuals belonging to the audience. Learn more about [read audience](read-audience.md). For more information on how to generate and target audiences in Journey Optimizer, refer to [this section](../audience/about-audiences.md).

## Define the next steps{#define-next-steps}

After your first event or Read Audience, you can combine the different activities to build your multi-step cross-channel scenarios. Choose, from the palette, the steps you need.

### Events{#jo-event}

Events are what trigger a personalized journey, such as an online purchase. Once someone enters a journey, they move through as an individual, and no two individuals are moving along at the same rate or along the same path.

When you start your journey with an event, the journey is triggered when the event is received. Each person in the journey then follows, individually, the next steps defined in your journey. 

You can add **several events** in your journey, as long as they use the same namespace. Events are configured beforehand. [Learn more about journey events](about-journey-activities.md#event-activities)

You can also add a **Reaction** event after a message to react to tracking data related to the message. This allows you, for example, to send another message if the individual opened the previous message or clicked inside it. [Learn more about reaction events](reaction-events.md).

Use the **Audience Qualification** event activity to make individuals enter or move forward in a journey based on [!DNL Adobe Experience Platform] audience entrances and exits. You can make all new silver customers enter a journey and send personalized messages. Learn more in this [section](audience-qualification-events.md).

### Orchestration{#jo-orch}

Orchestration activities are different conditions that help determine the next step in the journey.

From the orchestration activities, use the **Read Audience** activity to set your journey to listen to an [!DNL Adobe Experience Platform] audience. [Learn more about the Read Audience activity](read-audience.md).

Use **Journey Fragments** to insert reusable sets of pre-built journey nodes directly into the canvas. Fragments help teams stay consistent and move faster by avoiding rebuilding the same logic — such as eligibility checks, channel routing, or welcome sequences — from scratch. [Learn more about Journey Fragments](journey-fragments.md).

The other activities allow you to add conditions to your journey to define several paths, set a waiting time before executing the next activity, or end your journey. [Learn more about orchestration activities](about-journey-activities.md#orchestration-activities).

### Actions{#jo-actions}

Actions are what you want to happen as a result of some kind of trigger, like sending a message. It is the piece of journey that the customer experiences. This could be an email, mobile or Push message, or a third-party action, such as a Slack message.

The channel action activities allow you to include a message designed in [!DNL Journey Optimizer]. [Learn more about the channel action activities](journey-action.md)

From the action activities, use custom actions to send messages with third-party systems. [Learn more about custom actions](about-journey-activities.md#action-activities).

## Add alternative paths {#paths}

You can define a fallback action in case of an error or timeout for the following journey activities: **[!UICONTROL Condition]** and **[!UICONTROL Action]**.

To add a fallback action for an activity, select the **[!UICONTROL Add an alternative path in case of a timeout or an error]** box in the activity properties: another path is added after the activity. The timeout duration is defined by Admin users in the [journey properties](../building-journeys/journey-properties.md). For example, if an email takes too long to be sent or is in error, you can decide to send a push notification.

![Add an alternative path in case of a timeout or error option](assets/journey42.png)

Various activities (event, action, wait) allow you to add several paths after them. To do this, place your cursor on the activity and click the "+" symbol. Only event and wait activities can be set in parallel. If several events are set in parallel, the chosen path will be the one of the first event happening. 

When listening to an event, we recommend that you do not wait for the event indefinitely. It is not mandatory, just a best practice. If you want to listen to one or several events only during a certain time, you will place one or several events and a wait activity in parallel. See [this section](../building-journeys/general-events.md#events-specific-time).

To delete the path, place your cursor on it and click the **[!UICONTROL Delete path]** icon.

 ![Delete path icon to remove an alternative path](assets/journey42ter.png)

In the canvas, when two activities are disconnected, a warning is displayed. Place your cursor on the warning icon to display the error message. To fix the issue, simply move the disconnected activity and connect it to the previous activity.

 ![Warning icon showing disconnected activities in canvas](assets/canvas-disconnected.png)

>[!NOTE]
>
>If you are using the new canvas experience, see [Join and detach branches](#join-and-detach-branches) instead.

## Copy and paste activities {#copy-paste}

You can copy one or several activities of a journey and paste them either in the same journey or a different one. This allows you to save time if you want to reuse numerous activities that have been already configured in a previous journey. 

**Important notes**

* You can copy/paste across different tabs and browsers. You can only copy/paste activities within the same instance. 
* You cannot copy/paste an event if the destination journey has an event that uses a different namespace.
* Pasted activities may reference data that do not exist in the destination journey, for example if you copy/paste across different sandboxes. Always check for errors and make the required adjustments. 
* Be aware that you cannot undo an action. To delete pasted activities, you will need to select and delete them. Therefore, make sure you only select the activities you need before copying them.
* You can copy activities from any journey, even ones that are in read-only.
* You can select any activity, even ones that are not linked. Linked activities will stay linked after being pasted.

Here are the steps to copy/paste activities:

>[!NOTE]
>
>If you are using the new canvas experience, see [Copy and paste activities](#copy-and-paste-activities) instead.

1. Open a journey.
1. Select the activities you want to copy by moving your mouse while clicking. You can also click on each activity while pressing the **Ctrl/Command** key. Use **Ctrl/Command + A** if you want to select all activities.
    ![Selecting multiple activities in journey for copying](assets/copy-paste1.png)
1. Press **Ctrl/Command + C**. 
    If you want to only copy one activity, you can click on it and use the **Copy** icon in the top left of the activity configuration pane.
    ![Copy icon in activity configuration pane](assets/copy-paste2.png)
1. In any journey, press **Ctrl/Command + V** to paste the activities without linking them to an existing node. Pasted activities are placed in the same order. After being pasted, activities stay selected so you can easily move them. You can also place the cursor on an empty placeholder and hit **Ctrl/Command + V**. Pasted activities will be linked to the node. 
    ![Pasted activities in journey canvas ready to be connected](assets/copy-paste3.png)

{{$include /help/_includes/do-not-localize/building-journeys/ai-augmented-using-the-journey-designer.md}}
