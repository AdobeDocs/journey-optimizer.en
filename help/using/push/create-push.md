---
solution: Journey Optimizer
product: journey optimizer
title: Configure a push notification
description: Learn how to create a push notification in Journey Optimizer
feature: Push
topic: Content Management
role: User
level: Beginner
exl-id: 2ebbcd7d-dcfc-4528-974d-6230fc0dca3d
TQID: 'https://experienceleague.adobe.com/BK2V-ZJRK8UXekZpzOal7uG4Lx4rAMsPL9n4a3--63w'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d0a62d3c-b79e-47e4-929e-40ef3cffa037
    internal-label: Communication channels
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
  - id: 66e1fd99-672d-5d64-aa58-eca107f0fbae
    internal-label: Push
subfeature_v2:
  - id: c96d2aa5-76a2-443d-8d23-5de95577c909
    internal-label: Mobile SDK
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: cdd65e7e-8839-44a2-bc21-0e03623b5dd1
    internal-label: Optimization
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
---
# Create a push notification {#create-push-notification}

>[!BEGINSHADEBOX]

**On this page:** Learn how to create a push notification within a journey or campaign for mobile and web, including using rapid delivery mode for high-volume sending.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_journey_action_push"
>title="Push notification action"
>abstract="A push notification channel action sends a push notification to profiles when they reach this step of the journey. The label identifies the activity in the journey canvas, and the action references a push configuration that defines the content delivered. The **Optimization** section can include content experiments or targeting rules, the **Multilingual** section can deliver content in multiple languages, and the **Timeout or error** section can define an alternative path if the action fails."
>additional-url="https://experienceleague.adobe.com/en/docs/journey-optimizer/using/orchestrate-journeys/about-journey-building/journey-action#add-action" text="Get started with channel actions"


>[!CONTEXTUALHELP]
>id="ajo_message_push"
>title="Push message creation"
>abstract="Add your push message and start personalizing it with the personalization editor."

You can create push notifications for mobile devices (iOS and Android) and web browsers. This page guides you through the process of setting up a push notification in a journey or campaign.

## Create the push notification in a journey or campaign {#create}

To create a push notification, follow the steps below:

>[!BEGINTABS]

>[!TAB Add a Push to a Journey]

To add a push notification to a journey, follow these steps:

1. Open your journey then add an **[!UICONTROL Action]** activity. Learn more about the [Action activity](../building-journeys/journey-action.md).

    >[!IMPORTANT]
    >
    >Legacy native channel activities (Email, Push, Mobile message, In-app, Web, Code-based experience, and Content Card) are deprecated as of the March 2026 release. Existing journeys using these activities continue to work without any changes—no migration is required.

1. Select **[!UICONTROL Push]** as the action type.

    ![Select action type dialog with Push selected](assets/push_create_1.png)

1. Enter a **[!UICONTROL Label]** to identify your action in the journey canvas.

1. Click the **[!UICONTROL Configure action]** button.

1. You are directed to the **[!UICONTROL Actions]** tab. From there, select or create the push configuration to use. [Learn more](push-configuration.md)

    ![Push notification channel configuration field in the journey action Actions tab](assets/push_create_2.png)

1. Additionally:

    * You can apply capping rules to your push action by selecting a rule set in the **[!UICONTROL Business rules]** drop-down list. [Learn more](../conflict-prioritization/channel-capping.md)

    * You can use the **[!DNL Send time optimization]** option to predict the best time to send the message to maximize engagement based on historical open and click rates. [Learn how](../building-journeys/send-time-optimization.md)

1. Use the **[!UICONTROL Rapid delivery mode]** to send your push notification in large volumes. [Learn how](#rapid-delivery)

1. Select the **[!UICONTROL Edit content]** button and create your content as desired. [Learn more](design-push.md)

1. Once your message content has been defined, you can use test profiles or sample input data uploaded from a CSV / JSON file, or added manually to preview its content. [Learn how](send-push.md)

1. Go back to the journey canvas. If necessary, complete your journey flow by dragging and dropping additional actions or events. [Learn more](../building-journeys/about-journey-activities.md)

    >[!NOTE]
    >
    >To track the behavior of your recipients through push openings and/or interactions, make sure that the dedicated options in the tracking section are enabled in the [email activity](../building-journeys/journey-action.md).

For more information on how to create, configure and publish a journey, refer to [this page](../building-journeys/journey-gs.md).

>[!TAB Add a Push to a Campaign]

To create a campaign that sends a push notification, follow these steps:

1. Access the **[!UICONTROL Campaigns]** menu, then click **[!UICONTROL Create campaign]**.

1. Select the type of campaign that you want to execute:

    * **Scheduled - Marketing**: execute the campaign immediately or on a specified date. Scheduled campaigns are aimed at sending marketing messages. They are configured and executed from the user interface.

    * **API-triggered - Marketing/Transactional**: execute the campaign using an API call. API-triggered campaigns are aimed at sending either marketing, or transactional messages, i.e. messages sent out following an action performed by an individual: password reset, cart purchase etc.

1. From the **[!UICONTROL Properties]** section, edit your Campaign's **[!UICONTROL Title]** and **[!UICONTROL Description]**.

1. Click the **[!UICONTROL Select audience]** button to define the audience to target from the list of available Adobe Experience Platform audiences. [Learn more](../audience/about-audiences.md).

1. In the **[!UICONTROL Identity namespace]** field, choose the namespace to use in order to identify the individuals from the selected audience. [Learn more](../event/about-creating.md#select-the-namespace).

1. In the **[!UICONTROL Actions]** section, choose the **[!UICONTROL Push notification]** and select or create a new configuration.

    Learn more about Push configuration for mobile on [this page](push-configuration.md) and for web on [this page](push-configuration-web.md).

    ![Push notification channel configuration field in the campaign Actions tab](assets/push_create_3.png)

1. Click **[!UICONTROL Create experiment]** to start configuring your content experiment and create treatments to measure their performance and identify the best option for your target audience. [Learn more](../content-management/content-experiment.md)

1. From the **[!UICONTROL Schedule]** tab, Campaigns are designed to be executed on a specific date or on a recurring frequency. Learn how to configure the **[!UICONTROL Schedule]** of your campaign in [this section](../campaigns/create-campaign.md#schedule). 

1. From the **[!UICONTROL Action triggers]** menu, choose the **[!UICONTROL Frequency]** of your push notification:

    * Once
    * Daily
    * Weekly
    * Monthly

1. Access the **[!UICONTROL Content]** tab to start designing your push content. [Design a push notification](design-push.md)

1. Once your message content has been defined, you can use test profiles or sample input data uploaded from a CSV / JSON file, or added manually to preview its content. [Learn how](send-push.md)

1. When your push is ready, complete the configuration of your [campaign](../campaigns/create-campaign.md) to send it.

    To track the behavior of your recipients through push openings and/or interactions, make sure that the dedicated options in the tracking section are enabled in the [campaign](../campaigns/create-campaign.md).

For more information on how to create, configure and activate a campaign, refer to [this page](../campaigns/get-started-with-campaigns.md).

>[!ENDTABS]

**Related topics**

* [Configure push channel](push-gs.md)
* [Add a message in a journey](../building-journeys/journey-action.md)

## Rapid delivery mode {#rapid-delivery}

>[!CONTEXTUALHELP]
>id="ajo_campaigns_rapid_delivery"
>title="Rapid delivery mode"
>abstract="Rapid delivery mode lets you perform high speed message sending on Push channel to an audience size of under 30M."

Rapid delivery mode is a [!DNL Journey Optimizer] add-on that allows very fast push message sending in large volumes through campaigns.

Rapid delivery is used when delay in message delivery is business-critical, when you want to send an urgent push alert on mobile phones, for example breaking news to users who have installed your news channel app.

For more information on performances when using Rapid delivery mode, refer to [Adobe Journey Optimizer product description](https://helpx.adobe.com/legal/product-descriptions/adobe-journey-optimizer.html){target="_blank"}.

### Prerequisites {#prerequisites}

Rapid delivery messaging comes with the following requirements:

* Rapid delivery is available for **[!UICONTROL Scheduled]** campaigns only, and is not available for API-triggered campaigns,
* No personalization is allowed in the push message,
* The target audience must contain less than 30M profiles,
* You can execute up to 5 campaigns simultaneously using the Rapid delivery mode.

### Activate Rapid delivery mode

To enable Rapid delivery mode for your push notification campaign, follow these steps:

1. Create a push notification campaign and toggle on the **[!UICONTROL Rapid delivery]** option.

    ![Rapid delivery mode toggle turned on in the campaign Actions tab](assets/create-campaign-burst.png)

1. Configure the message content and select the audience to target. [Learn how to create a campaign](#create)
    
    >[!IMPORTANT]
    >
    >Ensure that the message content does not include any personalization, and that the audience contains less than 30M profiles.

1. Review and activate your campaign as usual. Note that, in test mode, messages are not sent via the Rapid delivery mode.

{{$include /help/_includes/do-not-localize/push/ai-augmented-create-push.md}}
