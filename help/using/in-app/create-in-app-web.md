---
title: Configure the Web In-app channel
description: Learn how to Configure the Web In-app channel in Data collection
feature: In App
topic: Content Management
role: User
level: Beginner
keywords: in-app, message, creation, start
exl-id: 5a67177e-a7cf-41a8-9e7d-37f7fe3d34dc
TQID: https://experienceleague.adobe.com/zx6HVM0XO9qNBejwUIkpb257rr7bkt9ThZ1MLAAuPSY
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d0a62d3c-b79e-47e4-929e-40ef3cffa037
    internal-label: Communication channels
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
subfeature_v2:
  - id: cc5c44e2-54a1-4927-b794-442cd87d8f74
    internal-label: In App channel
  - id: c96d2aa5-76a2-443d-8d23-5de95577c909
    internal-label: Mobile SDK
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: d3cdead0-685a-4489-9250-4bb709942f66
    internal-label: Data collection
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
---
# Create a Web In-app message {#create-in-app-web}

>[!BEGINSHADEBOX]

**On this page:** Learn how to create a Web In-app message campaign in Adobe Journey Optimizer, from configuring the channel to defining the audience, triggers, and content.

>[!ENDSHADEBOX]

## Configure the Web In-app channel {#configure-web-inapp}

To set up your Web In-app channel, follow the steps below:

* Install the Web SDK tag extension to support Web In-app Messaging. [Learn more](https://experienceleague.adobe.com/docs/experience-platform/tags/extensions/client/web-sdk/web-sdk-extension-configuration.html){target="_blank"}

* Customize your triggers. Web In-app Messaging supports two types of triggers: Sent data to Platform and Manual triggers. [Learn more](https://experienceleague.adobe.com/docs/experience-platform/edge/personalization/ajo/web-in-app-messaging.html){target="_blank"}

* Create your Web In-app configuration. [Learn more](inapp-configuration.md)

## Create your Web In-app message campaign {#create-inapp-web-campaign}

To create a campaign that delivers an in-app message on your website, follow these steps:

1. Access the **[!UICONTROL Campaigns]** menu, then click **[!UICONTROL Create campaign]**.

1. Select the **Scheduled - Marketing** campaign type. Learn more about campaign types on [this page](../campaigns/get-started-with-campaigns.md#campaign-types).

1. From the **[!UICONTROL Actions]** drop-down, choose the **[!UICONTROL In-app message]**. 

    ![In-app message option in the Add action drop-down on the campaign Actions tab](assets/in_app_web_surface_1.png)

1. Choose or create your Web In-app configuration. [Learn more](inapp-configuration.md#channel-prerequisites)

## Define your Web In-app message campaign {#configure-inapp}

To define the campaign's properties and configure its web in-app message, follow these steps:

1. From the **[!UICONTROL Properties]** section, enter the **[!UICONTROL Title]** and the **[!UICONTROL Description]**.

1. To assign custom or core data usage labels to the In-app message, select **[!UICONTROL Manage access]**. [Learn more](../administration/object-based-access.md).

1. From the **[!UICONTROL Audience]** tab, click the **[!UICONTROL Select audience]** button to define the audience to target from the list of available Adobe Experience Platform audiences. [Learn more](../audience/about-audiences.md).

    ![Select audience button on the Audience tab of the campaign](assets/in_app_web_surface_5.png)

    >[!CAUTION]
    >
    >Custom upload (CSV) audiences are not supported for in-app messages. [Learn more](../audience/target-audiences.md#guardrails)
    
1. In the **[!UICONTROL Identity namespace]** field, choose the namespace to use in order to identify the individuals from the selected audience. [Learn more](../event/about-creating.md#select-the-namespace).

1. In the **[!UICONTROL Action]** menu, you can find the settings previously configured as **[!UICONTROL App configuration]**. You can make changes here if necessary or update your rule by clicking **[!UICONTROL Edit Rule]**.

1. Click **[!UICONTROL Create experiment]** to start configuring your content experiment and create treatments to measure their performance and identify the best option for your target audience. [Learn more](../content-management/content-experiment.md)

1. Click **[!UICONTROL Edit triggers]** to choose the event(s) and criteria that will trigger your message. Rule builders enable users to specify criteria and values that, when met, trigger a set of actions, such as sending an in-app message.

    1. Click the event drop-down to change your Trigger if needed.

        +++See available Triggers.
        
        | Package | Trigger | Definition |
        |---|---|---|
        | Platform | Sent data to Platform | Triggered when the website issues an Experience Event to send data to Adobe Experience Platform. Usually the [sendEvent](https://experienceleague.adobe.com/en/docs/experience-platform/web-sdk/commands/sendevent/overview){target="_blank"} command from the Web SDK.|
        | Manual | Manual trigger | Two associated data elements: a key, which is a constant that defines the data set (e.g., gender, color, price), and a value, which is a variable that belongs to the set (e.g., male/female, green, 100). |

        +++

    1. Click **[!UICONTROL Add condition]** if you want the trigger to consider multiple events or criteria.

    1. Choose the **[!UICONTROL Or]** condition if you want to add more **[!UICONTROL Triggers]** to further expand your rule.

        ![In-app message trigger with two triggers joined by the Or condition](assets/in_app_web_surface_8.png)

    1. Choose the **[!UICONTROL And]** condition if you want to add a custom **[!UICONTROL Trait]** and better fine-tune your rule.

        +++See available Traits.
        
        | Package | Trait | Definition |
        |---|---|---|
        | Platform | XDM event type | Triggered when the specified Event type is met. |
        | Platform | XDM value | Triggered when the specified XDM value is met.|
        
        +++

        ![In-app message trigger with an And condition on an XDM event type](assets/in_app_web_surface_9.png)

    1. Click **[!UICONTROL Make group]** to group triggers together.

1. Choose the frequency of your trigger when your In-app message is active. The following options are available:

    * **[!UICONTROL Everytime]**: Always show the message when the events selected in the **[!UICONTROL Show message if]** section occur.
    * **[!UICONTROL Once]**: Only show this message the first time the events selected in the **[!UICONTROL Show message if]** section occur.
    * **[!UICONTROL Until click through]**: Show this message when the events selected in the **[!UICONTROL Show message if]** section occur until an interact event is sent by the SDK with an action of "clicked".
    * **[!UICONTROL X number of times]**: Show this message X times.

1. If needed, choose which **[!UICONTROL Day of the week]** or **[!UICONTROL Time of day]** the In-app message will be displayed.

1. From the **[!UICONTROL Schedule]** tab, Campaigns are designed to be executed on a specific date or on a recurring frequency. Learn how to configure the **[!UICONTROL Schedule]** of your campaign in [this section](../campaigns/create-campaign.md#schedule). 

    ![Schedule tab of the campaign with start and end settings](assets/in_app_web_surface_6.png)

1. Access the **[!UICONTROL Content]** tab to start designing your Web In-app message. [Learn more](design-in-app.md)

    ![Content tab of the campaign opened to design the Web In-app message](assets/in_app_web_surface_7.png)

**Related topics:**

* [Test and send your In-app message](send-in-app.md)
* [In-app report](../reports/campaign-global-report-cja-inapp.md)
* [In-app configuration](inapp-configuration.md)

{{$include /help/_includes/do-not-localize/in-app/ai-augmented-create-in-app-web.md}}
