---
solution: Journey Optimizer
product: journey optimizer
title: Manage landing page
description: Learn how to access and manage landing pages in Journey Optimizer
feature: Landing Pages
topic: Content Management
role: User
level: Beginner
keywords: landing, landing page
exl-id: cc4cfd17-4d85-4dcd-8dd9-23cc2cd898be
TQID: https://experienceleague.adobe.com/yt1e5AQJiiEbpyez0g9KGgkXqWfltf599AkijFL5Y38
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
subfeature_v2:
  - id: b19d9237-76be-466d-a869-aacf2d72205f
    internal-label: Landing pages
  - id: fb9a80eb-bebc-492f-a0e9-584595621ebb
    internal-label: Publish
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
---
# Manage your landing pages {#manage-lp}

>[!BEGINSHADEBOX]

**On this page:** Learn how to find, filter, and organize your existing landing pages into folders and tags so your work stays structured as your projects grow.

>[!ENDSHADEBOX]

## Access landing pages {#access-landing-pages}

To access the landing page list, select **[!UICONTROL Content Management]** > **[!UICONTROL Landing pages]** from the left menu.

![All Landing Pages list with the Content Management menu expanded and highlighted, and the Landing pages entry selected in the left menu.](assets/lp_access-list.png)

All the existing landing pages are displayed.

The pane on the left allows you to organize landing pages into folders. By default, all items are displayed. When selecting a folder, only the landing pages and folders included in the selected folder are displayed. [Learn more](#folders)

![Landing pages list with a folder selected and the folder pane on the left highlighted, showing the All Landing Pages entry and the Root folder tree with its subfolders.](assets/lp-access-list-folders.png)

To find a specific item, start typing a name in the search field. When a [folder](#folders) is selected, the search applies to all landing pages or folders in the first level of hierarchy of that folder<!--(not nested items)-->.

You can filter landing pages based on their status, modification date, or tags.

![Landing pages list with the filters panel highlighted, showing the Status checkboxes, a Last modified between date range and a Tags field.](assets/lp_access-list-filter.png)

From this list, you can click the three dots next to a landing page and select the desired action:

* For [published](create-lp.md#publish-landing-page) landing pages, access the [landing page report](../reports/lp-report-global-cja.md) and [last 24 hours live report](../reports/lp-report-live.md).

* **Delete** and **Unpublish** a landing page. You cannot delete a [published](create-lp.md#publish-landing-page) landing page. To delete it, you must first unpublish it.

    >[!CAUTION]
    >
    >If you unpublish a landing page which is referenced in a message, the link to the landing page will be broken and users will get an error page if they try to access it.

    A message or a landing page can link only to a landing page that exists, is published, and has not expired.

* **Duplicate** any landing page.

* Edit a landing page's associated [tags](../start/search-filter-categorize.md#tags).

* Move the landing page to a folder. [Learn more](#folders)

![Landing pages list with the three dots menu open on a published landing page, listing Report, View last 24hrs report, Delete, Duplicate, Unpublish, Edit tags and Move to folder.](assets/lp_access-list-actions.png)

## Use folders to manage landing pages {#folders}

>[!CONTEXTUALHELP]
>id="ajo_lp_folders"
>title="Organize your landing pages into folders"
>abstract="Use folders to categorize and manage your landing pages according to your organization needs."

To easily navigate your landing pages, you can use folders to organize them more effectively into a structured hierarchy. This enables you to categorize and manage the items according to your organization needs.

1. Click the **[!UICONTROL All Landing Pages]** button to display all the items previously created without the folder grouping.

    ![All Landing Pages view with the folder pane on the left highlighted, showing the Hide folders button, the All Landing Pages entry and the collapsed Root folder.](assets/lp-folders.png)

1. Click the **[!UICONTROL Root]** folder to display all the folders created.

    >[!NOTE]
    >
    >If you have not created folders yet, all the landing pages are displayed.

1. Click any folder inside the **[!UICONTROL Root]** folder to display its content.

1. Upon clicking the **[!UICONTROL Root]** folder or any other folder, the **[!DNL Create folder]** button displays. Select it.

    ![Root folder view with the expanded folder tree in the left pane and the Create folder button at the top right both highlighted.](assets/lp-create-folder.png)

1. Type a name for the new folder and click **[!UICONTROL Save]**. The new folder displays inside the **[!UICONTROL Root]** folder, or inside the folder currently selected.

1. You can click the **[!UICONTROL More actions]** button to rename or delete the folder.

    ![Root folder view with the three dots menu open on a newly created folder, showing Rename folder, Move folder and Delete folder, and the folder name highlighted.](assets/lp-folder-more-actions.png)

1. Using the **[!UICONTROL More actions]** button, you can also move landing pages to another existing folder.

1. Now you can navigate to the folder that you just created. Each new landing page you [create](create-lp.md#create-landing-page) from here is saved into the current folder.

    ![Empty folder view reading This folder is empty, with the new folder highlighted in the folder tree and the Create landing page button highlighted.](assets/lp-folder-create.png)

{{$include /help/_includes/do-not-localize/landing-pages/ai-augmented-manage-lp.md}}
