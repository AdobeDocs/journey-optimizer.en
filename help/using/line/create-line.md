---
solution: Journey Optimizer
product: journey optimizer
title: Create a LINE message
description: Learn how to create a LINE message in Journey Optimizer
feature: Line
topic: Content Management
role: User
level: Beginner
exl-id: a93d4dc9-f0e9-400c-b9a4-6cdac84390fd
TQID: https://experienceleague.adobe.com/OgI9e9LWYpO8nXHQXoDK-y0ys-EpHJzaFRHx9V9pAus
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d0a62d3c-b79e-47e4-929e-40ef3cffa037
    internal-label: Communication channels
subfeature_v2:
  - id: e09fc1e6-407c-418f-adc5-e2ffe8b8986e
    internal-label: LINE channel
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
---
# Create a LINE message {#create-line}

>[!BEGINSHADEBOX]

**On this page:** Add a LINE action to a journey or campaign and build personalized content, from text and stickers to images, videos, locations, and Flex Messages, so you can engage customers on LINE.

>[!ENDSHADEBOX]

## Add a LINE message {#create-line-journey-campaign}

>[!CONTEXTUALHELP]
>id="ajo_journey_action_line"
>title="LINE action"
>abstract="A LINE channel action sends a LINE message to profiles when they reach this step of the journey. The label identifies the activity in the journey canvas, and the action references a LINE configuration that defines the content delivered. The **Optimization** section can include content experiments or targeting rules, the **Multilingual** section can deliver content in multiple languages, and the **Timeout or error** section can define an alternative path if the action fails."
>additional-url="https://experienceleague.adobe.com/en/docs/journey-optimizer/using/orchestrate-journeys/about-journey-building/journey-action#add-action" text="Get started with channel actions"

Browse the tabs below to learn how to add a LINE message in a campaign or a journey.

>[!BEGINTABS]

>[!TAB Add a LINE message to a Journey]

1. Open your journey, then drag and drop an **[!UICONTROL Action]** activity from the **[!UICONTROL Actions]** section of the palette. Learn more about the [Action activity](../building-journeys/journey-action.md).

1. Select **[!UICONTROL LINE]** as the action type.

    ![](assets/jo-line-1.png)

1. Provide basic information on your message (label, description, category), then choose the message configuration to use.

    For more information on how to configure a journey, refer to [this page](../building-journeys/journey-gs.md).

    The **[!UICONTROL configuration]** field is pre-filled, by default, with the last configuration used for that channel by the user.

You can now start designing the content of your LINE message from the **[!UICONTROL Edit content]** button, as detailed below.

>[!TAB Add a LINE message to a Campaign]

1. Access the **[!UICONTROL Campaigns]** menu, then click **[!UICONTROL Create campaign]**.

1. Select the type of campaign that you want to execute:

    * **Scheduled - Marketing**: execute the campaign immediately or on a specified date. Scheduled campaigns are aimed at sending marketing messages. They are configured and executed from the user interface.

    * **API-triggered - Marketing/Transactional**: execute the campaign using an API call. API-triggered campaigns are aimed at sending either marketing, or transactional messages, i.e. messages sent out following an action performed by an individual: password reset, cart purchase etc.

1. From the **[!UICONTROL Properties]** section, edit your Campaign's **[!UICONTROL Title]** and **[!UICONTROL Description]**.

1. Click the **[!UICONTROL Select audience]** button to define the audience to target from the list of available Adobe Experience Platform audiences. [Learn more](../audience/about-audiences.md).

1. In the **[!UICONTROL Identity namespace]** field, choose the namespace to use in order to identify the individuals from the selected audience. [Learn more](../event/about-creating.md#select-the-namespace).

1. In the **[!UICONTROL Actions]** section, choose the **[!UICONTROL LINE]** and select or create a new configuration.

    Learn more about LINE configuration in [this page](line-configuration.md).

    ![](assets/campaign-line-1.png)

1. Click **[!UICONTROL Create experiment]** to start configuring your content experiment and create treatments to measure their performance and identify the best option for your target audience. [Learn more](../content-management/content-experiment.md).

1. In the **[!UICONTROL Actions tracking]** section, specify if you want to track clicks on links in your LINE message.

1. Campaigns are designed to be executed on a specific date or on a recurring frequency. Learn how to configure the **[!UICONTROL Schedule]** of your campaign in [this section](../campaigns/create-campaign.md#schedule). 

1. From the **[!UICONTROL Action triggers]** menu, choose the **[!UICONTROL Frequency]** of your LINE message. [Learn more](../campaigns/campaign-schedule.md)

    * Once
    * Daily
    * Weekly
    * Monthly
    
You can now start designing the content of your LINE message from the **[!UICONTROL Edit content]** button, as detailed below.

>[!ENDTABS]

## Define your LINE content {#line-content}

Adobe Journey Optimizer supports the following message types for LINE:

* **Text**: Send plain or formatted text messages.
* **Stickers**: Incorporate LINE's native stickers to add character and expressiveness.
* **Images**: Attach images to enhance visual appeal.
* **Videos**: Share video content for dynamic communication.
* **Locations**: Send location information with maps.
* **Templates**: Utilize predefined templates for consistent messaging.
* **Flex Messages**: Create complex layouts with rich content using JSON-based Flex Messages.

These message types can be configured by editing the JSON content directly, allowing for dynamic and personalized messaging strategies.

To configure your LINE content, follow the steps below. 

1. From the journey or campaign configuration screen, click the **[!UICONTROL Edit content]** button to configure the LINE message content.

1. Click **[!UICONTROL Edit code]** to edit JSON content.

    ![](assets/campaign-line-2.png)

1. Use the personalization editor to define content, add personalization and dynamic content. You can use any attribute, such as the profile name or city for example. You can also define conditional rules. Browse to the following pages to learn more about [personalization](../personalization/personalize.md) and [dynamic content](../personalization/get-started-dynamic-content.md) in the personalization editor.

1. Click **[!UICONTROL Save and close]** and check your message in the preview.

    ![](assets/campaign-line-3.png)

1. Use **[!UICONTROL Simulate content]** to preview your LINE message content and personalized content. [Learn more](send-line.md)

Once you have performed your tests and validated the content, you can send your LINE message to your audience. These steps are detailed in [this page](send-line.md).

Once sent, you can measure the impact of your LINE message within the Campaign or Journey reports. For more on reporting, refer to [this section](../reports/campaign-global-report-cja.md).

{{$include /help/_includes/do-not-localize/line/ai-augmented-create-line.md}}
