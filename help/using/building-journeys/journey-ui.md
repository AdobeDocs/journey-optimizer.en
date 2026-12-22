---
solution: Journey Optimizer
product: journey optimizer
title: Browse and filter your journeys
description: Browse and filter your journeys in [!DNL Adobe Journey Optimizer]
feature: Journeys, Get Started
topic: Content Management
role: User
level: Intermediate
keywords: journey, first, start, quick-start, audience, event, action
exl-id: 770bdbf2-560d-4127-bdb9-1f82495a566f
version: Journey Orchestration
feature_v2:
  - id: baecb07f-ce89-4ebb-9cd9-0f7c053f944f
    internal-label: Journey management
subfeature_v2: []
---
# Browse & filter your journeys {#browse-journeys}

>[!BEGINSHADEBOX]

**On this page:** Learn how to browse, search, and filter your journeys using the journey dashboard and list in Adobe Journey Optimizer.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_journey_view"
>title="Browse journeys"
>abstract="Use the Journeys workspace to browse, search, and filter journeys. Use the unified Calendar menu to view schedules across journeys and campaigns."

## Journey dashboard {#dashboard-jo}

In the JOURNEY MANAGEMENT menu section, click **[!UICONTROL Journeys]**. Four dedicated tabs are available: **[!UICONTROL Overview]** (dashboard), **[!UICONTROL Browse]** (list of journeys), **[!UICONTROL Calendar]** (journey schedules), and **[!UICONTROL Journey fragments]** (reusable sets of activities, see [Journey Fragments](journey-fragments.md)).

### Journeys overview

The **[!UICONTROL Overview]** tab displays a dashboard with key metrics related to your journeys.

![Journey dashboard highlighting the Overview tab](assets/journeys-dashboard.png)  

* **Profiles processed**: total number of profiles processed over the last 24 hours
* **Live journeys**: total number of live journeys with traffic over the last 24 hours. Live journeys include **Unitary journeys** (event-based) and **Batch journeys** (read audience).
* **Error rate**: ratio of all profiles in error compared with the total number of profiles who entered over the last 24 hours. 
* **Discard rate**: ratio of all profiles discarded compared with the total number of profiles who entered over the last 24 hours. A discarded profile represents someone who is not eligible to enter the journey, for example, because of an incorrect namespace or reentrance rules.

>[!NOTE]
>
>This dashboard takes into account the journeys with traffic over the last 24 hours. Only the journeys you have access to are displayed. Metrics are refreshed every 30 minutes and only when new data is available. 

### Journeys list

The **[!UICONTROL Browse]** tab shows the list of existing journeys. You can search for journeys, use filters, and perform basic actions on each element. For example, you can duplicate or delete an item. 

![journey dashboard highlighting the Browse tab](assets/journeys-browse.png)  
 
In the journey list, all journey versions are displayed with the version number. When you search for a journey, newest versions appear at the top of the list the first time the application opens. Then, you can define the sorting you want and the application will keep it as a user preference. The journey's version is also displayed at the top of the journey edition interface, above the canvas. Learn more about [journey version management](publish-journey.md#journey-versions).

### Calendar

Journey schedules are shown in the unified **[!UICONTROL Calendar]** menu with campaign schedules. [Learn how to use the Calendar](../start/calendar.md).

### Folders view {#journeys-folders}

Open the journeys folder view with the **[!UICONTROL Show folders]** icon on the journey list. [Learn how to work with folders](../start/search-filter-categorize.md#organize-folders)

![Folders view of the Journeys list with the folder tree](assets/folders-view-journeys.png)

>[!AVAILABILITY]
>
>Folders for journeys and campaigns are in limited availability. For current release status, see the [Journey Optimizer release cycle](../rn/releases.md).

## Filter your journeys {#journey-filter}

In the list of journeys, use various filters to refine the list of journeys.

![Screen showing a sample of journey filtering with two types of journeys selected](assets/filter-journeys.png)

You can filter journeys according to their [status](#journey-statuses), [type](#journey-types), [version](publish-journey.md#journey-versions), and assigned [tags](../start/search-filter-categorize.md#tags) from the **[!UICONTROL Status and version filters]**.

Use the **[!UICONTROL Creation filters]** to filter journeys according to their creation date or the user who created them.

Display journeys that use a specific event, field group or action from the **[!UICONTROL Activity filters]** and **[!UICONTROL Data filters]**. 

Use the **[!UICONTROL Publication filters]** to select a publication date or a user. You can choose, for example, to display the latest versions of live journeys that were published yesterday.

To filter journeys based on a specific date range, select **[!UICONTROL Custom]** from the **[!UICONTROL Published]** drop-down list.

Additionally, in the Event, Data source and Action configuration panes, the **[!UICONTROL Used in]** field displays the number of journeys that use that particular event, field group or action. You can click the **[!UICONTROL View journeys]** button to display the list of corresponding journeys.

![Used in field showing number of journeys using an event or action](assets/journey3bis.png)

>[!BEGINSHADEBOX]

![Coworker icon](../start/assets/coworker-icon.png){width="20"} **Ask Coworker** - If you have access to Coworker, you can also list your journeys by status.

Try this prompt: *How many live journeys do I have?*

[Explore Coworker skills for journeys](journeys-coworker-skills.md#journey-analyze)

>[!ENDSHADEBOX]

## Journey types {#journey-types}

The type of a journey depends on the activities used in that journey. It can be: 

* **[!UICONTROL Unitary event]** - Unitary events journeys are linked to a specific profile. Events relate to the behavior of a person or something happening linked to a person (for example, a person reached 10,000 loyalty points). [Learn more](../event/about-events.md).
* **[!UICONTROL Business event]**. Business events journey start with a non-profile-related event. The event configuration is performed by a technical user and cannot be edited. [Learn more](../event/about-events.md).
* **[!UICONTROL Audience Qualification]** - Audience Qualification journeys listen to the entrances and exits of profiles in [!DNL Adobe Experience Platform] audiences in order to make individuals enter or move forward in a journey. [Learn more](audience-qualification-events.md).
* **[!UICONTROL Read audience]** - In Read audience journeys, all individuals in the audience enter the journey and receive the messages included in your journey.  [Learn more](read-audience.md).


Learn more about journey types and associated entry management on [this page](entry-management.md).

## Journey statuses {#journey-statuses}

The journey status depends on its lifecycle. It can be: 

* **Draft**: the journey is in its first stage. It has not been published yet.
* **Draft (Test)**: the test mode has been activated using the **Test mode** button. [Learn more](../building-journeys/testing-the-journey.md)
* **Finished**: the journey automatically switches to this status based on the journey type and configuration. Profiles already in the journey finish the journey normally. New profiles can no longer enter the journey. [Learn when journeys are considered finished](end-journey.md#journey-finished-definition).
* **Live**: the journey has been published using the **Publish** button. [Learn more](../building-journeys/publish-journey.md)
* **Paused**: the live journey has been paused, using the **Pause** button. [Learn more](../building-journeys/journey-pause.md)
* **Stopped**: the journey has been switched off using the **Stop** button. All individuals instantly exit the journey. [Learn more](../building-journeys/end-journey.md#stop-journey)
* **Closed**: the journey has been closed using the **Close to new entrances** button. The journey stops letting new individuals enter the journey. Persons already in the journey can finish the journey normally. [Learn more](../building-journeys/end-journey.md)

Any configured [start and end dates](journey-properties.md#dates) are surfaced in the journey header, next to the status badge. This gives you an at-a-glance view of the journey schedule without opening the properties panel.

>[!NOTE]
>
>* The Journey authoring lifecycle also includes a set of intermediate statuses that are not available for filtering: **Publishing** (between "Draft" and "Live"), **Activating test mode** or **Deactivating test mode** (between **Draft** and **Draft (test)**), **Stopping** (between **Live** and **Stopped**), **Resuming** (between **Paused** and **Live**), **Pausing** (between **Live** and **Paused**) When a journey is in an intermediate state, it is read-only.
>
>* If you need to modify to a **Live** journey, [create a new version](#journey-versions) of your journey. You can also pause your live journeys, perform all changes needed, and resume them again at any time. [Learn more about pausing journeys](../building-journeys/journey-pause.md)


## Duplicate a journey {#duplicate-a-journey}

You can duplicate an existing journey from the **Browse** tab. All objects and settings are duplicated to the journey copy.

To perform this, follow the steps below:

1. Navigate to the journey you want to copy, click the **More actions** icon (the three dots next to the journey name).
1. Select **Duplicate**.

    ![Duplicate a journey](assets/duplicate-jo.png)

1. Enter the name of the journey and confirm. You can also change the name in the journey properties screen. By default, the name is set as follows: `[JOURNEY-NAME]_copy`

    ![Journey name input field for duplicated journey](assets/duplicate-jo2.png)

1. The new journey is created and available in the journey list.


## Bulk operations {#bulk-operations}

From the list of your journeys, you can select multiple items at once using the checkboxes and apply operations to all of them from a bulk action bar that appears at the bottom of the screen.

![Bulk action bar with multiple journeys selected](assets/bulk-actions-journeys.png)

The following operations are available:

* **[!UICONTROL Add to package]** - Export selected journeys to another sandbox. [Learn how to export objects →](../configuration/copy-objects-to-sandbox.md)
* **[!UICONTROL Move to folder]** - Move selected journeys into a folder. [Learn how to work with folders →](#journeys-folders)
* **[!UICONTROL Edit tags]** - Edit the tags assigned to selected journeys. [Learn how to use tags →](../start/search-filter-categorize.md#add-tags)
* **[!UICONTROL Manage access]** - Apply access labels to selected journeys. [Learn more about object-level access control →](../administration/object-based-access.md)
* **[!UICONTROL Delete]** - Permanently delete selected journeys.
* **[!UICONTROL Pause]** - Pause selected **Live** journeys (_bulk pause_). Only available when **Live** journeys are selected.
* **[!UICONTROL Resume]** - Resume selected **Paused** journeys (_bulk resume_). Only available when **Paused** journeys are selected.

![Bulk pause two live journeys from the bottom bar](assets/bulk-pause-journeys.png)

[Learn more about Pause/Resume journeys](journey-pause.md). [Learn more about the other bulk actions →](../start/search-filter-categorize.md#bulk-actions)

>[!NOTE]
>
>You can pause/resume up to 10 journeys per operation.

{{$include /help/_includes/do-not-localize/building-journeys/ai-augmented-journey-ui.md}}

