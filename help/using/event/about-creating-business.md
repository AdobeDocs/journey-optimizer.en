---
solution: Journey Optimizer
product: journey optimizer
title: Configure a business event
description: Learn how to create a business event
feature: Journeys, Events
topic: Administration
role: Developer, Admin
level: Intermediate, Experienced
keywords: event, journey, business, configuration
exl-id: 39eb40e1-d7f5-4a8e-9b64-c620940d5ff2
TQID: 'https://experienceleague.adobe.com/7-S4UBWGIpqk798A7EreKtcuX-HxUgq34DG3Wek-qmM'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
  - id: baecb07f-ce89-4ebb-9cd9-0f7c053f944f
    internal-label: Journey management
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: d998adac-2f81-400b-a669-d07bb196e4eb
    internal-label: Journeys
subfeature_v2:
  - id: d08afb72-92f6-4856-88e3-11ec34313c2f
    internal-label: Event configuration
  - id: e30b0a1a-b594-47b8-af94-1e3a2be6df11
    internal-label: Get started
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
  - id: eddd9b14-83bd-4ff4-9072-54a4a484abb7
    internal-label: Administration
---
# Configure a business event {#configure-a-business-event}

>[!BEGINSHADEBOX]

**On this page:** Configure a business event so you can trigger a journey for a set of profiles whenever a global occurrence happens, such as a product coming back in stock.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_journey_event_business"
>title="Business events"
>abstract="The event configuration allows you to define the information Journey Optimizer will receive as events. You can use multiple events (in different steps of a journey) and several journeys can use the same event. Unlike unitary events, business events are not linked to a specific profile. The event ID type is always rule-based." 

Unlike unitary events, business events are not linked to a specific profile. The event ID type is always rule-based. Read more on business events in [this section](../event/about-events.md). 

Read audience based journeys can be triggered in one-shot, by a scheduler on a regular basis or by a business event, when the event occurs.

Business events can be "a product is back in stock", "the stock price of a company reaches a certain value", etc.

>[!NOTE]
>
>You can also watch the business event use case [tutorial](https://experienceleague.adobe.com/en/docs/journey-optimizer-learn/tutorials/journeys/use-case-business-event){target="_blank"}. Note that the schema does not need to be enabled for profile.

## Important notes {#important-notes}

* Only time series schemas are available. Experience Events, Decision Events and Journey Step Events schemas are not available. 
* The event schema must contain a non-people based primary identity. The following fields must be selected when defining the event: `_id` and `timestamp`
* Business events can only be dropped as the first step of a journey.
* When dropping a business event as the first step of a journey, the scheduler type of the journey will be "business event".
* Only a read audience activity can be dropped after a business event. It is automatically added as the next step.
* To allow multiple business event executions, activate the corresponding option in the **[!UICONTROL Execution]** section of the journey properties.
* After a business event is received, the **Read Audience** activity can take up to one hour to process.
* When testing a business event, you have to pass the event parameters and the identifier of the test profile that will enter the journey in test. Also, when testing a business event based journey, you can only trigger single profile entrance. See [this section](../building-journeys/testing-the-journey.md#test-business). In test mode, there is no "Code view" mode available.
* What happens to individuals that are currently in the journey if a new business event arrives? It behaves the same way as when individuals are still in a recurring journey when a new recurrence happens. Their path is ended. As a result, marketers must pay attention to avoid building too long journeys if they expect frequent business events.
* Business events cannot be used in conjunction with unitary events or audience qualification activities.
* The payload of each business event is limited to a maximum of **64 KB of uncompressed, minified JSON**. This limit also applies to unitary events. An event whose payload exceeds this size is dropped and does not trigger the journey. [Learn more about guardrails and limitations](../start/guardrails.md#journeys-guardrails-journeys).

## Multiple business events {#multiple-business-events}

Here are a few important notes that apply when multiple business events are received in a row.

**What is the behavior when receiving a business event while the journey is processing?**

Business events follow reentrance rules in the same way as for unitary events. If a journey allows reentrance, the next business event will be processed.

**What are the guardrails to avoid over-loading materialized audiences?**

In the case of one-shot business events, for a given journey, data pushed by the first event job is reused during a 1-hour time window. A one-shot journey runs once, when the business event occurs. To allow it to run again, [activate the multiple executions option](#important-notes). A scheduled journey runs on a regular basis, and for these journeys there is no guardrail. Learn more about audiences in the [Adobe Experience Platform Segmentation Service documentation](https://experienceleague.adobe.com/docs/experience-platform/segmentation/home.html){target="_blank"}.

## Get started with business events {#gs-business-events}

Here are the first steps to configure a business event:

1. In the ADMINISTRATION menu section, select **[!UICONTROL Configurations]**. In the  **[!UICONTROL Events]** section, click **[!UICONTROL Manage]**. The list of events is displayed. 

   ![Manage button on the Events card of the Admin Controls dashboard](assets/jo-event1.png)

1. Click **[!UICONTROL Create Event]** to create a new event. The event configuration pane opens on the right side of the screen.

   ![Create Event button at the top right of the Events list](assets/jo-event2.png)

1. Enter the name of your event. You can also add a description.

   ![Event configuration pane with the name and description of a business event](assets/jo-event3-business.png)

    >[!NOTE]
    >
    >Only alphanumeric characters and underscores are allowed. The maximum length is 30 characters.

1. In the **[!UICONTROL Type]** field, choose **Business**.

   ![Type field set to Business in the event configuration pane](assets/jo-event3bis-business.png)

1. The number of journeys that use this event is displayed in the **[!UICONTROL Used in]** field. You can click the **[!UICONTROL View journeys]** icon to display the list of journeys using this event.

1. Define the schema and payload fields: this is where you select the event information (or payload) journeys expects to receive. You will use this information later in your journey. See [Define the payload fields](#define-the-payload-fields).

   ![Parameters section of the business event configuration pane](assets/jo-event5-business.png)

   Only time series schemas are available. `Experience Events`, `Decision Events` and `Journey Step Events` schemas are not available. The event schema must contain a non-people based primary identity. The following fields must be selected when defining the event: `_id` and `timestamp`

    ![Field properties pane in the schema editor with Primary identity checked](assets/test-profiles-4.png)

1. Click inside the **[!UICONTROL Event ID condition]** field. Use the simple expression editor to define the condition which is used by the system to identify the events that trigger your journey.

    In our example, we wrote a condition based on the product's id. This means that whenever the system receives an event that matches this condition, it will pass it to journeys.

    >[!NOTE]
    >
    >In the simple expression editor, not all operators are available, they depend on the data type. For example, for a string type of field, you can use "contains" or "equal to".

1. Click **[!UICONTROL Save]**.

    ![Save button in the business event configuration pane](assets/journey7-business.png)

    The event is now configured and ready to be dropped into a journey. Additional configuration steps are required to receive events. Learn more on [this page](../event/additional-steps-to-send-events-to-journey.md).

## Define the payload fields {#define-the-payload-fields}

The payload definition allows you to choose the information the system expects to receive from the event in your journey and the key to identify which person is associated to the event. The payload is based on the Experience Cloud XDM field definition. For more information on XDM, refer to [Adobe Experience Platform documentation](https://experienceleague.adobe.com/docs/experience-platform/xdm/home.html){target="_blank"}.

1. Select an XDM schema from the list and click on the **[!UICONTROL Fields]** field or on the **[!UICONTROL Edit]** icon.

    ![Edit icon on the Fields row in the event configuration pane](assets/journey8-business.png)

    All the fields defined in the schema are displayed. The list of fields varies from one schema to another. You can search for a specific field or use the filters to display all nodes and fields or only the selected fields. According to the schema definition, some fields may be mandatory and pre-selected. You cannot unselect them. All fields that are mandatory for the event to be received properly by journeys are selected by default.

    ![Fields dialog for selecting the payload fields of the event](assets/journey9-business.png)

    >[!NOTE]
    >
    > Make sure that the following fields are selected: `_id` and `timestamp`

1. Select the fields that you expect to receive from the event. These are the fields which the business user will leverage in the journey. 

1. When you are done selecting the needed fields, click **[!UICONTROL Ok]** or press **[!UICONTROL Enter]**.

    The number of selected fields appears in **[!UICONTROL Fields]**.

    ![Fields row showing 5 fields selected in the event configuration pane](assets/journey12-business.png)

## Preview the payload {#preview-the-payload}

Use the payload preview to validate the payload definition.

1. Click the **[!UICONTROL View Payload]** icon to preview the payload expected by the system.

    ![View payload icon on the Fields row in the event configuration pane](assets/journey13-business.png)

    You can notice that the fields selected are displayed.

    ![Payload dialog previewing the payload expected by the system](assets/journey14-business.png)

1. Check the preview to validate the payload definition.

1. Then, you can share the payload preview with to the person responsible for the event sending. This payload can help them design the setup of an event pushing to [!DNL Journey Optimizer]. See [this page](../event/additional-steps-to-send-events-to-journey.md).

{{$include /help/_includes/do-not-localize/event/ai-augmented-about-creating-business.md}}
