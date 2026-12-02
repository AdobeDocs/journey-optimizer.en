---
solution: Journey Optimizer
product: journey optimizer
title: Simulate content variations
description: Learn how to preview content variations, auto-generate variants with AI, manage test profiles, and send proofs from the Simulate content variations experience.
feature: Email, Email Rendering, Personalization, Preview, Proofs
topic: Content Management
role: User
level: Intermediate
exl-id: 2744974b-62cc-4d25-acc3-edd4c53a9a58
TQID: 'https://experienceleague.adobe.com/Y8qsGW8XqSVqag4yqRinnem9w2PYJyKIDIWvuGqAchU'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
  - id: baecb07f-ce89-4ebb-9cd9-0f7c053f944f
    internal-label: Journey management
  - id: fe338112-e2ce-4876-8989-fc4d497613f1
    internal-label: Email
  - id: e27fbada-1278-56f5-ac8f-e77b392cb15b
    internal-label: Personalization
subfeature_v2:
  - id: a5683ded-e5d5-4ec6-b9fd-e1b56a94ab96
    internal-label: Proofs
  - id: f8d2e9f0-69c9-40cd-890f-71336c8dfff7
    internal-label: Preview
  - id: bf7a266e-e483-42c6-b5bc-09ca6e49900c
    internal-label: Approval workflows
  - id: b5cb2dff-e9ba-4e50-a3eb-6a50eef729b8
    internal-label: Email rendering
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: bcc5edb5-84c3-4940-9f84-ed88b6c16274
    internal-label: Experimentation
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
---
# Simulate content variations {#custom-profiles}

>[!BEGINSHADEBOX]

**On this page:** Confirm your personalized content renders correctly for every type of recipient by testing variants generated with AI, entered manually, imported from a file, or based on simulated users, then previewing them and sending proofs.

>[!ENDSHADEBOX]

>[!AVAILABILITY]
>
>A redesigned simulation experience is now available, featuring all variants in a scrollable side-by-side grid, a consolidated bottom action bar, and more screen real estate for previews. [Explore the new experience](simulate-content-variations.md)

>[!CONTEXTUALHELP]
>id="ajo_simulate_sample_profiles"
>title="Simulate using sample input"
>abstract="In this screen, you can test content variants by auto-generating them with AI, adding values through a CSV or JSON template, entering them manually, or using test profiles."

When your content includes personalization or conditional logic, you need to verify that it renders correctly for every type of recipient before sending it.

The **[!UICONTROL Simulate content variations]** experience in [!DNL Journey Optimizer] solves this by letting you test multiple variants of your content from a single screen, generated automatically with AI, entered manually, imported from a file, or based on reusable simulated users. You can preview how each variant renders and send proofs, all without creating persistent profiles in Adobe Experience Platform beforehand.

From your content, select **[!UICONTROL Simulate content]**, then select **[!UICONTROL Old experience]** in the bottom action bar to open the classic experience, where you can:

* **Auto-generate variants** using AI to cover personalization and conditional branches
* **Add variants manually** or from a CSV or JSON file
* **Use simulated users** to preview and proof with saved, reusable test data
* **Preview** rendering and **send email proofs** for selected variants

All attributes used in your content for personalization are automatically detected. A variant is a version of the content with different values for its attributes.

>[!NOTE]
>
>Variants only serve as testing purposes for your current content. They are not stored within Adobe Experience Platform, but into your user browser session, meaning that they won't display when logging off, or when working from another device.

## Guardrails & limitations {#limitations}

Before starting testing your content using sample input data, consider the following guardrails and prerequisites.

* **Channels** - Simulating content variations is available for:

    * the Email, Mobile messages and Push notification channels;
    * all inbound channels (Web, Code-based experience, In-app, Content cards);
    * Orchestrated campaigns.

* **Supported capabilities** - Content variations can be used with [!DNL Journey Optimizer] multilingual content and content experiment capabilities. This allows you to test messages in multiple languages and optimize content through experimentation.

    You can also leverage content variations to test your content templates.

    >[!NOTE]
    >
    >Inbox rendering and spam reports are not available in the classic experience. They are available in the [new experience](simulate-content-variations.md#email-capabilities) and with **[!UICONTROL Simulate content (AEP profiles)]**, which you select from the **[!UICONTROL Simulate content]** dropdown.

* **Attributes** - Both profile and contextual attributes are supported.

* **Data types** - Only the following data types are supported when entering data for your variants: number (integer and decimal), string, boolean and date type. Any other data type will show an error.

* **Number of variants** - You can add up to 30 variants to test your content when adding them using a file or manually. When using AI auto-generation, the system determines how many variants to create based on your content (personalization fields and conditional branches), up to a maximum of 40 variants.

## Create content variants

To create variations for your content, click the **[!UICONTROL Simulate content]** button.

You can create variants in the following ways:

* [Add variants manually or from a file](#profiles).
* [Auto-generate variants](#auto-generate-variants) with AI.
* [Select variants from existing simulated users](#simulated-users).

Once your variants are created, you can [preview your content and send proofs](#preview-proofs).

### Add variants manually or from a file {#profiles}

When accessing the content variations experience, all personalization fields used in your content are automatically detected and displayed in a blank variant.

For example, if your email contains two personalization fields "First name' and "City", they will appear in the list. Initially, no values are entered, and no personalized content is shown in the preview pane.

![Sample input variants list](assets/simulate-custom-variants-list.png)

You can add variants manually or upload them from a file.

+++ Add variants manually

To edit the value of the default variant, click the **[!UICONTROL Edit]** button to provide custom values for each personalization field. The preview pane will update to show how your content renders with the entered values.

To add a new variant, click the **[!UICONTROL Create sample]** button. A new blank variant appears, containing all the detected personalization fields. You can edit the new variant as needed.

![Create sample input button](assets/simulate-custom-add.png)

+++

+++ Add variants from a file

You can upload a file with predefined variants and values to speed up the process.

1. Click the **[!UICONTROL Upload data]** button to open the file upload screen.
1. Select **[!UICONTROL Download sample]** to download a CSV, JSON, or JSONLINES file template.

    >[!NOTE]
    >
    >To upload multiple variants in a single file, you must use the JSONLINES (JSONL) format, with one variant per line. Other file formats do not support multiple variants.

1. Open the template file and fill in your desired values for each profile attribute. The template includes a column for each profile attribute used in your content for personalization.

    Example JSON syntax:

    ```json
    {
    "profile": {
        "attributes": {
        "person": {
            "name": {
                "lastName": "Doe",
                "firstName": "John"
                }
            }
        }
    }
    }
    ```

1. Once your file is ready, select **[!UICONTROL Confirm]** to load it. After uploading, a new variant is added to the list for each entry in the file.

+++

### Auto-generate content variants {#auto-generate-variants}

[!DNL Journey Optimizer] can use AI-based simulation to automatically generate content variants so you can validate your personalization logic without building variants by hand. The system analyzes your content, identifies personalization fields and conditional branches, and creates as many variants as needed to cover them with meaningful values for a near-realistic preview.

To auto-generate variants, click the **[!UICONTROL Generate]** button and wait for the system to complete generation. Review the generated variants in the variants list and their rendering in the preview pane.

  ![Generate variants button](assets/simulate-variants-generate.png)

>[!NOTE]
>
>The number of variants created depends on your content. Messages with simple personalization may produce a single variant, while content with multiple conditional branches can produce several variants. Clicking **[!UICONTROL Generate]** replaces all existing content variants in the list, including any you added manually or from a file, with the AI-generated variants.

### Select variants from simulated users {#simulated-users}

In **[!UICONTROL Simulate content variations]**, you can base your variants on **simulated users**. Simulated users are temporary, profile-like entities created for testing without using persistent profiles in Adobe Experience Platform. Unlike variants added only for the current browser session, simulated users are saved and can be reused across journeys and by other users.

Simulated users are created and managed from the journey **[!UICONTROL Simulation]** feature. For the full procedure to create, save, and reuse them, see [Create and manage simulated users](../building-journeys/simulate-journey.md#test-users).

Once your simulated users are created, you can use them to preview your content. To do so, follow these steps:

1. Click the **[!UICONTROL Select variants]** button.
1. In the list of existing simulated users, select the ones you want to use, then click **[!UICONTROL Select]**.

    ![Select simulated users to use as content variants](assets/simulate-custom-simulated.png)

1. The selected simulated users are added to your list of content variants, where you can preview your content with their attribute values. You can also edit a variant's values manually for testing, but these changes are not saved back to the simulated user.

## Preview content and send proofs {#preview-proofs}

Once variants have been added, you can use them to preview your content in the right pane, and to send email proofs.

### Preview content variations {#preview}

To preview your content using a variant, select the relevant variant from the list to update the content in the preview pane with the information entered for this variant.

In the example below, we have added two variants for the email subject line:

|Variant 1 selection|Variant 2 selection|
|----------|-------------|
|![Variant 1 selection](assets/simulate-custom-boxes.png)|![Variant 2 selection](assets/simulate-custom-boxes2.png)|

<!--
For multilingual content and experimentation, a dropdown is available to switch between the different language variants or treatments.

![Language or treatment selector](assets/simulate-custom-experiment.png)
-->

### Send proofs {#proofs}

Journey Optimizer allows you to send proofs to email addresses while impersonating one or multiple variants that you have added in the simulation screen. The steps are as follows:

1. Verify that variants have been added to test your content and click the **[!UICONTROL Send Proof]** button.

1. In the **[!UICONTROL Recipients]** field, enter the email address to which you want to send the proof then click **[!UICONTROL Add]**. Repeat the operation to send the proof to additional email addresses. You can add up to 10 proof recipients.

1. In the bottom section of the screen, select the variant that you want to use in the proof. You can select multiple variants, in which case the email will include as many proofs as selected variants.

    For more information on a variant, select the **[!UICONTROL View profile details]** link. This allows you to display the information entered in the previous screen for the different variants.

    ![Proof recipients and variant selection](assets/simulate-custom-proofs.png)

1. Click the **[!UICONTROL Send Proof]** button to start sending the proof.

1. To track the proof sending, click the **[!UICONTROL View proofs]** button in the simulate content screen.

![Sent proofs list](assets/simulate-custom-sent-proofs.png)

>[!NOTE]
>
>The mirror page link is not active in proofs sent for variants. It only activates in the final message. [Learn more](../email/message-tracking.md#mirror-page).

{{$include /help/_includes/do-not-localize/test-approve/ai-augmented-simulate-sample-input.md}}
