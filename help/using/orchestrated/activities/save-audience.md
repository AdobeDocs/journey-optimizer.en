---
solution: Journey Optimizer
product: journey optimizer
title: Use the Save audience activity
description: Learn how to use the Save audience activity in an Orchestrated campaign
exl-id: 7b5b03ba-fbb1-4916-8c72-10778752d8e4
version: Campaign Orchestration
TQID: https://experienceleague.adobe.com/YBp0ehescfw8tVa1pJD2YQuQqRXJ9iG8nDDq9FKzHPs
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: b3538224-471e-4c63-a444-9b19d89ae29c
    internal-label: Activities
  - id: b423a773-0a58-4a77-b65d-3dd4ae6ef841
    internal-label: Campaign Orchestration
topic_v2:
  - id: c7d04a2c-412a-4c9d-9d7a-4456eaa5adeb
    internal-label: Governance
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
  - id: f4e6943a-c91a-4134-a2c7-f4f20cfff2f0
    internal-label: Privacy
subfeature_v2:
  - id: b5e335a9-0e5f-4dda-8845-c4ac5dca2be4
    internal-label: Orchestration activities
---
# Save audience {#save-audience}

>[!BEGINSHADEBOX]

**On this page:** Learn how to use the Save audience targeting activity to create or overwrite a reusable audience from the population built earlier in an Orchestrated campaign.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_orchestration_save_audience"
>title="Save audience activity"
>abstract="The **Save audience** activity is a **Targeting** activity that allows you to update an existing audience or create a new one from the population generated earlier in the Orchestrated campaign. Once created, these audiences are added to the list of application audiences and can be accessed from the **Audiences** menu." 

The **[!UICONTROL Save audience]** activity is a **[!UICONTROL Targeting]** activity used to create a new audience or update an existing one based on the population generated earlier in the Orchestrated campaign. Once saved, the audience is added to the list of application audiences and becomes accessible from the **[!UICONTROL Audiences]** menu.

It is commonly used to capture audience segments built within the same campaign workflow, making them available for reuse in future campaigns. Typically, it is connected to other targeting activities, such as **[!UICONTROL Build audience]** or **[!UICONTROL Combine]**, to save the final targeted population. 
Note that with the **[!UICONTROL Save audience]** activity you cannot update an existing audience. You can only create a new audience or overwrite an existing one with a new definition.

## Configure the Save audience activity {#save-audience-configuration}

Follow these steps to configure the **[!UICONTROL Save audience]** activity:

1. Add a **[!UICONTROL Save audience]** activity to your Orchestrated campaign.

1. Enter a **[!UICONTROL Audience label]** that will identify the saved audience.

    >[!NOTE]
    >
    >The audience **[!UICONTROL Label]** must be unique across all campaigns. You cannot reuse an audience name that has already been used in another campaign's **[!UICONTROL Save audience]** activity.

1. Choose a **[!UICONTROL Profile mapping field​]** from your Campaign Targeting dimension. This mapping defines how profiles in the **Saved audience** are linked to the campaign's target dimension during execution.

    Only mappings compatible with the current target dimension, i.e. the one from the incoming transition, will be available in the dropdown list to ensure proper reconciliation between the audience and the campaign context.

    ➡️ [Follow the steps detailed in this page to create your Campaign Targeting dimension](../target-dimension.md)

    ![Profile mapping field in the Save Audience activity pane](../assets/save-audience-1.png)

1. Click **[!UICONTROL Add audience mappings]** to include additional data from attributes of the **[!UICONTROL Target dimension]** or enriched **[!UICONTROL Profile attributes]**.

    This allows you to associate more information with the **[!UICONTROL Saved audience]** activity beyond the primary profile mapping, enhancing targeting and personalization options.

    ![Add audience mappings button in the Save audience activity pane](../assets/save-audience-2.png)

1. Finalize your setup by saving and publishing the Orchestrated campaign. This will generate and store your audience.

1. Publish the campaign for the audience to be created or replaced since the **[!UICONTROL Save audience]** activity does not execute while the campaign is in **[!UICONTROL Draft mode]**.

>[!NOTE]
>
>At publication time, **[!UICONTROL Save audience]** activities always execute before any message activities in the workflow. The audience shell is created and profiles begin ingesting into the Audience Portal before any channel activity starts processing. [Learn more about the publication-time execution sequence](../start-monitor-campaigns.md#publication-sequence)

The content of the saved audience is then available in the detail view of the audience, which can be accessed from the **[!UICONTROL Audiences]** menu, or can be selected when targeting an audience, for example with a **[!UICONTROL Read audience]** activity.

 ![Select audience dialog with the saved audience selected](../assets/save-audience-4.png)

>[!NOTE]
>
>If your audience definition uses Experience Platform schema attributes labeled with data usage (DULE), those labels are automatically inherited by the saved audience. You do not need to reapply them. [Learn more on Data Governance](../../action/action-privacy.md)

## Example {#save-audience-example}

The following example demonstrates how to create a simple audience using targeting. A query identifies all recipients who booked a trip in the last 30 days by filtering this population within your Orchestrated campaign. By choosing **Recipients - CRMID** as the **Targeting dimension**, the audience targets each individual booking event rather than just the recipient as a whole. The **[!UICONTROL Save audience]** activity then captures these profiles to create a reusable audience of recent purchasers.

![Query and Save audience activities with the Recipients - crmid mapping](../assets/save-audience-3.png)

{{$include /help/_includes/do-not-localize/orchestrated/ai-augmented-activities-save-audience.md}}
