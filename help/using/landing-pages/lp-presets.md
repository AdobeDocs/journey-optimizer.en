---
solution: Journey Optimizer
product: journey optimizer
title: Define landing page presets
description: Learn how to configure your environment to create and use landing pages with Journey Optimizer
feature: Landing Pages, Channel Configuration
role: Admin
level: Experienced
keywords: landing, landing page, configure, environment, subdomain, presets
exl-id: 7cf1f083-bef0-40b5-8ddd-920a9d108eca
TQID: 'https://experienceleague.adobe.com/BrNNR0ayMFPS-njxDgJwdNSkvlIuA2ZJdosqdmR2PfU'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: fe338112-e2ce-4876-8989-fc4d497613f1
    internal-label: Email
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
subfeature_v2:
  - id: e30b0a1a-b594-47b8-af94-1e3a2be6df11
    internal-label: Get started
  - id: e5329d1b-e590-4e24-a3fb-ef3fe0f2c721
    internal-label: Subdomains
  - id: b19d9237-76be-466d-a869-aacf2d72205f
    internal-label: Landing pages
  - id: 3c5473a1-8c61-58ed-83fe-e928ccbe0743
    internal-label: Channel Configuration
role_v2:
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: eddd9b14-83bd-4ff4-9072-54a4a484abb7
    internal-label: Administration
---
# Define landing page presets {#lp-presets}

>[!BEGINSHADEBOX]

**On this page:** Discover how landing page presets pair a subdomain with tracking settings — the prerequisite you set up before building and publishing your landing pages.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_admin_config_lp_subdomain_header"
>title="Create a landing page preset"
>abstract="In order to build a landing page and leverage it through Journey Optimizer, you must create a landing page preset that includes the subdomain to use."

## Get started with landing page presets {#gs-lp-presets}

When [creating a landing page](../landing-pages/create-lp.md#create-lp), you must select a landing page preset to be able to build the landing page and leverage it through **[!DNL Journey Optimizer]**. The preset includes the subdomain to use for the landing pages based on this preset.

Before creating a preset, ensure you have previously configured at least one landing page subdomain. [Learn how to create a landing page subdomain](lp-subdomains.md).

## Access landing page presets {#access-lp-presets}

To access landing page presets, follow the steps below:

1. Access the **[!UICONTROL Administration]** > **[!UICONTROL Channels]** menu.

1. Select **[!UICONTROL Landing page settings]** > **[!UICONTROL Landing page presets]**.

    ![Landing page presets list with the Landing page settings section highlighted in the Channels menu, showing Landing page presets and Landing page subdomains, and an arrow pointing to Channels.](assets/lp_presets-access.png)

1. Click any preset label to access the landing page preset details.

    ![Landing page preset details screen with the Name, Description and Subdomain fields, followed by Subdomain settings showing the Landing Page URL, Tracking URL and Image Delivery URL.](assets/lp_preset-details.png)

## Create a landing page preset {#lp-create-preset}

To create a landing page preset, follow the steps below:

1. Browse the **[!UICONTROL Administration]** > **[!UICONTROL Channels]** menu, then select **[!UICONTROL Landing page settings]** > **[!UICONTROL Landing page presets]**.

1. Select **[!UICONTROL Create landing page preset]**.

    ![Empty Landing page presets list with the Create landing page preset button highlighted at the top right.](assets/lp_create-preset-temp.png)

1. Enter a name and a description for the preset.
    
    Names must begin with a letter (A-Z), and only contain alpha-numeric characters, underscore `_`, dot `.` and hyphen `-` characters.

1. Select a landing page subdomain from the drop-down list.

    ![Create landing page preset screen with the Name and Description fields filled in and the Subdomain drop-down list showing Select a subdomain.](assets/lp_preset-subdomain.png)

    >[!NOTE]
    >
    >To be able to select a subdomain, ensure you have previously configured at least one landing page subdomain. [Learn how](lp-subdomains.md)

    The settings corresponding to the selected subdomain display.

1. You can select the landing page subdomain for the **[!UICONTROL Tracking URL]** by checking the **[!UICONTROL Same as landing page subdomain]** option. [Learn more about tracking](../email/message-tracking.md)

    ![Create landing page preset screen with a subdomain selected and the Same as landing page subdomain option checked in Subdomain settings, with an arrow pointing to the Landing Page URL.](assets/lp_preset-subdomain-settings-same.png)

    For example, if the landing page URL is 'pages.mail.luma.com', and the tracking URL is 'data.mail.luma.com', you can choose 'pages.mail.luma.com' to be used as the tracking subdomain.

    >[!CAUTION]
    >
    >The selected landing page subdomain is used to specify the **[!UICONTROL Tracking URL]** <!--and **[!UICONTROL Image Delivery URL]** -->if that subdomain was created using an [existing subdomain](lp-subdomains.md#lp-use-existing-subdomain).
    >
    >If the subdomain was created using the [Add your own domain](lp-subdomains.md#lp-configure-new-subdomain) option, the primary subdomain (i.e., the first delegated subdomain) is used instead.

1. Click **[!UICONTROL Submit]** to confirm the landing page preset creation. <!--You can also save the preset as draft and resume its configuration later on.-->

   <!--![Create landing page preset screen with all fields completed, the Subdomain settings displayed and the Submit button highlighted at the top right.](assets/lp_preset-subdomain-settings-submit.png)-->

1. Once the landing page preset has been created, it displays in the list with the **[!UICONTROL Active]** status. It is ready to be used for your landing pages.

You are now ready to [create landing pages](../landing-pages/create-lp.md) in [!DNL Journey Optimizer].
<!--
>[!NOTE]
>
>Learn how to create channel configurations for push notifications and emails in [this section](channel-surfaces.md).
-->

**Related topics**:

* [Get started with landing pages](../landing-pages/get-started-lp.md)
* [Create a landing page](../landing-pages/create-lp.md#create-lp)

{{$include /help/_includes/do-not-localize/landing-pages/ai-augmented-lp-presets.md}}
