---
solution: Journey Optimizer
product: journey optimizer
title: Configure the LINE channel
description: Learn how to configure your environment to send LINE messages with Journey Optimizer
feature: Line, Channel Configuration
role: Admin
level: Intermediate
exl-id: 8ad0e57b-6bdc-43b0-9511-31e2ac1be1f9
TQID: 'https://experienceleague.adobe.com/yDRCVzfdPGXisgxJ59UT8HYsdXI82H07Ol--YP7wmE0'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d0a62d3c-b79e-47e4-929e-40ef3cffa037
    internal-label: Communication channels
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
subfeature_v2:
  - id: e09fc1e6-407c-418f-adc5-e2ffe8b8986e
    internal-label: LINE channel
  - id: cf64c7f6-7428-4ae5-b158-8df9771f38f4
    internal-label: Channel configurations
  - id: 3c5473a1-8c61-58ed-83fe-e928ccbe0743
    internal-label: Channel Configuration
role_v2:
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: f4e6943a-c91a-4134-a2c7-f4f20cfff2f0
    internal-label: Privacy
---
# Configure the LINE channel {#line-configuration}

>[!BEGINSHADEBOX]

**On this page:** Set up a LINE channel configuration, from the interface or the API, so Adobe Journey Optimizer can authenticate with the LINE Messaging API and send messages to your customers.

>[!ENDSHADEBOX]

1. Access the **[!UICONTROL Channels]** > **[!UICONTROL General settings]** > **[!UICONTROL Channel configurations]** menu, then click **[!UICONTROL Create channel configuration]**.

    ![Create channel configuration button in the Channel configurations list](assets/line-config-1.png)

1. Enter a name and a description (optional) for the configuration, then select the channel to configure.

    >[!NOTE]
    >
    > Names must begin with a letter (A-Z). They can only contain alpha-numeric characters. You can also use underscore `_`, dot `.` and hyphen `-` characters.

1. To assign custom or core data usage labels to the configuration, you can select **[!UICONTROL Manage access]**. [Learn more on Object Level Access Control (OLAC)](../administration/object-based-access.md).

1. Select **LINE** channel.

    ![Select channel field with LINE selected in Create channel configuration](assets/line-config-2.png)

1. Select **[!UICONTROL Marketing action]**(s) to associate consent policies to the messages using this configuration. All consent policies associated with the marketing action are leveraged in order to respect the preferences of your customers. [Learn more](../action/consent.md#surface-marketing-actions)

1. Select the type of message for the configuration: 

    * **Marketing**: For promotional messages, such as weekly promotions for a retail store. These messages require user consent and should comply with LINE's policy regarding user opt-ins.
    * **Transactional**: For non-commercial messages, such as order confirmations, password reset notifications, or delivery updates. These messages can be sent even to users who have unsubscribed from marketing communications but are strictly limited to specific transactional contexts.

1. Select your **[!UICONTROL Channel settings]**.

    Reach out to your Adobe representative to set up your **[!UICONTROL Channel settings]**.

    ![LINE Settings section of the Create channel configuration screen](assets/line-config-2.png)

1. Select your **[!UICONTROL LINE user ID]** you want to map. This is the identifier used to link messages to individual users within your LINE channel.

    >[!NOTE]
    >
    >The LINE user ID you map here must already exist on your customers' [!DNL Real-Time Customer Profile]. Capture the LINE user ID (for example, through LINE Login or the LIFF SDK), ingest it into Adobe Experience Platform, and stitch it to a known identifier with Identity Service so that [!DNL Journey Optimizer] can reach the unified profile. [Learn more about identity in Journey Optimizer](../audience/get-started-identity.md).
    >
    >For an end-to-end example of unifying LINE user IDs with customer profiles using Identity Service, see the community article [Unifying LINE User IDs with Customer Profiles using AEP Identity Stitching](https://experienceleaguecommunities.adobe.com/adobe-journey-optimizer-15/unifying-line-user-ids-with-customer-profiles-in-adobe-journey-optimizer-using-aep-identity-stitching-248680){target="_blank"}.

1. Type in your **[!UICONTROL Sender Name]**, such as your brand's name.

1. Submit your changes.

You can now select your configuration when creating your LINE message.

## Configure the LINE Channel settings API {#line-api}

This API sets up channel settings that store the necessary authorization and configuration details for connecting to the LINE Messaging API. These settings enable Adobe Journey Optimizer to authenticate and send messages through LINE using the provided credentials.

**Endpoint**

```
POST https://platform.adobe.io/journey/imp/config/channel-settings
```

| Header Name | Description |
|-|-|
|Authorization| User token from your technical account|
|x-api-key| Client ID from Adobe Developer Console|
|x-gw-ims-org-id| Your IMS Organization ID|
|x-sandbox-name| Name of the sandbox where the API operations take place, for example `prod`|
|Content-Type| Must be application/json|


**Request Body**

```json
{
    "name": "your_defined_name",
    "channelRegistryId": "line",
    "channel": "line",
    "channelSettings": {
        "channelId": "your_line_channel_id",
        "channelSecret": "your_line_channel_secret"
    }
}
```

**Channel Settings Response**

```json
{
"id": "3603ed66-ae86-42b8-8a90-d4b4e54e7c3b",
"name": "your_defined_name",
"channelRegistryId": "line",
"channel": "line",
"channelSettings": {
    "channelId": "your_line_channel_id",
    "channelSecret": "your_line_channel_secret"
    },
    "channelPublicationId": "v1_line",
    "createdAt": "2025-07-30T12:00:00.000Z",
    "modifiedAt": "2025-07-30T12:00:00.000Z",
    "isFromLatestVersion": true,
    "_etag": "\"eab98d24-18af-48ae-90f9-e59d4f8cfb2b\""
}
```

{{$include /help/_includes/do-not-localize/line/ai-augmented-line-configuration.md}}
