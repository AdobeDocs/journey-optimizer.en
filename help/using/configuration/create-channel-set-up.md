---
solution: Journey Optimizer
product: journey optimizer
title: Create a channel set up
description: Learn how to create a channel set up
feature: Channel Configuration
topic: Administration
role: Admin
level: Experienced
keywords: channel, surface, technical, parameters, optimizer
exl-id: 5a20911d-cc87-4fdc-9b4b-936c19258876
TQID: 'https://experienceleague.adobe.com/Ji0NLpjn8Auv2wEbPfRNN0vf5ycq-vEk0cZxMBVt50s'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: fe338112-e2ce-4876-8989-fc4d497613f1
    internal-label: Email
subfeature_v2:
  - id: e30b0a1a-b594-47b8-af94-1e3a2be6df11
    internal-label: Get started
  - id: e5329d1b-e590-4e24-a3fb-ef3fe0f2c721
    internal-label: Subdomains
  - id: cf64c7f6-7428-4ae5-b158-8df9771f38f4
    internal-label: Channel configurations
  - id: 3c5473a1-8c61-58ed-83fe-e928ccbe0743
    internal-label: Channel Configuration
role_v2:
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: d3cdead0-685a-4489-9250-4bb709942f66
    internal-label: Data collection
  - id: eddd9b14-83bd-4ff4-9072-54a4a484abb7
    internal-label: Administration
---
# Create a channel set up {#set-mobile-ios}

>[!BEGINSHADEBOX]

**On this page:** Learn how to use the guided setup to configure mobile and web channels in Adobe Journey Optimizer, auto-create the required resources, and share the channel configuration with your campaign and journey teams.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_mobile_web_setup_javascript_code"
>title="Javascript code"
>abstract="The head tag contains essential metadata and resources that are loaded before the main content of your webpage. Placing code in this section ensures it is properly initialized and executed early, allowing your webpage to load and function efficiently. By adding code to the head section, you help enhance the structure, performance, and overall user experience of your site."

>[!CONTEXTUALHELP]
>id="ajo_mobile_web_setup_push_token"
>title="Retrieve the device token"
>abstract="To ensure the device's push token is properly synchronized with your Adobe Experience Platform profile, you need to incorporate the following code into your application. This integration is essential for maintaining up-to-date communication capabilities and ensuring a seamless user experience."

>[!CONTEXTUALHELP]
>id="ajo_mobile_web_setup_push_xcode"
>title="Launch the application from Xcode"
>abstract="To obtain your push token, first, launch your application using Xcode. After the application has started, restart it to ensure the validation process is completed. Adobe will then provide your push token as part of the validation results. This token is essential for enabling push notifications and will be displayed once the setup has been successfully validated."

>[!CONTEXTUALHELP]
>id="ajo_mobile_web_push_certificate_fcm"
>title="Provide a push certificate"
>abstract="Drag and drop your .json private key file. This file contains authentication information required for secure integration and communication between your application and the server."

>[!CONTEXTUALHELP]
>id="ajo_mobile_web_setup_push_certificate"
>title="Provide a push certificate"
>abstract="The .p8 key file contains a private key used to authenticate your app with Apple's servers for secure push notifications. You can acquire this key from the Certificates, Identifiers, and Profiles page in your developer account."

>[!CONTEXTUALHELP]
>id="ajo_mobile_web_setup_push_key_id"
>title="Key ID"
>abstract="The Key ID, a 10-character string assigned during the creation of the p8 authentication key, can be found under the **Keys** tab on the Certificates, Identifiers, and Profiles page in your developer account."

>[!CONTEXTUALHELP]
>id="ajo_mobile_web_setup_push_team_id"
>title="Team ID"
>abstract="The Team ID, a string value used to identify your team, can be located under the **Membership** tab in your developer account."


This setup simplifies the rapid configuration of marketing channels, making all essential resources readily available in the Experience Platform, Journey Optimizer, and Data Collection apps. This allows your marketing team to quickly start creating campaigns and journeys.

1. From Journey Optimizer homepage, click **[!UICONTROL Begin]** from the **[!UICONTROL Set up mobile and web channels]** card.

    ![Begin button on the Set up mobile and web channels card of the Home page](assets/guided-setup-config-1.png)

1. Create a **[!UICONTROL New]** configuration.

    If you already have existing configurations, you can choose to select one, or create a new configuration.

    ![Configuration Details step of Set up mobile and web channels with New selected](assets/guided-setup-config-2.png)

1. Enter a **[!UICONTROL Name]** for your new configuration and select or create your **[!UICONTROL Datastream]**. This **[!UICONTROL Name]** will be used for every auto-created resource.

1. If your organization has multiple datastreams, please select one from the existing options. If you do not have a Datastream, one will be auto-created for you.

1. Select your platform and click **[!UICONTROL Auto-create resources]**.

1. To streamline the setup process, the necessary resources are automatically created to help you get started. This includes the creation of a new **[!UICONTROL Mobile Tag Property]** and installation of extensions.

    [Learn more about the auto-generated resources](set-mobile-config.md#auto-create-resources)

1. Once resource generation is done, follow the instructions in the user interface to set up and validate your SDKs and channels.

1. After completing the configuration, share the auto-generated **[!UICONTROL Channel Configuration]** with the team members responsible for creating Journeys and Campaigns. 

    ![Share Configuration Details dialog with a message to copy and send to teammates](assets/guided-setup-config-ios-8.png){zoomable="yes"}

1. You can now reference the **[!UICONTROL Channel Configuration]** in the Campaigns or Journeys interface, enabling a seamless connection between your setup and the execution of targeted journeys and campaigns for your audience.

## Modify an existing mobile configuration {#reconnect}

After creating your configuration, you can easily revisit it at any time to add additional channels or make further adjustments to suit your needs.

1. From Journey Optimizer homepage, click **[!UICONTROL Begin]** from the **[!UICONTROL Set up mobile and web channels]** card.

    ![Begin button on the Set up mobile and web channels card of the Home page](assets/guided-setup-config-1.png)

1. Select **[!UICONTROL Existing]** and choose your existing **[!UICONTROL Tag property]** from the drop-down.

    ![Configuration Details step with Existing selected and a Tag Property chosen](assets/guided-setup-config-ios-9.png)

1. When accessing your existing configuration, you need to reconnect with Adobe Assurance. From the SDK Setup menu, click **[!UICONTROL Reconnect]**.

    ![Reconnect button in the SDK Setup section for Swift by Apple](assets/guided-setup-config-ios-10.png)

1. Select your device from the **[!UICONTROL Available devices]** drop-down and click **[!UICONTROL Connect]**.

    ![Reconnect to Adobe Experience Platform Assurance dialog with Connect button](assets/guided-setup-config-ios-11.png){zoomable="yes"}

1. You can now update your configuration as needed.

{{$include /help/_includes/do-not-localize/configuration/ai-augmented-create-channel-set-up.md}}
