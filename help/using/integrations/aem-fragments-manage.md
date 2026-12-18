---
solution: Journey Optimizer
product: journey optimizer
title: AEM Content Fragments
description: Learn how to manage AEM Content Fragments
topic: Content Management
role: User
level: Beginner
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: fe96aceb-8194-4a8a-a6b0-75302d02804d
    internal-label: Integrations
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
---
# Manage your Adobe Experience Manager Content fragments {#aem-fragments}

>[!BEGINSHADEBOX]

**On this page:** Manage AEM Content Fragments from the Content Management Fragments list to monitor status and metadata, see where fragments are used in journeys and campaigns, sync published updates from Experience Manager, and open fragments for editing without leaving Journey Optimizer.

>[!ENDSHADEBOX]

By integrating Adobe Experience Manager as a Cloud Service or Managed Services with Adobe Journey Optimizer, you can use AEM Content Fragments in your content and check Fragment statuses without leaving Journey Optimizer.

When you republish a Fragment already used in a Journey or Campaign, the sync timer starts after the Fragment is **published** in Adobe Experience Manager. Updated content is typically available in Journey Optimizer within about **5 minutes** for unitary journeys and campaigns; for batch deliveries, the change appears in the **next processing batch**. See [Work with Adobe Experience Manager Content Fragments](aem-fragments.md). If delays occur, you can manually sync that Fragment from Journey Optimizer to pull the latest published version.

## Access AEM Content Fragments {#access-aem-fragments}

To find your AEM Content Fragments in Journey Optimizer, follow these steps:

1. From the **[!UICONTROL Content Management]** menu, select **[!UICONTROL Fragments]**.

1. Open the **[!UICONTROL AEM Fragments]** tab to view Content Fragments available from Adobe Experience Manager.

1. From the Fragment list, click ![advanced menu](assets/do-not-localize/Smock_FolderSearch_18_N.svg) to **[!UICONTROL Explore references]**. 

    ![Explore references button next to a fragment in the AEM fragments list](assets/fragment-list-1.png)

1. Select a Fragment to review its status and available actions:

    * **[!UICONTROL Explore references]**: see the Journeys, Campaigns, Orchestrated campaigns, and Templates that use the fragment.
    * **[!UICONTROL Open in AEM]**: open the Fragment in Adobe Experience Manager to edit or republish it.
    * **[!UICONTROL Sync]**: pull the latest published version from Adobe Experience Manager into Journey Optimizer, for example when republished content has not appeared after the usual sync window. If the control is disabled, the Fragment already matches the published version in Experience Manager.

      ![Action buttons at the top of an AEM fragment details page](assets/fragment-list-2.png)

1. The **[!UICONTROL Details]** menu allows you to review metadata and preview the synced payload:

    * **[!UICONTROL Name]**: title of the Content Fragment imported from Adobe Experience Manager.
    * **[!UICONTROL Description]**: description imported from Adobe Experience Manager.
    * **[!UICONTROL Variation]**: published variation currently represented for this Fragment.
    * **[!UICONTROL Repo Id]**: repository identifier for the Fragment in Adobe Experience Manager.
    * **[!UICONTROL AEM Fragment Id]**: unique Content Fragment identifier in Adobe Experience Manager.
    * **[!UICONTROL Tags]**: tags assigned in Adobe Experience Manager, including Journey Optimizer enablement tags that determine whether the Fragment appears in selectors for your organization and sandbox. [Learn how to create and assign tags](aem-fragments.md#create-tag)
    * **[!UICONTROL JSON preview]**: read-only JSON structure of the Fragment content Journey Optimizer uses.

1. In **[!UICONTROL Explore references]**, use the tabs to see journeys, campaigns, orchestrated campaigns, and templates that reference the Fragment.

      ![AEM content fragment usage dialog opened from Explore references](assets/fragment-list-3.png)

➡️ [Learn more about Content Fragment](aem-fragments.md)

{{$include /help/_includes/do-not-localize/integrations/ai-augmented-aem-fragments-manage.md}}
