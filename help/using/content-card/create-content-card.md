---
title: Create content cards
description: Learn how to author content cards and edit its content in Journey Optimizer
topic: Content Management
feature: Content Cards
role: User
level: Beginner
exl-id: a26bb3bd-d593-466b-9852-94e194d6d2b7
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d0a62d3c-b79e-47e4-929e-40ef3cffa037
    internal-label: Communication channels
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
subfeature_v2:
  - id: cc5c44e2-54a1-4927-b794-442cd87d8f74
    internal-label: In App channel
  - id: c96d2aa5-76a2-443d-8d23-5de95577c909
    internal-label: Mobile SDK
  - id: bc543dba-f0db-4234-b5da-877a5c1664e2
    internal-label: Content cards
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
---
# Create content cards {#create-content-card}

>[!BEGINSHADEBOX]

**On this page:** Author a content card and define its content within a journey or campaign so you can deliver personalized in-app experiences with the delivery rules you choose.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_journey_action_content_card"
>title="Content Card action"
>abstract="A content card inbound action displays a content card to profiles when they reach this step of the journey. The label identifies the activity in the journey canvas, and the action references a content card configuration that defines the content shown. The **Optimization** section can include content experiments or targeting rules. A **Wait** node is automatically inserted after this activity (3 days by default), giving profiles time to view the content card."
>additional-url="https://experienceleague.adobe.com/en/docs/journey-optimizer/using/orchestrate-journeys/about-journey-building/journey-action#add-action" text="Get started with channel actions"

 
Content cards are inbound, in-app experiences that display personalized content—such as promotions, announcements, or recommendations—directly within a dedicated surface of your mobile app. Unlike interruptive messages, they remain available in the app until the user dismisses them or your delivery rules hide them.

This page explains how to author a content card and define its content, either as part of a [journey](../building-journeys/journey-gs.md) or a [campaign](../campaigns/create-campaign.md). Once added, you can design the card, set additional delivery rules that control when it is shown, dismissed, or permanently hidden, and run content experiments to optimize its performance.

>[!IMPORTANT]
>
>By default, the close button hides the card. To add more functionality, you can manually define dismissal or disqualification rules.
>
>Disqualification rules require Web SDK version 2.28.0 or later.
>
>With Web SDK version 2.37.0 or later, when the delivery rules of a card disqualify it on dismiss, sending the dismiss event is enough to apply the rule. With an earlier version, you must also call the `evaluateRulesets` command after sending the dismiss event. [Learn more](content-card-configuration-sdk.md#dismiss-content-cards)

>[!BEGINTABS]

>[!TAB Add Content cards to a journey]

To add a Content card to a journey, follow these steps:

1. Open your [journey](../building-journeys/journey-gs.md), then choose an **[!UICONTROL Action]** activity. Learn more about the [Action activity](../building-journeys/journey-action.md).

    >[!IMPORTANT]
    >
    >Legacy native channel activities (Email, Push, Mobile message, In-app, Web, Code-based experience, and Content Card) are deprecated as of the March 2026 release. Existing journeys using these activities continue to work without any changes—no migration is required.

    ![](assets/content-card-jo-1.png)

1. Select **[!UICONTROL Card]** as the action type.

    >[!NOTE]
    >
    >As **Card** is an inbound experience activity, it comes with a 3-day **Wait** activity. [Learn more](../building-journeys/wait-activity.md#auto-wait-node)

1. Enter a **[!UICONTROL Label]** to identify your action in the journey canvas.

1. Click the **[!UICONTROL Configure action]** button.

1. You are directed to the **[!UICONTROL Actions]** tab. From there, select or create the content card configuration to use. [Learn more](content-card-configuration.md)

    ![](assets/content-card-jo-2.png)

1. Select an [Inbox configuration](../inbox/inbox-configuration.md) that defines the inbox surface for this **Content card**.

1. You can now start designing your content with the **[!UICONTROL Edit content]** button. [Learn more](design-content-card.md)

1. Enable the **[!UICONTROL Enable additional delivery rules]** option then select **[!UICONTROL Edit rules]** to define when your message should be shown, dismissed, or permanently hidden.

    ![](assets/content-card-jo-3.png)

    1. Click **[!UICONTROL Add condition]** to select your event.
        
        +++ See available Events
        
        | Package | Trigger | Definition |
        |---|---|---|
        |Send data to Platform|Sent data to Platform|Triggered when the mobile app issues an edge experience event to send data to Adobe Experience Platform. Usually the API call [sendEvent](https://developer.adobe.com/client-sdks/documentation/edge-network/api-reference/#sendevent) from the AEP Edge extension.|
        |Core tracking|Track action| Triggered when the legacy functionality offered in mobile code API [trackAction](https://developer.adobe.com/client-sdks/documentation/mobile-core/api-reference/#trackaction) is called.|
        |Core tracking|Track state |Triggered when the legacy functionality offered in mobile code API [trackState](https://developer.adobe.com/client-sdks/documentation/mobile-core/api-reference/#trackstate) is called.|
        |Core tracking|Collect PII|Triggered when the legacy functionality offered in mobile code API [collectPII](https://developer.adobe.com/client-sdks/documentation/mobile-core/api-reference/#collectpii) is called.|
        |Application lifecycle|Application launch|Triggered at every run, including crashes and installs. Also triggered on a resume from the background when the lifecycle session timeout has been exceeded.|
        |Application lifecycle|Application install|Triggered at the first run after installation or re-installation.|
        |Application lifecycle|Application update|Triggered at the first run after an upgrade or when the version number changes.|
        |Application lifecycle|Application close|Triggered when the application is closed. |
        |Application lifecycle|Application crash|Triggered when the application is not backgrounded before being closed. The event is sent when the application is started after the crash. Adobe Mobile crash reporting does not implement a global uncaught exception handler.|

        +++

    1. Choose the **[!UICONTROL Or]** condition if you want to add more **[!UICONTROL Triggers]** to further expand your rule.

    1. Choose the **[!UICONTROL And]** condition if you want to add **[!UICONTROL Traits]** and better fine-tune your rule.

        +++ See available Traits
        
        | Package | Traits | Definition |
        |---|---|---|
        |Device info|Carrier name|Triggered when one of the Carrier name from the list is met.|
        |Device info|Device name|Triggered when one of the Device name is met.|
        |Device info|Locale|Triggered when one of the language from the list is met.|
        |Device info|OS version|Triggered when one of the specified OS version is met.|
        |Device info|Previous OS version|Triggered when one of the specified Previous OS version is met.|
        |Device info|Run mode|Triggered if Run mode is either application or extension.|
        |Application lifecycle|App ID| Triggered when the specified App ID is met.|
        |Application lifecycle|Day of week|Triggered when the specified day of week is met.|
        |Application lifecycle|Day since first use|Triggered when the specified number of day since first use is met.|
        |Application lifecycle|Day since last use|Triggered when the specified number of day since last use is met.|
        |Application lifecycle|Day since upgrade|Triggered when the specified number of day since last upgrade is met.|
        |Application lifecycle|Install date|Triggered when the specified Install date is met.|
        |Application lifecycle|Launches|Triggered when the specified number of Launches is met.|
        |Application lifecycle|Time of day|Triggered when the specified Time of day is met.|

        +++

    1. Click **[!UICONTROL Make group]** to group triggers together.

1. You can add one or more inbound actions to your content card by clicking the **[!UICONTROL Add action]** button. [Learn more](../delivery/multiple-inbound-actions.md)

1. Go back to the journey canvas. If necessary, complete your journey flow by dragging and dropping additional actions or events. [Learn more](../building-journeys/about-journey-activities.md)

For more information on how to create, configure and publish a journey, refer to [this page](../building-journeys/journey-gs.md).

>[!TAB Add Content cards to a campaign]

To start building your content cards through a campaign, follow the steps below.

1. Create a campaign. [Learn more](../campaigns/create-campaign.md)

1. Select the type of campaign that you want to execute.

    * **[!UICONTROL Scheduled - Marketing]**: execute the campaign immediately or on a specified date. Scheduled campaigns are aimed at sending **marketing** messages. They are configured and executed from the user interface.

    * **[!UICONTROL API-triggered - Marketing/Transactional]**: execute the campaign using an API call. API-triggered campaigns are aimed at sending either **marketing**, or **transactional** messages, i.e. messages sent out following an action performed by an individual: password reset, cart purchase etc. [Learn how to trigger a campaign using APIs](../campaigns/api-triggered-campaigns.md)

    ![](assets/content-card-create-1.png)

1. In the **[!UICONTROL Properties]** section, specify a name and a description for the campaign.

1. In the **Audience** section, click the **[!UICONTROL Select audience]** button to display the list of available Adobe Experience Platform audiences. [Learn more about audiences](../audience/about-audiences.md)

1. In the **[!UICONTROL Identity namespace]** field, choose the namespace to use in order to identify the individuals from the selected segment. [Learn more about namespaces](../event/about-creating.md#select-the-namespace)

1. Select the **[!UICONTROL Content card]** action.

    ![](assets/content-card-create-2.png)

1. Select or create a new [Content card configuration](content-card-configuration.md).

1. Select an [Inbox configuration](../inbox/inbox-configuration.md) that defines the inbox surface for this **Content card**.

    ![](assets/content-card-create-3.png)

1. To test the content of your message, click **[!UICONTROL Create experiment]**. This allows you to test multiple variables of a delivery on sample populations to determine which treatment has the greatest impact on the targeted audience. [Learn more about content experiment](../content-management/content-experiment.md).

1. Enable the **[!UICONTROL Enable additional delivery rules]** option then select **[!UICONTROL Edit rules]** to define when your message should be shown, dismissed, or permanently hidden. 
    
    Use rule builders to set specific conditions that trigger these actions.

    1. Click **[!UICONTROL Add condition]** to select your event.
        
        +++ See available Events
        
        | Package | Trigger | Definition |
        |---|---|---|
        |Send data to Platform|Sent data to Platform|Triggered when the mobile app issues an edge experience event to send data to Adobe Experience Platform. Usually the API call [sendEvent](https://developer.adobe.com/client-sdks/documentation/edge-network/api-reference/#sendevent) from the AEP Edge extension.|
        |Core tracking|Track action| Triggered when the legacy functionality offered in mobile code API [trackAction](https://developer.adobe.com/client-sdks/documentation/mobile-core/api-reference/#trackaction) is called.|
        |Core tracking|Track state |Triggered when the legacy functionality offered in mobile code API [trackState](https://developer.adobe.com/client-sdks/documentation/mobile-core/api-reference/#trackstate) is called.|
        |Core tracking|Collect PII|Triggered when the legacy functionality offered in mobile code API [collectPII](https://developer.adobe.com/client-sdks/documentation/mobile-core/api-reference/#collectpii) is called.|
        |Application lifecycle|Application launch|Triggered at every run, including crashes and installs. Also triggered on a resume from the background when the lifecycle session timeout has been exceeded.|
        |Application lifecycle|Application install|Triggered at the first run after installation or re-installation.|
        |Application lifecycle|Application update|Triggered at the first run after an upgrade or when the version number changes.|
        |Application lifecycle|Application close|Triggered when the application is closed. |
        |Application lifecycle|Application crash|Triggered when the application is not backgrounded before being closed. The event is sent when the application is started after the crash. Adobe Mobile crash reporting does not implement a global uncaught exception handler.|

        +++

    1. Choose the **[!UICONTROL Or]** condition if you want to add more **[!UICONTROL Triggers]** to further expand your rule.

    1. Choose the **[!UICONTROL And]** condition if you want to add **[!UICONTROL Traits]** and better fine-tune your rule.
        
        +++ See available Traits
        
        | Package | Traits | Definition |
        |---|---|---|
        |Device info|Carrier name|Triggered when one of the Carrier name from the list is met.|
        |Device info|Device name|Triggered when one of the Device name is met.|
        |Device info|Locale|Triggered when one of the language from the list is met.|
        |Device info|OS version|Triggered when one of the specified OS version is met.|
        |Device info|Previous OS version|Triggered when one of the specified Previous OS version is met.|
        |Device info|Run mode|Triggered if Run mode is either application or extension.|
        |Application lifecycle|App ID| Triggered when the specified App ID is met.|
        |Application lifecycle|Day of week|Triggered when the specified day of week is met.|
        |Application lifecycle|Day since first use|Triggered when the specified number of day since first use is met.|
        |Application lifecycle|Day since last use|Triggered when the specified number of day since last use is met.|
        |Application lifecycle|Day since upgrade|Triggered when the specified number of day since last upgrade is met.|
        |Application lifecycle|Install date|Triggered when the specified Install date is met.|
        |Application lifecycle|Launches|Triggered when the specified number of Launches is met.|
        |Application lifecycle|Time of day|Triggered when the specified Time of day is met.|

        +++

    1. Click **[!UICONTROL Make group]** to group triggers together.

    ![](assets/content-card-rules.png)

1. You can schedule your campaign to a specific date or set to recur at regular intervals. [Learn more](../campaigns/create-campaign.md#schedule)

1. You can now start designing your content with the **[!UICONTROL Edit content]**. [Learn more](design-content-card.md)

    ![](assets/content-card-create-4.png)

>[!ENDTABS]

{{$include /help/_includes/do-not-localize/content-card/ai-augmented-create-content-card.md}}
