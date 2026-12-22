---
solution: Journey Optimizer
product: journey optimizer
title: Search, filter, organize
description: Learn more about Journey Optimizer User Interface
feature: Overview, Get Started
topic: Content Management
role: User
level: Intermediate
exl-id: 6151aea2-6a34-4000-ba48-161efe4d94d7
TQID: 'https://experienceleague.adobe.com/ViOHdq6ypY2xbYrPrEsYKF4-5CyQV9izbtzhGGOzsF0'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: c0d6de2b-37ee-41f0-b9fa-6ffe628e8c5e
    internal-label: Search, filter and organize
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
subfeature_v2:
  - id: fdac7813-bd56-47ae-9f6d-fa94ad1c5dee
    internal-label: Overview
  - id: e30b0a1a-b594-47b8-af94-1e3a2be6df11
    internal-label: Get started
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
  - id: eddd9b14-83bd-4ff4-9072-54a4a484abb7
    internal-label: Administration
---
# Search, filter, organize {#search-filter-organize}

>[!BEGINSHADEBOX]

**On this page:** Quickly locate and organize journeys, campaigns, and assets with universal search, list filters, and tags so you can stay productive as your Journey Optimizer projects grow.

>[!ENDSHADEBOX]

As your Adobe Journey Optimizer projects grow, finding and organizing content becomes essential for efficient work. This page shows you how to quickly locate journeys, campaigns, and assets using universal search; filter lists to focus on specific items; and organize your work with tags, folders, and categories. These tools help you navigate large volumes of content, maintain consistency across teams, and streamline your daily workflows.

## Search {#unified-search}

From the Adobe Journey Optimizer interface, use the unified [!DNL Adobe CX Enterprise] search capability on the center of the top bar to find assets, journeys, datasets, and more across your sandboxes. 

Start entering content to display top results. Help articles about the entered keywords also show up in the results.

![Unified search dropdown with quick access links and top results for a keyword](assets/unified-search.png)

Press **Enter** to access all results and filter by business object.

![Experience Cloud search results page with filters by business object type](assets/search-and-filter.png)

## Filter lists {#filter-lists}

In most of the lists, use the search bar to find specific items, and define filtering criteria. You can also sort any list by clicking a column header. In the Campaigns folders view, sorting by **[!UICONTROL Priority]** and **[!UICONTROL Channel configuration]** is also supported.

Filters can be accessed by clicking on the filter icon on the top left of a list. The filter menu allows you to filter the displayed elements according to different criteria: you can choose to display only elements of a certain type or status, the ones you created, or the ones modified in the last 30 days. Options differ depending on the context.

Additionally, you can use Unified tags to filter a list depending on the tags assigned to an object. For now, tags are available for journeys and campaigns. You can also [organize journeys and campaigns with folders](#organize-folders).

>[!NOTE]
>
>Note that columns displayed can be personalized using the configuration button on the top right of the lists. Personalization is saved for each user.

In the lists, you can perform basic actions on each element. For example, you can duplicate or delete an item.

![More actions menu opened for a journey in the Journeys list](assets/journey4.png)

## Organize journeys and campaigns with folders {#organize-folders}

Folders complement tags and list filters by grouping journeys and campaigns in the interface.

>[!AVAILABILITY]
>
>Folders for journeys and campaigns are in limited availability. For current release status, see the [Journey Optimizer release cycle](../rn/releases.md).
>
>For campaigns, folders are available for Action and API-triggered campaigns only (not for Orchestrated campaigns).

### Access and manage folders

To access folders, access the campaigns or journeys inventory and select the **[!UICONTROL Show folders]** icon. For journeys, you can also access folders from the **[!UICONTROL Folders view]** tab.

![Show folders icon above the Campaigns list on the Action tab](../campaigns/assets/folders-view-campaigns.png)

When a folder is selected, the list is filtered to that folder. To return to the full inventory list, select **[!UICONTROL All journeys]** or **[!UICONTROL All campaigns]**.

![All Campaigns entry in the folders pane of the Campaigns list](assets/folders-all-campaigns.png)

To create a new folder, access the folders view and select **[!UICONTROL Create folder]**. To rename, delete, or move a folder, click the ![More actions](../campaigns/assets/do-not-localize/rule-builder-icon-more.svg) button next to a folder and choose the desired operation.

### Move journeys and campaigns to a folder

To move a journey or campaign to a folder:

1. Access the journey or campaign inventory and click the ![More actions](../campaigns/assets/do-not-localize/rule-builder-icon-more.svg) button next to a journey or campaign name.
1. Select **[!UICONTROL Move to folder]**.
1. Choose an existing folder or create a new folder to move the object into it.

    ![Dialog for moving a campaign into an existing or new folder](assets/folder-move.png)
    
## Bulk actions {#bulk-actions}

In the **Campaigns**, **Fragments**, **Journeys**, and **Templates** lists, you can select multiple items at once using the checkboxes and apply operations to all of them from a bulk action bar that appears at the bottom of the screen.

The following operations are available:

* **[!UICONTROL Add to package]** - Export selected items to another sandbox. [Learn how to export objects →](../configuration/copy-objects-to-sandbox.md)
* **[!UICONTROL Move to folder]** - Move selected items into a folder.
* **[!UICONTROL Edit tags]** - Edit the tags assigned to selected items. [Learn how to use tags →](#add-tags)
* **[!UICONTROL Manage access]** - Apply access labels to selected items. [Learn more about object-level access control →](../administration/object-based-access.md)
* **[!UICONTROL Archive]** - Archive selected items. Available for Fragments and Templates.
* **[!UICONTROL Delete]** - Permanently delete selected items. Available for Campaigns and Journeys.

>[!NOTE]
>
>Journeys also support bulk **[!UICONTROL Pause]** and **[!UICONTROL Resume]**. [Learn more →](../building-journeys/journey-ui.md#bulk-operations)

![Campaigns list with 25 items selected and the bulk actions bar](assets/bulk-actions-fragments.png)

## Work with Unified tags {#tags}

>[!CONTEXTUALHELP]
>id="ajo_campaigns_tags"
>title="Tags"
>abstract="This field allows you to assign Adobe Experience Platform Unified Tags to your campaign. This allows you to easily classify them and improve search from the campaigns list."

With Adobe Experience Platform [Unified Tags](https://experienceleague.adobe.com/docs/experience-platform/administrative-tags/overview.html), you can easily classify your Journey Optimizer objects to improve search from the lists.

![Tags field in the campaign properties and tag filter in the Campaigns list](../rn/assets/do-not-localize/campaigns-tag.gif)

Adding meaningful tags to audiences in Journey Optimizer lets you later filter and search on to more easily find audiences. Tags can additionally be used to organize audiences in relevant, searchable folders, create personalized offers and experiences, and use in experience decision rules.

### Add tags to an object {#add-tags}

The **[!UICONTROL Tags]** field allows you to define tags for your object. Tags are available for the following objects:

* [Campaigns](../campaigns/create-campaign.md)
* [Decision items](../experience-decisioning/items.md)
* [Fragments](../content-management/fragments.md)
* [Journey Fragments](../building-journeys/journey-fragments.md)
* [Journeys](../building-journeys/journey-properties.md)
* [Landing pages](../landing-pages/create-lp.md)
* [Subscription lists](../landing-pages/subscription-list.md)
* [Templates](../content-management/content-templates.md)
* [Channel configurations](../configuration/channel-surfaces.md#channel-config-tags)

You can either select an existing tag, or create a new one. To do so, follow the steps below.

1. Start typing the name of the desired tag and/or select it from the list.

    ![Tags field in the Journey Properties pane for typing a tag name](assets/tags1.png)

    >[!NOTE]
    >
    > Tags are not case-sensitive.

1. If the tag you are searching for is not available, click **[!UICONTROL Create ""]** to define a new one - it is automatically added to the current object and becomes available for all other objects.

    ![Create option for a new tag in the Tags list of Journey Properties](assets/tags4.png)

1. The list of the selected or created tags is displayed below the **[!UICONTROL Tags]** field. You can define as many tags as needed.

>[!NOTE]
> 
> If you duplicate or create a new version of an object, tags are preserved.

### Filter on tags {#filter-on-tags}

Each object list displays a dedicated column so you can easily visualize your tags. 

A filter is also available to only display objects with certain tags.

![Journeys list with the Tags filter and the Tags column](assets/tags2.png)

You can add or remove tags from any type of journey or campaign (live, draft, etc.). To do this, click the ![More actions](../campaigns/assets/do-not-localize/rule-builder-icon-more.svg) button next to the object, and select **[!UICONTROL Edit tags]**. 

![Add or remove tags dialog opened from the Journeys list](assets/tags3.png)

### Manage tags {#manage-tags}

Administrators can delete tags and organize them by categories using the **[!UICONTROL Tags]** menu, under **[!UICONTROL ADMINISTRATION]**. Learn more about tags management in the [Unified Tags documentation](https://experienceleague.adobe.com/docs/experience-platform/administrative-tags/ui/managing-tags.html). 

>[!NOTE]
>
> Tags created directly from the **[!UICONTROL Tags]** field in Journey Optimizer are automatically added to the built-in "Uncategorized" category.

{{$include /help/_includes/do-not-localize/start/ai-augmented-search-filter-categorize.md}}
