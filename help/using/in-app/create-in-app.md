---
title: Create an In-app notification in Journey Optimizer
description: Learn how to create an In-app message in Journey Optimizer
feature: In App
topic: Content Management
role: User
level: Beginner
keywords: in-app, message, creation, start
exl-id: b3b79fe2-7db3-490d-9c3d-87267aa55eea
TQID: https://experienceleague.adobe.com/rCvifXOYsVI8eaUhNs-tjF-N50BakY-58rqGgTrYzpw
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
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
---
# Create an In-app message {#create-in-app}

>[!BEGINSHADEBOX]

**On this page:** Learn how to create an In-app message in Adobe Journey Optimizer and add it to a journey or a campaign, including configuring triggers and display frequency.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_inapp_reevaluate"
>title="Re-evaluate before display"
>abstract="Fetch latest campaign data from the server before showing this message to ensure content and targeting rules are up-to-date. When enabled, the SDK will verify the campaign is still active and check if targeting rules have been modified before displaying the message. This prevents users from seeing outdated content or messages from closed campaigns. Recommended for time-sensitive campaigns where content or audience targeting may change frequently."

>[!CONTEXTUALHELP]
>id="ajo_campaigns_inapp_triggers"
>title="Manage In-app Triggers"
>abstract="Efficiently control your Triggers by selecting the specific events and criteria that will activate your messages. With the Rule builder, users can define precise conditions and values. When these conditions are met, they initiate a series of actions, including the delivery of in-app messages."

>[!CONTEXTUALHELP]
>id="ajo_journey_action_in_app"
>title="In-app message action"
>abstract="An in-app message inbound action displays an in-app message to profiles when they reach this step of the journey. The label identifies the activity in the journey canvas, and the action references an in-app configuration that defines the content shown. The **Optimization** section can include content experiments or targeting rules. A **Wait** node is automatically inserted after this activity (3 days by default), giving profiles time to view the in-app message."
>additional-url="https://experienceleague.adobe.com/en/docs/journey-optimizer/using/orchestrate-journeys/about-journey-building/journey-action#add-action" text="Get started with channel actions"

You can add an In-app message in a campaign or in a journey. Follow the steps detailed below to create an In-app message in both contexts.

Note that In-app messages are not impacted by the user's choice to opt-in or opt-out of push notifications at the operating system.

>[!BEGINTABS]

>[!TAB Add an In-app message to a journey]

To add an In-app message in a journey, follow these steps:

1. Open your journey then add an **[!UICONTROL Action]** activity. Learn more about the [Action activity](../building-journeys/journey-action.md).

    >[!IMPORTANT]
    >
    >Legacy native channel activities (Email, Push, Mobile message, In-app, Web, Code-based experience, and Content Card) are deprecated as of the March 2026 release. Existing journeys using these activities continue to work without any changes—no migration is required.

1. Select **[!UICONTROL In-app]** as the action type.

    ![Select action type dialog with In-app message selected](assets/in_app_journey_1.png)

    >[!NOTE]
    >
    >When a profile reaches the end of their journey, any in-app messages displayed to them will automatically expire. For that reason, a 3-day **Wait** activity is automatically added after your In-app action to ensure proper timing. [Learn more](../building-journeys/wait-activity.md#auto-wait-node)

1. Enter a **[!UICONTROL Label]** to identify your action in the journey canvas.

1. Click the **[!UICONTROL Configure action]** button.

1. You are directed to the **[!UICONTROL Actions]** tab. From there, select or create the in-app configuration to use. [Learn more](inapp-configuration.md#channel-prerequisites)

    ![Select audience button on the Audience tab of the campaign](assets/in_app_journey_2.png)

1. Enable the **[!UICONTROL Re-evaluate before display]** option to fetch the latest campaign data from the server before the message is shown. The SDK verifies that the campaign is still active and that its targeting rules have not changed, so users do not see outdated content or messages from closed campaigns. This is recommended for time-sensitive campaigns.

1. Select the **[!UICONTROL Edit content]** button and create your content as desired. [Learn more](design-in-app.md)

1. Click **[!UICONTROL Edit triggers]** to choose the event(s) and criteria that will trigger your message. Rule builders enable users to specify criteria and values that, when met, trigger a set of actions, such as sending an in-app message. [Learn more](design-in-app.md)

    >[!NOTE]
    >
    >A **trigger** is the event that launches the check, such as the app opening or a button click (the "when"). A **trait** works as a filter: it is a condition that must be satisfied before the message displays, such as "the loyalty level of the user is Gold" (the "if"). Add traits with the **And** condition.

    1. Click the event drop-down to change your Trigger if needed.
        
        +++ See available Triggers
        
        | Package | Trigger | Definition |
        |---|---|---|
        |Platform|Sent data to Platform|Triggered when the mobile app issues an edge experience event to send data to Adobe Experience Platform. Usually the API call [sendEvent](https://developer.adobe.com/client-sdks/documentation/edge-network/api-reference/#sendevent) from the AEP Edge extension.|
        |Core tracking|Track action| Triggered when the legacy functionality offered in mobile code API [trackAction](https://developer.adobe.com/client-sdks/documentation/mobile-core/api-reference/#trackaction) is called.|
        |Core tracking|Track state |Triggered when the legacy functionality offered in mobile code API [trackState](https://developer.adobe.com/client-sdks/documentation/mobile-core/api-reference/#trackstate) is called.|
        |Core tracking|Collect PII|Triggered when the legacy functionality offered in mobile code API [collectPII](https://developer.adobe.com/client-sdks/documentation/mobile-core/api-reference/#collectpii) is called.|
        |Application lifecycle|Application launch|Triggered at every run, including crashes and installs. Also triggered on a resume from the background when the lifecycle session timeout has been exceeded.|
        |Application lifecycle|Application install|Triggered at the first run after installation or re-installation.|
        |Application lifecycle|Application upgrade|Triggered at the first run after an upgrade or when the version number changes.|
        |Application lifecycle|Application close|Triggered when the application is closed. |
        |Application lifecycle|Application crash|Triggered when the application is not backgrounded before being closed. The event is sent when the application is started after the crash. Adobe Mobile crash reporting does not implement a global uncaught exception handler.|
        |Places|Enter POI| Triggered by the Places SDK when your customer enters the Point of Interest (POI) that you configured.|
        |Places|Exit POI| Triggered by the Places SDK when your customer exits the Point of Interest (POI) that you configured.|

        +++
 
    1. Click **[!UICONTROL Add condition]** if you want the trigger to consider multiple events or criteria.

    1. Choose the **[!UICONTROL Or]** condition if you want to add more **[!UICONTROL Triggers]** to further expand your rule.

        ![In-app message trigger with two triggers joined by the Or condition](assets/in_app_create_3.png)

    1. Choose the **[!UICONTROL And]** condition if you want to add **[!UICONTROL Traits]** and better fine-tune your rule.

        +++ See available Traits
        
        | Package | Traits | Definition |
        |---|---|---|
        |Application lifecycle|App ID|Triggered when the specified App ID is met.|
        |Application lifecycle|Day of week|Triggered when the specified day of week is met.|
        |Application lifecycle|Day since first use|Triggered when the specified number of day since first use is met.|
        |Application lifecycle|Day since last use|Triggered when the specified number of day since last use is met.|
        |Application lifecycle|Day since upgrade|Triggered when the specified number of day since last upgrade is met.|
        |Application lifecycle|Install date|Triggered when the specified Install date is met.|
        |Application lifecycle|Launches|Triggered when the specified number of Launches is met.|
        |Application lifecycle|Time of day|Triggered when the specified Time of day is met.|
        |Custom|Custom trait|Triggered when the condition defined by a key-value pair is met. The key is the data element or XDM field to check, and the value is the criterion that the key must satisfy.|
        |Device info|Carrier name|Triggered when one of the Carrier name from the list is met.|
        |Device info|Device name|Triggered when one of the Device name is met.|
        |Device info|Locale|Triggered when one of the language from the list is met.|
        |Device info|OS version|Triggered when one of the specified OS version is met.|
        |Device info|Previous OS version|Triggered when one of the specified Previous OS version is met.|
        |Device info|Run mode|Triggered if Run mode is either application or extension.|
        |Places|Current POI|Triggered by the Places SDK when your customer enters the specified Point of Interest (POI).|
        |Places|Last entered POI|Triggered by the Places SDK depending on your customer last entered Point of Interest (POI).|
        |Places|Last exited POI|Triggered by the Places SDK depending on your customer last exited Point of Interest (POI).|

        +++

        ![In-app message trigger with an And condition for a Day of week trait](assets/in_app_create_8.png)

    1. Click **[!UICONTROL Make group]** to group triggers together.

        ![In-app message trigger with Make group button and Frequency settings](assets/in_app_journey_3.png)

    1. Choose the frequency of your trigger when your In-app message is active:

        * **[!UICONTROL Everytime]**: Always show the message when the events selected in the **[!UICONTROL Show message if]** section occur.
        * **[!UICONTROL Once]**: This message appears only once per user session and stays visible across all windows or activities until closed. To limit it to a certain screen or make it dismiss automatically, use custom logic with the messaging delegate.
        * **[!UICONTROL Until click through]**: Show this message when the events selected in the **[!UICONTROL Show message if]** section occur until an interact event is sent by the SDK with an action of "clicked".
        * **[!UICONTROL X number of times]**: Show this message X times. Enter the number of times in the **[!UICONTROL Times to display]** field.

        Frequency settings also apply to test profiles after the journey is published.

1. You can add one or more inbound actions to your in-app message by clicking the **[!UICONTROL Add action]** button. [Learn more](../delivery/multiple-inbound-actions.md)

1. Go back to the journey canvas. If necessary, complete your journey flow by dragging and dropping additional actions or events. [Learn more](../building-journeys/about-journey-activities.md)

For more information on how to create, configure and publish a journey, refer to [this page](../building-journeys/journey-gs.md).

>[!NOTE]
>
>If you want to show an in-app message shortly after sending a push notification, use a **Wait** activity to allow the in-app message payload time to propagate. Typically a 5–15 minute wait is recommended, but exact times can vary depending on payload complexity and personalization needs.

>[!TAB Add an In-app message to a campaign]

To add an In-app message in a campaign, follow these steps:

1. Access the **[!UICONTROL Campaigns]** menu, then click **[!UICONTROL Create campaign]**.

1. Select the **Scheduled - Marketing** campaign type.

1. From the **[!UICONTROL Properties]** section, enter the **[!UICONTROL Title]** and the **[!UICONTROL Description]**.

1. To assign custom or core data usage labels to the In-app message, select **[!UICONTROL Manage access]**. [Learn more](../administration/object-based-access.md).

1. Click the **[!UICONTROL Select audience]** button to define the audience to target from the list of available Adobe Experience Platform audiences. [Learn more](../audience/about-audiences.md).

    ![Select audience button in the Audience section of the campaign](assets/in_app_create_2.png)

    >[!CAUTION]
    >
    >Custom upload (CSV) audiences are not supported for in-app messages. [Learn more](../audience/target-audiences.md#guardrails)
    
1. In the **[!UICONTROL Identity namespace]** field, choose the namespace to use in order to identify the individuals from the selected audience. [Learn more](../event/about-creating.md#select-the-namespace).

1. In the **[!UICONTROL Actions]** section, choose the **[!UICONTROL In-app message]** and select or create a new configuration.

    Learn more about In-app configuration on [this page](inapp-configuration.md).

    ![In-app message channel configuration field in the campaign Actions tab](assets/in_app_create_1.png)

1. Enable the **[!UICONTROL Re-evaluate before display]** option to fetch the latest campaign data from the server before the message is shown. The SDK verifies that the campaign is still active and that its targeting rules have not changed, so users do not see outdated content or messages from closed campaigns. This is recommended for time-sensitive campaigns.

1. Click **[!UICONTROL Create experiment]** to start configuring your content experiment and create treatments to measure their performance and identify the best option for your target audience. [Learn more](../content-management/content-experiment.md)

1. Click **[!UICONTROL Edit triggers]** to choose the event(s) and criteria that will trigger your message. Rule builders enable users to specify criteria and values that, when met, trigger a set of actions, such as sending an in-app message.

    1. Click the event drop-down to change your Trigger if needed.
        
        +++ See available Triggers
        
        | Package | Trigger | Definition |
        |---|---|---|
        |Platform|Sent data to Platform|Triggered when the mobile app issues an edge experience event to send data to Adobe Experience Platform. Usually the API call [sendEvent](https://developer.adobe.com/client-sdks/documentation/edge-network/api-reference/#sendevent) from the AEP Edge extension.|
        |Core tracking|Track action| Triggered when the legacy functionality offered in mobile code API [trackAction](https://developer.adobe.com/client-sdks/documentation/mobile-core/api-reference/#trackaction) is called.|
        |Core tracking|Track state |Triggered when the legacy functionality offered in mobile code API [trackState](https://developer.adobe.com/client-sdks/documentation/mobile-core/api-reference/#trackstate) is called.|
        |Core tracking|Collect PII|Triggered when the legacy functionality offered in mobile code API [collectPII](https://developer.adobe.com/client-sdks/documentation/mobile-core/api-reference/#collectpii) is called.|
        |Application lifecycle|Application launch|Triggered at every run, including crashes and installs. Also triggered on a resume from the background when the lifecycle session timeout has been exceeded.|
        |Application lifecycle|Application install|Triggered at the first run after installation or re-installation.|
        |Application lifecycle|Application upgrade|Triggered at the first run after an upgrade or when the version number changes.|
        |Application lifecycle|Application close|Triggered when the application is closed. |
        |Application lifecycle|Application crash|Triggered when the application is not backgrounded before being closed. The event is sent when the application is started after the crash. Adobe Mobile crash reporting does not implement a global uncaught exception handler.|
        |Places|Enter POI| Triggered by the Places SDK when your customer enters the Point of Interest (POI) that you configured.|
        |Places|Exit POI| Triggered by the Places SDK when your customer exits the Point of Interest (POI) that you configured.|

        +++

    1. Click **[!UICONTROL Add condition]** if you want the trigger to consider multiple events or criteria.

    1. Choose the **[!UICONTROL Or]** condition if you want to add more **[!UICONTROL Triggers]** to further expand your rule.

        ![In-app message trigger with two triggers joined by the Or condition](assets/in_app_create_3.png)

    1. Choose the **[!UICONTROL And]** condition if you want to add **[!UICONTROL Traits]** and better fine-tune your rule.

        +++ See available Traits
        
        | Package | Traits | Definition |
        |---|---|---|
        |Application lifecycle|App ID|Triggered when the specified App ID is met.|
        |Application lifecycle|Day of week|Triggered when the specified day of week is met.|
        |Application lifecycle|Day since first use|Triggered when the specified number of day since first use is met.|
        |Application lifecycle|Day since last use|Triggered when the specified number of day since last use is met.|
        |Application lifecycle|Day since upgrade|Triggered when the specified number of day since last upgrade is met.|
        |Application lifecycle|Install date|Triggered when the specified Install date is met.|
        |Application lifecycle|Launches|Triggered when the specified number of Launches is met.|
        |Application lifecycle|Time of day|Triggered when the specified Time of day is met.|
        |Custom|Custom trait|Triggered when the condition defined by a key-value pair is met. The key is the data element or XDM field to check, and the value is the criterion that the key must satisfy.|
        |Device info|Carrier name|Triggered when one of the Carrier name from the list is met.|
        |Device info|Device name|Triggered when one of the Device name is met.|
        |Device info|Locale|Triggered when one of the language from the list is met.|
        |Device info|OS version|Triggered when one of the specified OS version is met.|
        |Device info|Previous OS version|Triggered when one of the specified Previous OS version is met.|
        |Device info|Run mode|Triggered if Run mode is either application or extension.|
        |Places|Current POI|Triggered by the Places SDK when your customer enters the specified Point of Interest (POI).|
        |Places|Last entered POI|Triggered by the Places SDK depending on your customer last entered Point of Interest (POI).|
        |Places|Last exited POI|Triggered by the Places SDK depending on your customer last exited Point of Interest (POI).|

        +++

        ![In-app message trigger with an And condition for a Day of week trait](assets/in_app_create_8.png)

    1. Click **[!UICONTROL Make group]** to group triggers together.

1. From the **[!UICONTROL Audience]** tab, click the **[!UICONTROL Select audience]** button to define the audience to target from the list of available Adobe Experience Platform audiences. [Learn more](../audience/about-audiences.md).

    ![Select audience button on the Audience tab of the campaign](assets/in_app_journey_2.png)

1. From the **[!UICONTROL Schedule]** tab, choose the frequency of your trigger when your In-app message is active. The following options are available:

    * **[!UICONTROL Everytime]**: Always show the message when the events selected in the **[!UICONTROL Show message if]** section occur.
    * **[!UICONTROL Once]**: Only show this message the first time the events selected in the **[!UICONTROL Show message if]** section occur.
    * **[!UICONTROL Until click through]**: Show this message when the events selected in the **[!UICONTROL Show message if]** section occur until an interact event is sent by the SDK with an action of "clicked".
    * **[!UICONTROL X number of times]**: Show this message X times.

1. If needed, choose which **[!UICONTROL Day of the week]** or **[!UICONTROL Time of day]** the In-app message will be displayed.

1. Access the **[!UICONTROL Content]** tab to start designing your In-app message. [Learn more](design-in-app.md)

    ![Content tab of the campaign opened to design the In-app message](assets/in_app_create_4.png)

For more information on how to create, configure and activate a campaign, refer to [this page](../campaigns/get-started-with-campaigns.md).

>[!ENDTABS]

## How-to videos{#video}

* The video below shows how to create, configure, and publish In-app messages in your campaigns.
    
    +++See video

    >[!VIDEO](https://video.tv.adobe.com/v/3410430?quality=12&learn=on)

    +++

* The video below shows how to configure and analyze content experiments to A/B test In-app messages.

    +++See video

    >[!VIDEO](https://video.tv.adobe.com/v/3419898/?learn=on&autoplay=true)

    +++

* The video below shows how to create an In-app message in a journey and how to test and publish your journey.

    +++See video

    >[!VIDEO](https://video.tv.adobe.com/v/3423077/?learn=on&autoplay=true)

    +++

**Related topics:**

* [Design In-app message](design-in-app.md)
* [Test and send your In-app message](send-in-app.md)
* [In-app report](../reports/campaign-global-report-cja-inapp.md)
* [In-app configuration](inapp-configuration.md)

{{$include /help/_includes/do-not-localize/in-app/ai-augmented-create-in-app.md}}
