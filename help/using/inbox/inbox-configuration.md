---
title: Inbox configuration
description: Inbox channel configuration
feature: Channel Configuration, Content Cards
topic: Content Management
role: Admin
level: Experienced
exl-id: d308ab4a-843c-4729-ad18-97d89c708357
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d0a62d3c-b79e-47e4-929e-40ef3cffa037
    internal-label: Communication channels
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
subfeature_v2:
  - id: bd995268-c4fc-41c8-8f09-eb370effe46e
    internal-label: Inbox channel
  - id: cf64c7f6-7428-4ae5-b158-8df9771f38f4
    internal-label: Channel configurations
  - id: 3c5473a1-8c61-58ed-83fe-e928ccbe0743
    internal-label: Channel Configuration
  - id: bc543dba-f0db-4234-b5da-877a5c1664e2
    internal-label: Content cards
role_v2:
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
---
# Configure Inbox {#inbox-configuration}

>[!BEGINSHADEBOX]

**On this page:** Define an Inbox channel configuration that sets consent, optional access labels, and where the inbox appears on the web or in your iOS or Android app, so you can deliver Content card experiences through the inbox.

>[!ENDSHADEBOX]

Before you can deliver Content card experiences through the Inbox, you must define an **Inbox** channel configuration in **[!UICONTROL Channel configurations]**. That configuration ties the surface to consent, optional access labels, and where the experience appears on the web or in your iOS or Android app. Follow the steps below to create a configuration:

1. Access the **[!UICONTROL Channels]** > **[!UICONTROL General settings]** > **[!UICONTROL Channel configurations]** menu, then click **[!UICONTROL Create channel configuration]**.

    ![Create channel configuration button in the Channel configurations list](assets/inbox-configuration-1.png)

1. Enter a name and a description (optional) for the configuration.

    >[!NOTE]
    >
    > Names must begin with a letter (A-Z). It can only contain alpha-numeric characters. You can also use underscore `_`, dot`.` and hyphen `-` characters.

1. To assign custom or core data usage labels to the configuration, you can select **[!UICONTROL Manage access]**. [Learn more about Object Level Access Control (OLAC)](../administration/object-based-access.md).

1. Select **[!UICONTROL Inbox]** channel.

    ![Select channel field with Inbox selected in Create channel configuration](assets/inbox-configuration-2.png)

1. Select **[!UICONTROL Marketing action]**(s) to associate consent policies to the messages using this configuration. All consent policies associated with the marketing action are leveraged in order to respect the preferences of your customers. [Learn more](../action/consent.md#surface-marketing-actions)

1. Select the platform for which the Inbox experience will be applied.

    ![Platform options in the Inbox settings of a channel configuration](assets/inbox-configuration-3.png)

1. For Web:

    * In **[!UICONTROL Page URL]**, enter or select the URL of the page where the inbox should appear. Use this when the experience is limited to one page.

    * In **[!UICONTROL Location on page]**, define the in-page placement, for example, the region or identifier your site uses for the inbox surface. [Learn more](../web/web-configuration.md)

        ![Web settings in the Inbox channel configuration](assets/inbox-configuration-4.png)

1. For iOS and Android:

    * In **[!UICONTROL App id]**, enter or select the identifier for your app so the configuration applies to the correct iOS or Android build.

    * In **[!UICONTROL Location or path inside the app]**, specify the screen, route, or container where users should open the inbox.

1. Submit your changes.

You can now select your configuration when creating your Inbox experience. 

➡️ [Follow the steps detailed in this page](inbox-create.md)

{{$include /help/_includes/do-not-localize/inbox/ai-augmented-inbox-configuration.md}}
