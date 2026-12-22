---
solution: Journey Optimizer
product: journey optimizer
title: Adobe Analytics integration
description: Learn how to leverage Adobe Analytics data in Journey Optimizer
feature: Journeys, Events, Reporting, Integrations
topic: Administration
role: Developer, Admin
level: Intermediate, Experienced
keywords: analytics, integration, web sdk, platform
exl-id: 9d842722-e5eb-4743-849d-b7ba9448062f
TQID: 'https://experienceleague.adobe.com/V5-w3dcJXFTUVIui1XODX0mfVboO781ts9w0X1uDIjc'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: fe96aceb-8194-4a8a-a6b0-75302d02804d
    internal-label: Integrations
  - id: baecb07f-ce89-4ebb-9cd9-0f7c053f944f
    internal-label: Journey management
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: d998adac-2f81-400b-a669-d07bb196e4eb
    internal-label: Journeys
  - id: a9f73820-6899-47c2-a597-3fec28ab756a
    internal-label: Reporting
subfeature_v2:
  - id: d08afb72-92f6-4856-88e3-11ec34313c2f
    internal-label: Event configuration
  - id: fa683eda-48de-4558-af32-2673edcd44fe
    internal-label: Events
role_v2:
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: eddd9b14-83bd-4ff4-9072-54a4a484abb7
    internal-label: Administration
---
# Work with Adobe Analytics data {#analytics-data}

>[!BEGINSHADEBOX]

**On this page:** Connect the web behavioral data you already capture with Adobe Analytics or Web SDK so you can trigger journeys and automate timely experiences from your customers' real-time activity.

>[!ENDSHADEBOX]

You can leverage all of the web behavioral event data which you are already capturing through Adobe Analytics or Web SDK, and streaming into Adobe Experience Platform, in order to trigger journeys and automate experiences for your customers.

In this context:

* A **report suite** is the Adobe Analytics container that holds the data you collect for a site or an app.
* A **data source** is the Experience Platform source connection that brings the data of a report suite into Experience Platform.
* An **Experience event** is a record of a customer action, such as adding an item to a cart, in the XDM format that journeys use as an event.

For this to work with Adobe Analytics, you must:

1. Activate the report suite you want to use. [Learn more](#leverage-analytics-data)
1. Contact Adobe to enable Journey Optimizer to use your Adobe Analytics data source. [Learn more](#activate-analytics-data)
1. Add a specific event in your journey. [Learn more](#event-analytics)

>[!NOTE]
>
>This section only applies for rule-based events and customers who need to use Adobe Analytics or Web SDK data.
> 
>If you are using Adobe Customer Journey Analytics, refer to [this page](../reports/cja-ajo.md).
>

## Configure Adobe Analytics or Web SDK data {#leverage-analytics-data}

Data coming from Adobe Analytics or Adobe Experience Platform Web SDK need to be enabled to be used in your journeys.

To do this, follow the steps below:

1. Browse to the **[!UICONTROL Sources]** menu.

1. In the Adobe Analytics section, select **[!UICONTROL Add data]**.

    ![Add data button on the Adobe Analytics card in the Sources catalog](assets/ajo-aa_1.png)

1. From the list of available Adobe Analytics report suites, select the **[!UICONTROL Report suite]** to enable. Then, click **[!UICONTROL Next]**.

    ![Report suite selection in the Analytics source add data workflow](assets/ajo-aa_2.png)

1. Choose if you want to use a Default or Custom schema.

1. From the **[!UICONTROL Dataflow detail]** screen, choose a **[!UICONTROL Dataflow name]**.

1. Once your configuration is complete, click **[!UICONTROL Finish]**. 

    ![Review step of the Analytics source add data workflow with the Finish button](assets/ajo-aa_3.png)

This enables the Analytics source connector for that report suite. Whenever the data comes in, it is transformed into an Experience event and sent into Adobe Experience Platform. 

![Sources Dataflows tab listing an enabled Adobe Analytics dataflow](assets/ajo-aa_4.png)

Learn more about Adobe Analytics source connector in  [Adobe Experience Platform documentation](https://experienceleague.adobe.com/docs/experience-platform/sources/connectors/adobe-applications/analytics.html){target="_blank"} and [tutorial](https://experienceleague.adobe.com/docs/experience-platform/sources/ui-tutorials/create/adobe-applications/analytics.html){target="_blank"}.

## Activate this configuration {#activate-analytics-data}

Once this configuration is done, contact Adobe to enable your Journey Optimizer environment to use this data source. This step is only required for Adobe Analytics data sources. To perform this:

1. Get the data source ID. This information is available in the user interface: browse to the data source you created from the **Dataflows** tab of the **Sources** menu. The easiest way to find it is to filter on Adobe Analytics sources.
1. Contact Adobe Customer Care with the following details:
    
    * Subject: Enable Adobe Analytics events for journeys

    * Content: Please enable my environment to use Adobe Analytics (AA) events. 
        
        * Organization ID: "XXX@AdobeOrg"
        
        * Data source ID: "ID: xxxxx"

1. Once you have a confirmation that your environment is ready, you can use Adobe Analytics data in your journeys.

## Create a journey with an event using Adobe Analytics or Web SDK data {#event-analytics}

You can now create an event based on Adobe Analytics or Adobe Experience Platform Web SDK data to be used in a journey.

In the example below, learn how to target users who added a product to their carts:

* If the order is completed, users receive a follow-up email two days later to ask for feedbacks.
* If the order is not completed, users receive an email to remind them to complete the order.

1. From Adobe Journey Optimizer, access the **[!UICONTROL Configuration]** menu. 

1. Then, select **[!UICONTROL Manage]** from the **[!UICONTROL Events]** card.

    ![Manage button on the Events card of the Admin Controls dashboard](assets/ajo-aa_5.png)

1. Click **[!UICONTROL Create event]**. The event configuration pane opens on the right side of the screen.

1. Fill in the **[!UICONTROL Event]** parameters:

    * **[!UICONTROL Name]**: Personalize the name of your **[!UICONTROL Event]**.
    * **[!UICONTROL Type]**: Choose the **[!UICONTROL Unitary]** Type. Analytics or Web SDK events only work with this type. [Learn more](../event/about-events.md)
    * **[!UICONTROL Event ID type]**: Choose the **[!UICONTROL Rule based]** Event ID type. Analytics events only work with this type. [Learn more](../event/about-events.md#event-id-type)
    * **[!UICONTROL Schema]**: Select the Analytics or WebSDK schema [created before](#leverage-analytics-data).
    * **[!UICONTROL Fields]**: Select the Payload fields. [Learn more](../event/about-creating.md#define-the-payload-fields)
    * **[!UICONTROL Event ID condition]**: Define the condition to identify the events that will trigger your journey. 
        
        In this example, the event is triggered when customers add an item to their carts. Use the condition that matches your own use case.
    * **[!UICONTROL Profile Identifier]**: Choose a field from your payload fields, or define a formula, to identify the person associated to the event.

    ![Filled-in event configuration pane next to the Events list](assets/ajo-aa_6.png)

1. When configured, select **[!UICONTROL Save]**.

Now that the event is ready, create a journey to use it.

1. From the **[!UICONTROL Journeys]** menu, open or create a journey. For more on this, refer to [this section](../building-journeys/journey-gs.md).

1. Add your previously configured Analytics event to your journey.

    ![Journey canvas with the Analytics event added after Start](assets/ajo-aa_8.png)

1. Add an event which will be triggered if an order is completed.

1. From your **[!UICONTROL Event menu]**, select the **[!UICONTROL Define the event timeout]** and **[!UICONTROL Set a timeout path]** options. Then, set the timeout duration: it is the time the journey waits for the order-completed event. If the event is not received within this duration, customers follow the timeout path.

    ![Timeout section in the Event menu on the journey canvas](assets/ajo-aa_9.png)

1. From the timeout path, add an **[!UICONTROL Email]** action. This path is used to send an email to customers who did not complete an order to remind them that their carts are still available.

1. On the main path, which is followed when the order is completed, add a **[!UICONTROL Wait]** activity and set it to the needed duration. In this example, the wait is two days.

    ![Wait activity configuration pane on the main path of the journey](assets/ajo-aa_10.png)

1. Then, add an **[!UICONTROL Email]** action. In this email, the customers are prompted to give feedback on the placed order.

You can now test and publish your journey. [Learn more](../building-journeys/publish-journey.md)

![Journey flow with order follow-up and cart abandonment emails](assets/ajo-aa_7.png)

{{$include /help/_includes/do-not-localize/event/ai-augmented-about-analytics.md}}
