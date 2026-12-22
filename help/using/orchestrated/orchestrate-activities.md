---
solution: Journey Optimizer
product: journey optimizer
title: Create Orchestrated campaigns with Adobe Journey Optimizer
description: Learn how to build Orchestrated campaigns with Adobe Journey Optimizer
exl-id: d1d64125-cf00-49c2-a71d-1494ede16f61
version: Campaign Orchestration
TQID: https://experienceleague.adobe.com/tQGWupMvnX9-uFruIQg1dMuXd9PZNxPDYg6RlGdK3hA
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: b3538224-471e-4c63-a444-9b19d89ae29c
    internal-label: Activities
  - id: b423a773-0a58-4a77-b65d-3dd4ae6ef841
    internal-label: Campaign Orchestration
subfeature_v2:
  - id: b5e335a9-0e5f-4dda-8845-c4ac5dca2be4
    internal-label: Orchestration activities
---
# Orchestrate campaign activities {#orchestrate}

>[!BEGINSHADEBOX]

**On this page:** Learn how to build an Orchestrated campaign by adding, configuring, and connecting activities on the visual canvas.

>[!ENDSHADEBOX]

Once that you have [created an Orchestrated campaign](gs-campaign-creation.md), you can start orchestrating the differents tasks it will perform. To do this, a visual canvas is provided, allowing you to construct an Orchestrated campaign canvas. Within this canvas, you can add various activities and connect them in a sequential order.

## Add activities {#add}

At this stage of the configuration, the Orchestrated campaign canvas is displayed with a start icon, representing the beginning of your Orchestrated campaign. To add your first activity, click the **+** button connected to the start icon.

A list of activities that can be added to the Orchestrated campaign canvas appears. The available activities depend on your position within the Orchestrated campaign canvas. For example, when adding your first activity, you can start your Orchestrated campaign by defining an audience (for example, with **Build audience**, **Read audience**, or **Load file**), splitting the Orchestrated campaign path, or setting a **Wait** activity to delay the Orchestrated campaign execution. On the other hand, after a **Build audience** activity, you can refine your target with targeting activities, send a delivery to your audience with channel activities, or organize the Orchestrated campaign process with flow control activities.

![Activities menus at the start of the canvas and after a Build audience activity](assets/orchestrated-start.png){zoomable="yes"}

Once an activity has been added to the canvas, a right pane appears, allowing you to configure it with specific settings. Detailed information on how to configure each activity is available in [this section](activities/about-activities.md).

![Build audience activity selected with its configuration pane open on the right](assets/orchestrated-configure-activities.png){zoomable="yes"}

Repeat this process to add as many activities as desired depending on the tasks that you want your Orchestrated campaign to perform. Note that you can also insert a new activity between two activities. To do this, click the **+** button on the transition between the activities, select the desired activity and configure it in the right pane.

You have the option to customize the name of the transitions between each activity. To do this, select the transition and change its label in the right pane.

![Transition pane to change the label of the selected transition](assets/canvas-transition.png)

### The canvas toolbar {#toolbar}

The canvas toolbar provides options to easily manipulate the activities and navigate in the canvas:

![Canvas toolbar at the top right of the Orchestrated campaign canvas](assets/orchestrated-toolbar.png)

![Multiple selection mode icon](assets/do-not-localize/canvas-multiple.svg) Select multiple activities to delete them all at once or copy and paste them. [Learn how to copy-paste activities](#copy)

![Rotate icon](assets/do-not-localize/canvas-rotate.svg) Switch the canvas vertically.

![Fit to screen icon](assets/do-not-localize/canvas-fit.svg) Adapt the canvas zoom level to your screen.

![Zoom out icon](assets/do-not-localize/canvas-zoomout.svg) ![Zoom in  icon](assets/do-not-localize/canvas-zoomin.svg) Zoom out or in the canvas.

![Campaign settings icon](assets/do-not-localize/canvas-map.svg) Opens a snapshot of the canvas showing you are located.

### Manage activities {#manage}

When adding activities, action buttons are available in the properties pane, allowing you to perform multiple operations.

![Action buttons in the properties pane of the Build audience activity](assets/activity-action.png)

![Delete icon](assets/do-not-localize/activity-delete.svg) Delete the activity from the canvas.

![Disable icon](assets/do-not-localize/activity-disable.svg) ![Enable icon](assets/do-not-localize/activity-enable.svg) Disable/Enable the activity. When the Orchestrated campaign is executed, disabled activities and the following activities on the same path are not executed and the Orchestrated campaign is stopped.

>[!NOTE]
>
>A disabled activity produces no data, so you can't start or publish the campaign if an enabled activity needs this data, even with other activities in between. To stop the campaign at an activity, pause the activity instead.

![Pause icon](assets/do-not-localize/activity-pause.svg) ![Resume icon](assets/do-not-localize/activity-resume.svg) Pause/Resume the activity. When the Orchestrated campaign is executed, it pauses at the paused activity. The corresponding task as well as all those that follow it in the same path are not executed.

You can use any activity in the canvas as a breaking point to pause the campaign execution. This means the campaign will run only until this activity, then pause execution. While pausing the execution, the segmentation engine keeps temporary data available for you to preview. You can select the inbound transition just before the paused activity to view the transpported data. Learn more on this section: [Visual flow monitoring](../orchestrated/start-monitor-campaigns.md#flow)

![Copy icon](assets/do-not-localize/activity-copy.svg) Copy the activity. [Learn how to copy-paste activities](#copy)

![Logs and tasks icon](assets/do-not-localize/activity-logs.svg) Access the activity's logs and tasks.

Several **Targeting** activities, such as **Combine** or **Deduplication**, allow you to process the remaining population and include it into an additional outbound transition. For example, if you are using a **Split** activity, the complement consists of the population that did not match any of the previously defined subsets. To use this capability, activate the **[!UICONTROL Generate complement]** option. 

### Copy-paste activities {#copy}

You can copy activities and paste them in any Orchestrated campaign canvas. The destination campaign can be in a different browser tab. 

* To copy one activity, click the ![Copy icon](assets/do-not-localize/activity-copy.svg) button in the activity properties pane.
* To copy multiple activities, click the ![Multiple selection mode icon](assets/do-not-localize/canvas-multiple.svg) icon in the canvas toolbar.

|Copy one activity|Copy multiple activities|
|  ---  |  ---  |
|![Copy button in the activity properties pane](assets/orchestrated-copy-1.png){width="200" align="center" zoomable="yes"}|![Multiple selection mode button in the canvas toolbar with two activities selected](assets/orchestrated-copy-2.png){width="200" align="center" zoomable="yes"}|

To paste the activities, click the **+** button on a transition and select "Paste x activity". 

![Paste 2 activities option in the activities menu of a transition](assets/orchestrated-copy-3.png){zoomable="yes"}{width="50%"}

## Canvas example {#example}

Here is an Orchestrated campaign example designed to send an email to all customers that have made a purchase of at least 100$, while excluding all customers that have less than 50 loyalty points.

![Orchestrated campaign canvas with a Fork, audience queries, Union, Exclusion and Email](assets/canvas-example-diagram.png){zoomable="yes"}

To achieve this, activities below have been added:

* A **[!UICONTROL Fork]** activity divides the Orchestrated campaign into three paths.
* **[!UICONTROL Build audience]** activities target the three sets of customers:

    * Customers with an email,
    * Customers who have made a purchase of at least 100$,
    * Customers who have less than 50 loyal points.

* A **[!UICONTROL Combine]** activity groups together customers with an email and those who've made a purchase of at least 100$,
* A **[!UICONTROL Combine]** activity excludes customers with less than 50 loyalty points,
* An **[!UICONTROL Email delivery]** activity sends an email to the resulting customers. 

When you reach the end of a branch, you can add an **[!UICONTROL End]** activity to mark completion on the canvas. You can also configure that **[!UICONTROL End]** activity to send a signal to another Orchestrated campaign that is set to **[!UICONTROL Triggered by a signal]**, and pass parameters in the payload. [Learn more](trigger-orchestrated-campaign.md#signal-end).

>[!BEGINSHADEBOX]

![Coworker icon](../start/assets/coworker-icon.png){width="20"} **Ask Coworker** - If you have access to Coworker, you can also view the activity graph of a campaign with the **Orchestrated Campaign Workflow** skill.

Try this prompt: *Draw the graph for the Onboarding orchestrated campaign.*

[Explore Coworker skills for campaigns](../campaigns/campaigns-coworker-skills.md#orchestrated-campaign-workflow)

>[!ENDSHADEBOX]

## Next steps {#next}

After you add channel activities to the canvas, [learn how to add personalization](add-personalization.md) in email, mobile, and other messages.

When the canvas is ready, execute the Orchestrated campaign and track the progress of its tasks. [Learn how to start an Orchestrated campaign and monitor its execution](start-monitor-campaigns.md)

{{$include /help/_includes/do-not-localize/orchestrated/ai-augmented-orchestrate-activities.md}}
