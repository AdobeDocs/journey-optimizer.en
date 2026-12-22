---
title: Preview your content
description: Learn how to preview your content.
feature: Preview, Proofs
role: User
level: Beginner
exl-id: 6477270c-0309-411a-8254-c7ffc4419492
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
# Preview your content using test profiles {#preview}

>[!BEGINSHADEBOX]

**On this page:** Learn how to preview your message content against selected test profiles to check how personalized fields display for each variant.

>[!ENDSHADEBOX]

Once [test profiles](test-profiles.md) have been selected, you can preview your content using their data. You can use either simulation method:

1. From the edit content screen of your message or in the Email Designer, click **[!UICONTROL Simulate content]**, then select **[!UICONTROL Simulate content (AEP profiles)]** from the dropdown.

1. Select a test profile. You can check the values available in the columns. Use the right/left arrows to browse data.

    ![Test profiles list in the Simulate screen with an email preview](../email/assets/preview-select-profile.png)

    >[!NOTE]
    >
    >To add more test profiles, select **[!UICONTROL Manage test profiles]**. [Learn more](test-profiles.md)

1. Click the **[!UICONTROL Select data]** icon above the list to add or remove columns.
    
    You can see personalization fields specific to the current message at the end of the list. In this example, the profile city, first name and last name. Select those fields and make sure these values are populated in your test profiles.

    ![Select data menu above the list of test profiles in the Simulate screen](../email/assets/preview-select-data.png)

1. In the message preview, personalized elements are replaced by the selected test profile data. For example, for this message, both email content and email subject are personalized:

    ![Preview tab with email subject and content personalized for a test profile](../email/assets/preview-test-profile.png)

    >[!NOTE]
    >
    >If some navigation buttons are not visible in the preview pane, collapse the test profile selection pane to free up space and display them all.

1. Select other test profiles to preview your email for each variant of your message.

    >[!NOTE]
    >
    >If an error is found in the configuration details, click the **[!UICONTROL View configuration details]** button. [Learn more](../email/surface-personalization.md#check-configuration)

When creating code-based experiences, you can preview your personalized content right on your browser or on your mobile devices for a real-life simulation. [Learn more](../code-based/test-code-based.md#preview-on-device)

{{$include /help/_includes/do-not-localize/content-management/ai-augmented-preview.md}}
