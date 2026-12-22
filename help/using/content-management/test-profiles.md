---
title: Select test profiles
description: Learn how to select test profiles to preview and test content.
feature: Preview, Proofs
role: User
level: Beginner
exl-id: c51e4089-7f51-437d-a5ed-de10bab46cf8
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
subfeature_v2:
  - id: f8d2e9f0-69c9-40cd-890f-71336c8dfff7
    internal-label: Preview
  - id: a5683ded-e5d5-4ec6-b9fd-e1b56a94ab96
    internal-label: Proofs
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
---
# Select test profiles {#select-test-profiles}

>[!BEGINSHADEBOX]

**On this page:** Learn how to select test profiles by identity namespace in Adobe Journey Optimizer so you can preview and test your content against different profile data variants.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_preview_test_profiles"
>title="Use test profiles to check your content"
>abstract="Use test profiles to preview and test your content. If you have added personalized fields, you can check how they are displayed using test profile data."

Test profiles are additional recipients who do not match the defined targeting criteria. [Learn how to create test profiles](../audience/creating-test-profiles.md)

Before selecting test profiles, ensure the identity namespace you plan to use matches the namespace under which your test profiles are stored in Adobe Experience Platform (for example, **Email** or **Phone**). A mismatch prevents test profiles from being correctly resolved in the search field.

Before using test profiles to test your content, you first need to select them. To do this, follow these steps:

1. From the edit content screen of your message or in the Email Designer, click **[!UICONTROL Simulate content]**, then select **[!UICONTROL Simulate content (AEP profiles)]** from the dropdown.

1. Click the **[!UICONTROL Manage test profiles]** button then select the namespace to use to identify test profiles by clicking the **[!UICONTROL Identity namespace]** selection icon. [Learn more about Adobe Experience Platform identity namespaces](../audience/get-started-identity.md).
    
    In the example below, we use the **Email** namespace.

    ![Identity namespace field in the Manage test profiles screen](../email/assets/previewselect-namespace.png)

1. Use the search field to find the namespace, select it and click **[!UICONTROL Select]**. 

    ![Select identity namespace dialog with the Email namespace selected](../email/assets/preview-email-namespace.png)

1. In the **[!UICONTROL Identity value]** field, enter the value (here the email address) to identify the test profile and click **[!UICONTROL Add profile]**.

    <!--![](assets/preview-identity-value.png)-->

1. If you added personalization to your message, add other profiles so that you can test different variants of the message depending on profile data. Once added, profiles are listed under the selected fields.

    ![Manage test profiles screen with the list of added test profiles](../email/assets/preview-profile-list.png)

    Based on the message personalization elements, this list displays data for each test profile in the related columns.

>[!NOTE]
>
>In addition to test profiles, [!DNL Journey Optimizer] also allows you to test different variants of your content by previewing it and sending proofs using sample input data uploaded from a CSV / JSON file, or added manually. [Learn how to simulate content variations](../test-approve/simulate-sample-input.md)

{{$include /help/_includes/do-not-localize/content-management/ai-augmented-test-profiles.md}}
