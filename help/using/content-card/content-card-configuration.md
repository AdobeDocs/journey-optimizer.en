---
title: Content cards configuration
description: Content cards channel configuration
feature: Channel Configuration, Content Cards
topic: Content Management
role: Admin
level: Experienced
exl-id: 50e47e83-4b9e-4088-aa09-dea76393c035
TQID: 'https://experienceleague.adobe.com/KOutfuUl1fd2E05oybYS3FTAqhoAtfMbqAaW4LatFY4'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
  - id: d0a62d3c-b79e-47e4-929e-40ef3cffa037
    internal-label: Communication channels
subfeature_v2:
  - id: cf64c7f6-7428-4ae5-b158-8df9771f38f4
    internal-label: Channel configurations
  - id: bc543dba-f0db-4234-b5da-877a5c1664e2
    internal-label: Content cards
  - id: cc5c44e2-54a1-4927-b794-442cd87d8f74
    internal-label: In App channel
  - id: 3c5473a1-8c61-58ed-83fe-e928ccbe0743
    internal-label: Channel Configuration
role_v2:
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: f4e6943a-c91a-4134-a2c7-f4f20cfff2f0
    internal-label: Privacy
---
# Configure Content cards {#content-card-configuration}

>[!BEGINSHADEBOX]

**On this page:** Create a Content card channel configuration and define its surface so you can deliver content cards to the right web or app location.

>[!ENDSHADEBOX]

## What is a configuration? {#surface-definition}

A **content card experience configuration** is any entity designed for user or system interaction, which is uniquely identified by a **URI**.

In other words, a surface can be seen as a container at any level of hierarchy with an entity (touchpoint) that exists.

* It can be a web page, a mobile app, a desktop app, a specific content location within a larger entity (for example a `div`), or a non-standard display pattern (for example, a kiosk or a desktop app banner).

* It can also extend to specific pieces of content containers for non-display or abstracted-display purposes (for example, JSON blobs delivered to services).

* It can also be a wildcard surface that matches a variety of client-surface definitions (for example, a hero image location on every page of your website could translate in a surface URI like: web://mydomain.com/*#hero_image).

Basically a surface URI is composed of multiple sections:

1. **Type**: web, mobileapp, atm, kiosk, tvcd, service, etc.
1. **Property**: page URL or app bundle
1. **Container**: location on the page/app activity 

The tables below list some surface URI definition examples for various devices.

**Web and mobile**

| Type | URI | Description |
| --------- | ----------- | ------- |
| Web | `web://domain.com/path/page.html#element` | Represents an individual element within a specific page of a specific domain, where an element can be a label like in the following examples: hero_banner, top_nav, menu, footer, etc. |
| iOS app | `mobileapp://com.vendor.bundle/activity#element` | Represents a specific element within a native app activity, such as a button or other view element. |
| Android app | `mobileapp://com.vendor.bundle/#element` | Represents a specific element within a native app. |

**Other device types**

| Type | URI | Description |
| --------- | ----------- | ------- |
| Desktop | `desktop://com.vendor.bundle/#element` | Represents a specific element within an application, such as a button, menu, hero banner, etc. |
| TV app | `tvcd://com.vendor.bundle/#element` | Represents a specific element within a smart TV or TV connected device app - bundle ID. |
| Service | `service://servicename/#element` | Represents a server-side process or other manual entity. |
| Kiosk | `kiosk://location/screen#element` | Example of potential additional surface types that can be added easily. |
| ATM | `atm://location/screen#element` | Example of potential additional surface types that can be added easily. |

**Wildcard surfaces**

| Type | URI | Description |
| --------- | ----------- | ------- |
| Wildcard web | `wildcard:web://domain.com/*#element` | Wildcard surface - represents an individual element in each of the pages under a specific domain. |
| Wildcard web | `wildcard:web://*domain.com/*#element` | Wildcard surface - represents an individual element in each of the pages under all domains that end with "domain.com". |

## Create a content card configuration {#create-config}

To create a channel configuration for your content cards, follow these steps:

1. Access the **[!UICONTROL Channels]** > **[!UICONTROL General settings]** > **[!UICONTROL Channel configurations]** menu, then click **[!UICONTROL Create channel configuration]**.

    ![Create channel configuration button on the Channel configurations page](assets/content_card_config_1.png)

1. Enter a name and a description (optional) for the configuration.

    >[!NOTE]
    >
    > Names must begin with a letter (A-Z). They can only contain alpha-numeric characters. You can also use underscore `_`, dot `.` and hyphen `-` characters.

1. To assign custom or core data usage labels to the configuration, you can select **[!UICONTROL Manage access]**. [Learn more about Object Level Access Control (OLAC)](../administration/object-based-access.md).

1. Select **[!UICONTROL Content card]** channel.

    ![Content Cards option in the Select channel dropdown of a channel configuration](assets/content_card_config_2.png)

1. Select **[!UICONTROL Marketing action]**(s) to associate consent policies to the messages using this configuration. All consent policies associated with the marketing action are leveraged in order to respect the preferences of your customers. [Learn more](../action/consent.md#surface-marketing-actions)

1. Select the platform for which the content card experience will be applied.

    ![Platform field in the Content cards settings section](assets/content_card_config_3.png)

1. For Web:

    * Specify a **[!UICONTROL Page URL]** to apply changes to a single page exclusively.

    * Or create a **[!UICONTROL Pages matching rule]** to target multiple URLs that match the specified rule. For instance, this could be used to apply changes universally across a website, such as updating a hero banner across all pages or adding a top image to display on every product page. [Learn more](../web/web-configuration.md)

1. For iOS and Android:

    * Enter or select your **[!UICONTROL App id]**, **[!UICONTROL Location or path inside the app]** and **[!UICONTROL Preview URL]**.

    >[!IMPORTANT]
    >
    >The **[!UICONTROL Location or path inside the app]** value must match the location string your app passes to the Mobile SDK when it requests content cards (for example, in the `updatePropositionsForSurfaces` call). The SDK combines this string with your app bundle ID to build the surface URI, such as `mobileapp://com.vendor.bundle/#home_banner`. Journey Optimizer delivers the card only if both surface URIs match.

1. Submit your changes.

You can now select your configuration when creating your Content card experience.

{{$include /help/_includes/do-not-localize/content-card/ai-augmented-content-card-configuration.md}}
