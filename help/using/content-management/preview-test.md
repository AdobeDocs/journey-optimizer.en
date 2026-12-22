---
title: Preview and test your content
description: Learn how to preview and test your content.
feature: Preview, Proofs
role: User
level: Beginner
exl-id: 736fc861-17f2-47b7-8635-9afd261ea3a8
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
# Preview & test your content {#preview-test}

>[!BEGINSHADEBOX]

**On this page:** Learn how to preview and test your message content in Adobe Journey Optimizer using test profiles or sample input data to verify rendering, personalization, and accuracy before sending.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ac_preview_testprofiles"
>title="Check how your content is rendering"
>abstract="Once your content has been defined, you can use test profiles to preview it and check if the rendering is correct according to the channel you are using."

>[!CONTEXTUALHELP]
>id="ajo_preview_simulate"
>title="Check how your content is rendering"
>abstract="Once your content has been defined, you can preview it and check if the rendering is correct according to the channel you are using."

Once your content has been defined, you can preview its content before sending the message. This is a crucial step to ensure that it is accurate but also free of errors both in content and personalization settings.

You can also send test deliveries of your email messages to specific recipients or subscribers for testing and validation, and check their rendering in popular desktop, mobile and web-based clients. Additionally, you can evaluate general content quality aspects such as readability and effectiveness. [Learn more about content quality validation](brands-score.md#validate-quality).

All these actions can be performed using the **[!UICONTROL Simulate content]** button, which is accessible from the edit content screen of your message, or from the email and web designers for the email and web channels. Click **[!UICONTROL Simulate content]** to test content variations using sample input data. To preview with test profiles, select **[!UICONTROL Simulate content (AEP profiles)]** from the dropdown. You can send proofs and check email rendering with either method.

![Simulate Content button in the top bar of the Edit Content screen](../email/assets/email-preview-button.png)

>[!IMPORTANT]
>
>If you use **[!UICONTROL Simulate Content]** from an **Orchestrated campaign** channel activity, see [Check and test your content](../orchestrated/activities/channels.md#simulate-content-test-profiles) for more information and important notes.

## Testing using test profile data or sample input data {#methods}

Journey Optimizer provides two ways to test your content:

* **Simulate content variations** (default)

    Select **[!UICONTROL Simulate content]** to preview and send proofs for variants of your content. You create the variants from sample input data (entered manually or uploaded from a CSV / JSON file), with AI auto-generation, or from simulated users.

    All the profile attributes used in your content for personalization are automatically detected by the system and can be used for your tests to create multiple variants.

    ➡️ [Simulate content variations](../test-approve/simulate-content-variations.md)
    ➡️ [Simulate content variations (classic experience)](../test-approve/simulate-sample-input.md)

* **Simulate content with test profiles**

    Select **[!UICONTROL Simulate content]**, then select **[!UICONTROL Simulate content (AEP profiles)]** from the dropdown. You can use test profiles to preview your content, send email proofs and check email rendering. If you have added personalized fields, you can check how they are displayed using test profile data. For more information, refer to these sections:

    ➡️ [Select test profiles](test-profiles.md)
    ➡️ [Preview using test profiles](preview.md)
    ➡️ [Send email proofs](proofs.md)
    ➡️ [Check email rendering](rendering.md)
    ➡️ [Preview & proof your email (video)](#video-preview)

For API-triggered and Action (scheduled) campaigns, you can also send proofs programmatically using the [Simulations API](https://developer.adobe.com/journey-optimizer-apis/references/simulations){target="_blank"}. This is not supported for Orchestrated campaigns.

## Must-read

* **Required permissions** - You need to have the **[!DNL Manage Simulate Content]** permission included in the **[!DNL Content Library Manager]** product profile. [Learn more](../administration/ootb-product-profiles.md#content-library-manager).

    To send proofs, you must have **Approve and publish** permissions for the specific resource (campaign or journey) associated with the email. In addition, to send proofs in a journey, the **Publish journey** permission is also required. [Learn more about permissions](../administration/ootb-permissions.md).

    Sending a proof from a standalone content template currently also requires the **[!DNL Manage Messages Preview and Test]** permission. [Learn more on permissions](../administration/ootb-permissions.md).

* **Personalization with context data** - When previewing a message or sending proofs, only profile personalization data is displayed. Personalization based on context data, such as event information, can only be tested in the context of a journey. Learn how in [this use case](../personalization/personalization-use-case.md).

* **Preview content with multiple conditional variants** - When simulating or rendering proofs for emails containing multiple conditional variants, Journey Optimizer may require more processing time. If you experience timeouts or error messages, consider reducing the total number of variants or simplifying conditional rules. Learn more about conditional content on [this page](../personalization/dynamic-content.md).

* **Mirror page limitation** - Mirror page links are not active in proofs, including proofs sent from test profiles or from content variations tested with sample input data. Proofs let you validate content, rendering, and personalization, but not the mirror page link, which only activates in final messages. [Learn more](../email/message-tracking.md#mirror-page).

If a preview or test returns an error code, see [Proof and simulation errors](proof-simulation-errors.md).

## How-to video {#video-preview}

Learn how to use test profiles to test email rendering across inboxes, preview your personalized emails against test profiles, and send proofs.

>[!VIDEO](https://video.tv.adobe.com/v/3425026?quality=12)

{{$include /help/_includes/do-not-localize/content-management/ai-augmented-preview-test.md}}
