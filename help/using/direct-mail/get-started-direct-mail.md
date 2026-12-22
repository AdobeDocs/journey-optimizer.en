---
solution: Journey Optimizer
product: journey optimizer
title: Get started with direct mail
description: Learn how to create a direct mail message in Journey Optimizer
feature: Direct Mail
topic: Content Management
role: User
level: Beginner
keywords: direct mail, message, campaign
exl-id: bb52f400-6289-4a7f-a34f-98eb5d27c76a
TQID: 'https://experienceleague.adobe.com/Gmtr-7HW70-cg7va8iHfR5xKdYts-ZdDCm6CeQHJ0tg'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d0a62d3c-b79e-47e4-929e-40ef3cffa037
    internal-label: Communication channels
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
subfeature_v2:
  - id: b3a93754-a8b8-46eb-9421-7eccaeeb3dff
    internal-label: Best practices
  - id: cb1f1586-9fb4-4de2-8332-02cebb88d42d
    internal-label: Direct mail
  - id: e30b0a1a-b594-47b8-af94-1e3a2be6df11
    internal-label: Get started
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
---
# Get started with direct mail {#create-direct}

>[!BEGINSHADEBOX]

**On this page:** Understand how the direct mail channel works so you can generate the extraction files that third-party providers use to send physical mail to your customers.

>[!ENDSHADEBOX]

Direct mail is an offline channel that allows you to personalize and generate the extraction files required by third-party direct mail providers to send mail to your customers.

When creating a direct mail campaign or journey, Journey Optimizer automatically generates a file containing all the targeted profiles and selected data, such as postal addresses and profile attributes. This file is sent to the server of your choice so that it is accessible by your chosen third-party direct mail provider, who will handle the actual mailing process for you.

You will need to work with your chosen third-party direct mail provider to obtain any required consents from you customers, if applicable, so that your customers can receive mail from you.

Your use of mailing services is subject to additional terms and conditions from the applicable third-party direct mail provider.  Adobe does not control and is not responsible for your use of third-party products. For any issues or requests for assistance related to the mailing of your direct mail campaign, contact your chosen third-party direct mail provider.

## Before you start {#before-you-start}

Before you create direct mail messages, configure [file routing and a direct mail channel configuration](direct-mail-configuration.md). You also need audiences and profile data (such as postal addresses) in Adobe Experience Platform.

The main steps to send direct mail messages are as follows:

![Direct mail creation workflow from configuration to delivery](assets/dm-creation-process.png)

>[!AVAILABILITY]
>
>Direct mail messages can be created in the context of journeys and campaigns. They are not available for use in API-triggered campaigns. For the full list of channels by journey and campaign type, refer to [Channels in journeys & campaigns](../channels/gs-channels.md#channels).

![Animated overview of the direct mail channel in Journey Optimizer](../rn/assets/do-not-localize/gif-dm.gif)

## Additional resources {#additional-resources}

* **[Create direct mail](create-direct-mail.md)** - Learn how to create direct mail deliveries and configure extraction files for offline channels.
* **[Configure direct mail channel](direct-mail-configuration.md)** - Set up direct mail surfaces and file routing configurations.
* **[Batch decisioning in direct mail](../experience-decisioning/batch-decisioning-direct-mail.md)** - Use decisioning to personalize extraction files for direct mail or to export decisioning data for downstream systems.
* **[Test and send direct mail](test-send-direct-mail.md)** - Learn how to test, validate, and publish your direct mail deliveries.
* **[Direct mail tutorials](https://experienceleague.adobe.com/en/docs/journey-optimizer-learn/tutorials/channels/direct-mail-channel/direct-mail){target="_blank"}** - Explore step-by-step video tutorials on direct mail features and best practices.

## How-to video {#how-to-video}

Learn how to leverage the Direct Mail channel in Adobe Journey Optimizer to automate and schedule direct mail deliveries within your journeys.

+++ See video

>[!VIDEO](https://video.tv.adobe.com/v/3479162?quality=12)

+++

For a written walkthrough of the same steps, see the [direct mail channel tutorials](https://experienceleague.adobe.com/en/docs/journey-optimizer-learn/tutorials/channels/direct-mail-channel/direct-mail){target="_blank"}.

For common questions about direct mail, see the [Additional resources](#additional-resources) section above.

{{$include /help/_includes/do-not-localize/direct-mail/ai-augmented-get-started-direct-mail.md}}
