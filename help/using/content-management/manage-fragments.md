---
solution: Journey Optimizer
product: journey optimizer
title: Manage fragments
description: Learn how to manage your content fragments
feature: Fragments
topic: Content Management
role: User
level: Beginner, Intermediate
exl-id: 1fc708e1-a993-4a2a-809c-c5dc08a4bae1
TQID: https://experienceleague.adobe.com/zGML5v-T-z6d-r8J8lzWBl-bCo7UX9zqH1XTlw42y-k
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
  - id: fe338112-e2ce-4876-8989-fc4d497613f1
    internal-label: Email
subfeature_v2:
  - id: c6e980f5-2d4f-494f-beef-186b9ecf1513
    internal-label: Fragments
  - id: d595a60b-bcf5-4a63-a189-66a0be755cc7
    internal-label: Templates
  - id: f8d2e9f0-69c9-40cd-890f-71336c8dfff7
    internal-label: Preview
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
---
# Manage fragments {#manage-fragments}

>[!BEGINSHADEBOX]

**On this page:** Learn how to access, organize, edit, archive, and export your content fragments, including using folders, tracking fragment statuses, and exploring where each fragment is referenced.

>[!ENDSHADEBOX]

## Access fragments {#access-fragments}

To manage your fragments, access the fragment list from the **[!UICONTROL Content Management]** > **[!UICONTROL Fragments]** left menu.

All the fragments that were created on the current sandbox - either [from the **[!UICONTROL Fragments]** menu](create-fragments.md#create-fragments), or using the [Save as fragment](save-fragments.md) option - are displayed.

The pane on the left allows you to organize fragments into folders. By default, all fragments are displayed. When selecting a folder, only the fragments and folders included in the selected folder are displayed. [Learn more](#folders)

![Fragment list with the folder pane on the left and one folder selected](assets/fragment-list-folders.png)

To find a specific item, start typing a name in the search field. When a [folder](#folders) is selected, the search applies to all fragments or folders in the first level of hierarchy of that folder<!--(not nested items)-->.

You can filter fragments on their:

* Status (Draft or Live)
* Type (visual or expression)
* Creation or modification date
* State (archived or not)
* Tags

![Filters pane open in the Fragments list](assets/fragment-list-filters.png){width="90%"}

You can also choose to show all fragments, or only the items that the current user created or modified.

From the **[!UICONTROL More actions]** button next to each fragment, you can:

* Add it to a package for export. [Learn more](#export)
* If a live fragment is being edited, open the draft version of this fragment. [Learn more](#edit-fragments)
* Duplicate the fragment.
* Use the **[!UICONTROL Explore references]** option to see the journeys, campaigns or templates where it is used. [Learn more](#explore-references)
* Archive the fragment. [Learn more](#archive-fragments)
* Edit the fragment's tags. [Learn how to work with Unified tags](../start/search-filter-categorize.md#tags)
* Move the fragment to a folder. [Learn more](#folders)

![More actions menu for a fragment in the Fragments list](assets/fragment-list-more-actions.png)

### Quick launch shortcuts {#quick-launch-fragments}

From the **[!UICONTROL More actions]** button next to each fragment, the following quick launch shortcuts are also available:

* **[!UICONTROL Edit]** — Open the fragment editor directly.
* **[!UICONTROL Open]** — Open the fragment details and preview screen.
* **[!UICONTROL Discard draft]** — Discard the current draft version and revert to the last published version. You can discard changes only on a fragment that is in **[!UICONTROL Draft]** status and has a previous version.

![Quick launch shortcuts in the More actions menu of a fragment](assets/fragment-quick-launch.png)

### Bulk actions {#bulk-actions-fragments}

You can select multiple fragments at once and apply bulk operations to all of them. Available operations include adding items to a package, moving them to a folder, editing tags, managing access, and archiving. [Learn more about bulk actions →](../start/search-filter-categorize.md#bulk-actions)

You can also sort the fragment list by clicking any column header, and resize columns by dragging the column border to fit the data you need.

## Use folders to manage fragments {#folders}

>[!CONTEXTUALHELP]
>id="ajo_fragments_folders"
>title="Organize your fragments into folders"
>abstract="Use folders to categorize and manage your fragments according to your organization needs."

To easily navigate your fragments, you can use folders to organize them more effectively into a structured hierarchy. This enables you to categorize and manage the items according to your organization needs.

![Folder pane of the Fragments list with All Fragments and Root](assets/fragment-folders.png)

1. Click the **[!UICONTROL All Fragments]** button to display all the items previously created without the folder grouping.

1. Click the **[!UICONTROL Root]** folder to display all the folders created.

    >[!NOTE]
    >
    >If you have not created folders yet, all the fragments are displayed.

1. Click any folder inside the **[!UICONTROL Root]** folder to display its content.

1. Upon clicking the **[!UICONTROL Root]** folder or any other folder, the **[!DNL Create folder]** button displays. Select it.

    ![Create folder button in the Fragments list with the Root folder selected](assets/fragment-create-folder.png)

1. Type a name for the new folder and click **[!UICONTROL Save]**. The new folder displays on top of the fragment list inside the **[!UICONTROL Root]** folder, or inside the folder currently selected.

1. You can click the **[!UICONTROL More actions]** button to rename or delete the folder.

    ![More actions menu for a folder in the Fragments list](assets/fragment-folder-more-actions.png)

1. Using the **[!UICONTROL More actions]** button, you can also move the fragment to another existing folder.

    <!--![](assets/fragment-folder-moved.png)-->

1. Now you can navigate to the folder that you just created. Each new fragment you [create](create-fragments.md) from here is saved into the current folder.

    ![Empty folder opened in the Fragments list with the Create fragment button](assets/fragment-folder-create.png)

## Fragments' statuses {#fragments-statuses}

>[!CONTEXTUALHELP]
>id="ajo_fragment_statuses"
>title="New fragments statuses"
>abstract="Since **Draft** and **Live** statuses have been introduced with Journey Optimizer June release, all fragments created before this release have the **Draft** status, even if they are used in a journey or campaign. If you make any change to these fragments, you need to publish them to make them **Live** and propagate the changes to the associated campaigns and journeys. You also need to create a new journey/campaign version and publish it. <br/>Publishing requires the **Publish Fragment** user permission."
>additional-url="https://experienceleague.adobe.com/en/docs/journey-optimizer/using/access-control/ootb-product-profiles#content-library-manager" text="Learn more about content fragments permissions"

Fragments can have multiple statuses:

* **[!UICONTROL Draft]**: The fragment is being edited and has not been approved.

* **[!UICONTROL Live]**: The fragment has been approved and is live. [Learn how to publish a fragment](../content-management/create-fragments.md#publish)

    When a live fragment is being edited, a specific icon next to its status displays. Click this icon to open the draft version of the fragment.

* **[!UICONTROL Publishing]**: The fragment has been approved and is being published.
* **[!UICONTROL Archived]**: The fragment has been archived. [Learn how to archive fragments](#archive-fragments)

>[!CAUTION]
>
>Since **Draft** and **Live** statuses have been introduced with Journey Optimizer June 2024 release, all fragments created before this release have the **Draft** status, even if they are used in a journey or campaign. If you make any change to these fragments, you need to publish them to make them **Live** and propagate the changes to the associated campaigns and journeys. You also need to create a new journey/campaign version and publish it. Publishing requires the [Publish Fragment](../administration/ootb-product-profiles.md#content-library-manager) user permission.

## Edit a fragment {#edit-fragments}

>[!CONTEXTUALHELP]
>id="ajo_fragments_update_campaigns"
>title="Fragments update in campaigns"
>abstract="This campaign won't be updated if you publish changes to the fragment. It requires a new version to be published so that fragment update functionality can be supported."

>[!CONTEXTUALHELP]
>id="ajo_fragments_update_journeys"
>title="Fragments update in journeys"
>abstract="This journey won't be updated if you publish changes to the fragment. It requires a new version to be published so that fragment update functionality can be supported."

To edit a fragment, follow the steps below.

1. Click the desired fragment from the **[!UICONTROL Fragments]** list. The fragment properties screen opens with a preview of its content.

1. You can check the list of journeys, campaigns and content templates where the fragment is currently being used. To do so, select the **[!UICONTROL Explore references]** option from the More actions button. [Learn more](#explore-references)

1. If the fragment being edited has the **[!UICONTROL Live]** status, click the **[!UICONTROL Modify]** button to create a draft version of the fragment. Click **[!UICONTROL Confirm]**.

    ![Modify button and Modify fragment confirmation dialog for a live fragment](assets/fragment-live-modify.png){width="70%"}

    >[!NOTE]
    >
    >The current version of the fragment will continue to be live, until you publish the new updated version.

1. Make the desired changes to the fragment details if needed.

1. To modify the fragment's content, click the **[!UICONTROL Edit]** button and update your content as you would do when creating a fragment from scratch. [Learn how to create a fragment](create-fragments.md#content)

    ![Edit button on the details page of a draft fragment](assets/fragment-edit.png){width="70%"}

    >[!NOTE]
    >
    >When editing a published fragment, you can remove any personalization field, but you cannot add new ones to the fragment content. If you want to add personalized attributes, you must duplicate the fragment. [Learn more](#adding-new-attributes)

1. Once your changes are ready, save them, then go back to the fragment details screen and click the **[!UICONTROL Publish]** button to make your modifications live. [Learn more](create-fragments.md#publish)

When you edit a fragment, the changes are automatically propagated to all contents using that fragment, including live journeys and campaigns - except for contents where you have broken inheritance from the original fragment.

Learn how to break inheritance in the [Add visual fragments to your emails](../email/use-visual-fragments.md#break-inheritance) and [Leverage expression fragments](../personalization/use-expression-fragments.md#break-inheritance) sections.

>[!NOTE]
>
>Fragment updates made after a [Read Audience journey](../building-journeys/read-audience.md) has started do not affect the current run. For recurring journeys, the updates apply from the next scheduled batch run. For one-time journeys, republish the journey to apply the updates.

### Add new attributes to a live fragment {#adding-new-attributes}

>[!WARNING]
>
>Adding new [personalized attributes](../personalization/personalization-build-expressions.md) to a live fragment is not supported.

Once a fragment is published, the set of personalized or contextual attributes is locked for all campaigns and journeys that reference it.

To incorporate additional attributes to a live fragment, follow the steps below.

1. Duplicate the existing fragment using the **[!UICONTROL More actions]** button.

    ![Duplicate option in the More actions menu of a fragment](assets/fragment-list-more-actions.png){width="70%"}

1. Select the duplicated fragment to open it and click the **[!UICONTROL Edit]** button.

1. [Add the new desired attributes](../personalization/personalization-build-expressions.md#add) to the duplicated fragment, such as personalization fields.

    ![Add Personalization button in the toolbar of the fragment editor](assets/fragment-add-new-attribute.png){width="70%"}

1. Save your changes and publish the new fragment. [Learn how](create-fragments.md#publish)

1. Update any campaigns or journeys to reference the updated fragment where the new attributes were added.

    * [Learn how to use visual fragments](../email/use-visual-fragments.md)
    * [Learn how to use expression fragments](../personalization/use-expression-fragments.md)

>[!BEGINSHADEBOX]

![Coworker icon](../start/assets/coworker-icon.png){width="20"} **Ask Coworker** - If you have access to Coworker, you can also list, update, and clone fragments with the **Content Management** skill.

Try this prompt: *Clone fragment abc-123 as Promo Banner - Summer (Variant B).*

[Explore Coworker skills for content management](content-management-coworker-skills.md#content-management)

>[!ENDSHADEBOX]

## Explore references {#explore-references}

You can display the list of the journeys, campaigns and content templates that are currently using a fragment. To do so, select **[!UICONTROL Explore references]** from the **[!UICONTROL More actions]** menu either in the fragment list or in the fragment properties screen.

![Explore references option in the More actions menu of the fragment properties screen](assets/fragment-explore-references.png){width="70%"}

Select a tab to toggle between journeys, campaigns, templates and fragments. You can see their status and click a name to be redirected to the corresponding item where the fragment is referenced.

![Fragment usage dialog listing the campaigns that reference a fragment](assets/fragment-usage-screen.png){width="70%"}

>[!NOTE]
>
>If the fragment is used in a journey, campaign or template that has a label preventing you from accessing it, you will see an alert message on top of the selected tab. [Learn more about Object Level Access Control (OLAC)](../administration/object-based-access.md)

## Archive fragments {#archive-fragments}

You can clean the fragment list from the items that are no longer relevant to your brand.

To do so, click the **[!UICONTROL More actions]** button next to the desired fragment and select **[!UICONTROL Archive]**. It will disappear from the fragment list, which prevents users from using it in future emails or templates.

![Archive option in the More actions menu of a fragment in the Fragments list](assets/fragment-list-archive.png){width="70%"}

>[!NOTE]
>
>If you archive a fragment that is used in a content, <!--it will remain in the email or template, but you won't be able to select it from the fragment list to edit it-->that content will not be affected.

To unarchive a fragment, filter on the **[!UICONTROL Archived]** items and select **[!UICONTROL Unarchive]** from the **[!UICONTROL More actions]** menu. It is now again accessible from the fragment list, and can be used in any email or template.

![Unarchive option in the More actions menu with the Archived filter applied](assets/fragment-list-unarchive.png){width="70%"}

## Export fragments to another sandbox {#export}

Journey Optimizer allows you to copy a fragment from one sandbox to another. For example, you can copy a fragment from your Stage sandbox environment to your Production sandbox.

The copy process is carried out via a **package export and import** between the source and target sandboxes. Detailed information on how to export objects and import them into a target sandbox is available in this section: [Copy objects to another sandbox](../configuration/copy-objects-to-sandbox.md).

If a fragment returns an error code, see [Fragments and AEM content errors](fragments-errors.md).

{{$include /help/_includes/do-not-localize/content-management/ai-augmented-manage-fragments.md}}
