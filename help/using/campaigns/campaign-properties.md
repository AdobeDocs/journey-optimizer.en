---
solution: Journey Optimizer
product: journey optimizer
title: Define the campaign properties
description: Learn how to define the campaign properties
feature: Campaigns
topic: Content Management
role: User
level: Beginner
mini-toc-levels: 1
keywords: create, optimizer, campaign, surface, messages
exl-id: a7b03b71-0f2c-45ca-a2f7-38ddc64913c1
TQID: https://experienceleague.adobe.com/3A1lHDHkq2FajKJD02iyM66Y7JEsBlMCmNTjSgv98HA
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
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
---
# Define the Action campaign properties {#action-campaign-properties}

>[!BEGINSHADEBOX]

**On this page:** Create an Action campaign and define its core properties, such as name, description, tags, and access labels, so you can identify, organize, and control access to your campaign before configuring its action.

>[!ENDSHADEBOX]

To create an Action campaign and define its properties, follow these steps:

1. Browse to the **[!UICONTROL Campaigns]** menu and select the **[!UICONTROL Action]** tab.

1. Click the **[!UICONTROL Create campaign]** button and select the **[!UICONTROL Scheduled - Marketing]** campaign type.

    ![Create your campaign dialog with Scheduled - Marketing selected](assets/create-campaign-modal.png)
 
1. In the **[!UICONTROL Properties]** tab, enter a name and a description for your campaign.

    ![Properties tab for entering the name and description of a campaign](assets/create-campaign-properties.png)

1. Use the **Tags** field to assign Adobe Experience Platform Unified Tags to your campaign. This allows you to easily classify them and improve search from the campaigns list. [Learn how to work with tags](../start/search-filter-categorize.md#tags).

1. If custom metadata fields have been defined and selected for Action campaigns, they are displayed in the **[!UICONTROL Metadata fields]** section of the **[!UICONTROL Properties]** tab. Fill them in to track specific business information such as line of business, product or cost center. Fields marked with an asterisk are required. [Learn more on custom metadata](../administration/custom-metadata.md)

    >[!AVAILABILITY]
    >
    >This capability is available in Limited Availability. Contact your Adobe representative to gain access.

1. You can limit the access to this campaign based on access labels. To add an access limitation, browse to the **[!UICONTROL Manage access]** button at the top of this page. Make sure to select only labels you have permission for. [Learn more about Object Level Access Control](../administration/object-based-access.md).

## Next steps {#next}

Once your Action campaign is created and configured, you can configure its action. [Learn more](campaign-action.md)

{{$include /help/_includes/do-not-localize/campaigns/ai-augmented-campaign-properties.md}}
