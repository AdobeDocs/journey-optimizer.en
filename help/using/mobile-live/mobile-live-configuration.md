---
solution: Journey Optimizer
product: journey optimizer
title: Configure the Live activities channel
description: Learn how to configure your environment to send Live activities with Journey Optimizer
feature: Channel Configuration
role: Admin
level: Intermediate
exl-id: db85a563-9630-4d87-bf10-9f2515fe8a45
TQID: 'https://experienceleague.adobe.com/LThNKcpBCCkin2G-y4n-tty4bcGLxMA4ObiodBrpBwY'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d0a62d3c-b79e-47e4-929e-40ef3cffa037
    internal-label: Communication channels
  - id: b3538224-471e-4c63-a444-9b19d89ae29c
    internal-label: Activities
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
subfeature_v2:
  - id: ed2fba79-65cb-4680-96d2-2ad5d851714d
    internal-label: Live activities
  - id: cf64c7f6-7428-4ae5-b158-8df9771f38f4
    internal-label: Channel configurations
  - id: e30b0a1a-b594-47b8-af94-1e3a2be6df11
    internal-label: Get started
  - id: 3c5473a1-8c61-58ed-83fe-e928ccbe0743
    internal-label: Channel Configuration
role_v2:
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: eddd9b14-83bd-4ff4-9072-54a4a484abb7
    internal-label: Administration
---
# Get started with Live activity configuration {#mobile-live-config}

>[!BEGINSHADEBOX]

**On this page:** Set up your push credentials and Live activity channel configuration so you can authorize Adobe Journey Optimizer to deliver real-time updates to your iOS or Android app.

>[!ENDSHADEBOX]

Before sending Live activities, you must configure your Adobe Journey Optimizer environment. To perform this:

## Step 1: Add your app push credentials in Journey Optimizer (optional){#push-credentials-launch}

The mobile app push credential registration is required to authorize Adobe to send push notifications on your behalf. 

Step 1 is optional if your push credentials have already been configured, as these can be reused for the Live activity channel configuration. If no credentials are defined, you must create new push credentials for your app. Refer to the steps detailed below:

>[!BEGINTABS]

>[!TAB iOS]

To configure iOS push credentials for live activities, follow these steps:

1. Access the **[!UICONTROL Channels]** > **[!UICONTROL Push settings]** > **[!UICONTROL Push credentials]** menu.

1. Click **[!UICONTROL Create push credential]**.

    ![Create push credential button in the Push credentials list](assets/credential-1.png)

1. From the **[!UICONTROL Platform]** drop-down, select iOS.

1. Enter the mobile app **[!UICONTROL App ID]**.

    ![App Id field in the Create push credential screen for iOS](assets/credential-2.png)

1. Enable the **[!UICONTROL Apply to all sandboxes]** option to make these Push credentials available across all sandboxes. If a specific sandbox has its own credentials for the same Platform and App ID pair, those sandbox-specific credentials will take precedence.

1. Switched on the **[!UICONTROL Manually enter push Credentials]** button to add your credentials.
        
1. Drag and drop your .p8 Apple Push Notification Authentication Key file. This key can be acquired from the **Certificates**, **Identifiers** and **Profiles** page.

1. Provide the **Key ID**. This is a 10 character string assigned during the creation of p8 auth key. It can be found under **Keys** tab in **Certificates**, **Identifiers** and **Profiles** page.
        
1. Provide the **Team ID**. This is a string value which can be found under the Membership tab.

1. Click **[!UICONTROL Submit]** to create your app configuration.

>[!TAB Android]

To configure Android push credentials for live activities, follow these steps:

1. Access the **[!UICONTROL Channels]** > **[!UICONTROL Push settings]** > **[!UICONTROL Push credentials]** menu.

1. Click **[!UICONTROL Create push credential]**.

    ![Create push credential button in the Push credentials list](assets/credential-1.png)

1. From the **[!UICONTROL Platform]** drop-down, select Android.

1. Enter the mobile app **[!UICONTROL App ID]**.

    ![App Id field in the Create push credential screen for Android](assets/config-4.png)

1. Enable the **[!UICONTROL Apply to all sandboxes]** option to make these Push credentials available across all sandboxes. If a specific sandbox has its own credentials for the same Platform and App ID pair, those sandbox-specific credentials will take precedence.

1. Switched on the **[!UICONTROL Manually enter push Credentials]** button to add your credentials.

    ![Manually enter push credentials toggle in the Create push credential screen](assets/config-5.png)

1. Drag and drop your .json private key file.

1. Click **[!UICONTROL Submit]** to create your app configuration.

>[!ENDTABS]

## Step 2: Create your live activity configuration {#config-live-activity}

To create a channel configuration for your live activities, follow these steps:

1. In the left rail, browse to **[!UICONTROL Administration]** > **[!UICONTROL Channels]** and select **[!UICONTROL General settings]** > **[!UICONTROL Channel configurations]**. Click the **[!UICONTROL Create channel configuration]** button.

    ![Create channel configuration button in the Channel configurations list](assets/config-1.png)

1. Enter a name and a description (optional) for the configuration, then select the Live activity channel.

    >[!NOTE]
    >
    > Names must begin with a letter (A-Z). They can only contain alpha-numeric characters. You can also use underscore `_`, dot `.` and hyphen `-` characters.

1. Select **[!DNL Live activity]** as your channel.

    ![Select channel field with Live Activity selected in Create channel configuration](assets/config-2.png)

1. Select **[!UICONTROL Marketing action(s)]** to associate consent policies to the messages using this configuration. All consent policies associated with the marketing action are leveraged in order to respect the preferences of your customers. Learn more

1. Choose your **[!UICONTROL Platform]**.

1. Select from the drop-down the same **[!UICONTROL App ID]** as for your [push credential](#push-credentials-launch) configured above or choose an existing one.

    ![App id field in the Android settings of the Live Activity configuration](assets/config-3.png)

1. Once all the parameters have been configured, click **[!UICONTROL Submit]** to confirm. You can also save the channel configuration as draft and resume its configuration later on.

1. Once the channel configuration has been created, it displays in the list with the **[!UICONTROL Processing]** status.

    >[!NOTE]
    >
    >If the checks are not successful, learn more on the possible failure reasons in [this section](../configuration/channel-surfaces.md).  

1. Once the checks are successful, the channel configuration gets the **[!UICONTROL Active]** status. It is ready to be used to deliver messages.

You can now start integration with Adobe Experience Platform Mobile SDK to enable real-time, dynamic updates on the Lock Screen and Dynamic Island. 

➡️ [Learn more on Adobe Experience Platform Mobile SDK integration](mobile-live-configuration-sdk.md)

>[!TIP]
>
>If you encounter issues with Live activity configuration or delivery, see [Troubleshoot Live activities](troubleshoot-mobile-live.md) for debugging steps.

{{$include /help/_includes/do-not-localize/mobile-live/ai-augmented-mobile-live-configuration.md}}