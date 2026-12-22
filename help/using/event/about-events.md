---
solution: Journey Optimizer
product: journey optimizer
title: Work with journey events
description: Learn how to work with events in your journeys
feature: Journeys, Events
topic: Administration
role: Developer, Admin
level: Intermediate, Experienced
keywords: events, event, journey, definition, start
exl-id: fb3e51b5-4cbb-4949-8992-1075959da67d
TQID: 'https://experienceleague.adobe.com/xvLSBd-rwKKNqwQNDa4D8GfFzc-ND1FkC3EdstufkIY'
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
  - id: b3a93754-a8b8-46eb-9421-7eccaeeb3dff
    internal-label: Best practices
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
  - id: d3cdead0-685a-4489-9250-4bb709942f66
    internal-label: Data collection
  - id: eddd9b14-83bd-4ff4-9072-54a4a484abb7
    internal-label: Administration
---
# Work with journey events {#about-events}

>[!BEGINSHADEBOX]

**On this page:** Understand the three event types, their schema requirements, key constraints, and how to choose the right one for your use case.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_journey_event_list"
>title="Journey events"
>abstract="Journey Optimizer supports three types of events in journeys: unitary events, linked to a specific person's behavior (such as a purchase or a loyalty milestone); business events, triggered by a global occurrence (such as a flight cancellation or a stock update); and audience qualification events, triggered when a profile enters or exits an audience. Use events to trigger journeys and orchestrate the right actions for your profiles."

Use events to trigger journeys individually, delivering real-time messages to each user as they enter the journey. In the event configuration, you configure the events expected in the journeys. You can use multiple events (in different steps of a journey) and several journeys can use the same event.

Event configuration is **mandatory** and must be performed by a Data Engineer or an Administrator.

>[!IMPORTANT]
>
>* Before configuring events, make sure you have: the **Journey Optimizer Administrator** or **Data Engineer** role, an XDM ExperienceEvent schema, an active streaming endpoint, and access to the correct sandbox. 
>
>* For event requirements and limitations (streaming, Query Service, batch ingestion), see [Journey guardrails - Events](../start/guardrails.md#events-g).

**Who does what:**

| Task | Role |
| --- | --- |
| Design and create the XDM schema | Data Engineer |
| Set up the streaming endpoint | Data Engineer |
| Configure unitary and business events (**Administration > Events**) | Data Engineer or Admin |
| Use events in a journey | Journey practitioner |
| Configure audience qualification events (selected on the canvas) | Journey practitioner |

>[!NOTE]
>
>Events are one of three building blocks of journey configuration, alongside Data Sources and Actions. For a complete overview and configuration checklist, see [Configure journeys: Data Sources, Events, and Actions](../configuration/about-data-sources-events-actions.md).

You can configure three types of events: **Unitary events**, **Business events**, and **Audience qualification events**.

➡️ [Discover this feature in video](#video)

## Unitary events {#unitary-events}

**Unitary** events are linked to a person. They relate to the behavior of a person (for example, a person bought a product, visited a shop, exited a website, etc.) or something happening linked to a person (for example, a person reached 10,000 loyalty points). This is what [!DNL Journey Optimizer] will listen to in journeys to orchestrate the best next actions. Unitary events can be rule-based or system generated. [Learn how to create a unitary event](../event/about-creating.md).

**Schema requirement:** An XDM ExperienceEvent schema with a person-based primary identity. Enabling the schema and dataset for **Real-Time Customer Profile** is not required to trigger a journey. It is required only to store the event data in Real-Time Customer Profile, for example to use it for segmentation, profile lookups, or profile attributes. [Learn more](../event/experience-event-schema.md)

**Example:** A customer adds items to their cart and closes the browser. A cart-abandoned event fires, the profile enters the journey in real time, and receives a recovery email one hour later.

Conditions in the journey can use the context of the event that triggered it. To base a condition on earlier behavior, for example a customer who viewed onboarding but has not registered, build an audience or a computed attribute upstream. [Learn more about experience events in journeys](../building-journeys/exp-event-lookup.md)

>[!NOTE]
>
>Unitary journeys include a reentrance guardrail: by default, a profile cannot reenter the same journey for 5 minutes after it entered it. This default is the **[!UICONTROL Reentrance wait period]** of the journey, which you can change. For example, if an event triggers a journey at 12:01 for a profile and another arrives at 12:03, the journey does not restart for that profile. [Learn more about reentrance](../building-journeys/entry-management.md)

## Business events {#business-events}

**Business** events are not linked to a specific profile. For example, it can be a news alert, a sports update, a flight change or cancellation, an inventory update, weather events, etc. While these events are not specific to a profile, they may be of interest to any number of profiles: individuals subscribed to particular news topics, passengers on a flight, shoppers interested in an out-of-stock product, etc. Business events are always rule-based. When you drop a business event in a journey, it automatically adds a **Read audience** activity right after. [Learn how to create a business event](../event/about-creating-business.md).

**Schema requirement:** A time-series XDM schema with a non-person primary identity, and the `_id` and `timestamp` fields populated. Plan for the **Read Audience** activity to take up to one hour to process after the event is received.

**Example:** An airline cancels a flight. A business event fires, [!DNL Journey Optimizer] reads the audience of affected passengers, and sends each a rebooking notification.

## Audience qualification events {#audience-qualification-events}

An **audience qualification** event is triggered when a profile enters or exits an audience. For example, a customer crossing a loyalty spend threshold enters the Gold tier audience — that qualification triggers the journey for that profile in real time (for streaming audiences) or at the next batch evaluation. Unlike unitary events, audience qualification lets you build complex triggering logic using the full power of audience definitions, without requiring implementation changes to send a new event. Learn more on [audience qualification events](../building-journeys/audience-qualification-events.md).

**Schema requirement:** No additional schema required — the event relies on existing audience definitions already built in Adobe Experience Platform.

**Example:** A customer's loyalty spend crosses the Gold tier threshold. Their profile qualifies for the Gold audience, the journey triggers automatically, and sends a welcome reward.

>[!NOTE]
>
>Audience qualification events are not configured in **Administration > Events** — they are selected directly on the journey canvas as the first step of a journey.

## Event types at a glance {#event-comparison}

| | Unitary event | Business event | Audience qualification event |
| --- | --- | --- | --- |
| **Linked to a profile?** | Yes — triggered by a specific individual's action. | No — triggered by an external occurrence not tied to one person. | Yes — triggered when a profile enters or exits an audience. |
| **Entry behavior** | One profile enters the journey in real time. | Multiple profiles enter via an automatic Read Audience step. | One profile enters when audience membership changes. |
| **Typical use cases** | Cart abandonment recovery, form submission, app login, loyalty milestone. | Flight cancellation, stock replenishment alert, breaking news, weather event. | Re-engagement of lapsed customers, loyalty tier changes, VIP offboarding flows. |
| **How it starts the journey** | Event-based entry — no audience needed. | Business event + automatic Read Audience (added by Journey Optimizer). | Profile enters or exits a defined audience. |
| **Multiple per journey?** | Yes — you can listen to several unitary events across journey steps. | No — only one business event per journey, placed at the start. | Yes — can be combined with other activities. |
| **Event ID type** | Rule-based or system-generated. | Always rule-based. | No event ID — based on audience membership evaluation. |
| **Configured in Administration?** | Yes | Yes | No — selected directly on the journey canvas. |

>[!NOTE]
>
>A journey can contain only **one** business event, which must be the first activity. Journey Optimizer automatically adds a **Read Audience** activity after it to define which profiles receive the journey triggered by that event.

## Event ID type {#event-id-type}

For **business** events, the event ID type is always rule-based. 

For **unitary** events, there are two types of event ID:

* **Rule-based** events: this type of event does not generate an eventID. Using the simple expression editor, you simply define a rule which will be used by the system to identify the relevant events that will trigger your journeys. This rule can be based on any field available in the event payload, for example the profile's location or the number of items added to the profile's cart. 

   >[!CAUTION]
   >
   >A capping rule is defined for rule-based events. It limits the number of qualified events that Journey Optimizer can process to 5,000 per second for a given organization. This is the same limit as the one described in [Event throughput limits](#event-throughput). Refer to your Journey Optimizer license for your entitlement.

* **System-generated** events: these events require an eventID. This eventID field is automatically generated when creating the event. The system pushing the event should not generate an ID, it should pass the one available in the payload preview. 

>[!NOTE]
>
>Only streamed events can trigger journeys. The following **cannot** be used to trigger a journey:
>
>* Events ingested in batch
>* Events inserted via **Query Service**
>* Events from internal [!DNL Journey Optimizer] datasets (Message Feedback, Email Tracking, and similar)
>
>If you cannot get streamed events, build an audience based on those events and use a **Read Audience** activity instead. This data does not necessarily need to go to Real-Time Customer Profile. To use the events for segmentation, enable the dataset for **Real-Time Customer Profile**.

## How to choose {#choose-event-type}

Use the following criteria to select the right event type for your journey — the key question is: **are you triggering an action for one specific person, or broadcasting to many profiles?** [Learn more on journey types](../building-journeys/journey.md#journey-types).

Each event type maps to a specific journey pattern:

| Event type | Journey pattern |
| --- | --- |
| Unitary event | Real-time, single-profile journey — triggers immediately when a person acts |
| Business event | Broadcast journey — targets many profiles via an automatic Read Audience step |
| Audience qualification event | Segment-triggered journey — fires when a profile enters or exits an audience |

* **Choose a unitary event** when the trigger is tied to a specific individual — for example, a purchase, a form submission, or a loyalty milestone. Unitary events require a person-based primary identity in the schema and start the journey immediately for that profile. [Learn how to configure a unitary event](../event/about-creating.md).

* **Choose a business event** when the trigger is a global occurrence — for example, a product restock, a price drop, or a flight cancellation — and you want to broadcast to a set of profiles related to that signal. Business events must be the first step in the journey and automatically target profiles via a **Read Audience** activity. They require a time-series schema with a non-people primary identity and the `_id` and `timestamp` fields. Plan for the **Read Audience** activity to take up to one hour to process after the event is received. [Learn how to configure a business event](../event/about-creating-business.md).

* **Choose an audience qualification event** when the trigger is a profile entering or exiting an audience, and you need more complex segmentation logic than a single event can provide — for example, re-engaging lapsed customers who just met a spend threshold, or triggering an offboarding flow when a VIP member drops out of the loyalty tier. [Learn more on audience qualification events](../building-journeys/audience-qualification-events.md).

>[!CAUTION]
>
>Business events cannot be used in the same journey as unitary events or audience qualification activities.

## Key constraints {#key-constraints}

Use this summary to plan your implementation before configuring events.

| Constraint | Details |
| --- | --- |
| Throughput limit | 5,000 events per second for each of the three independent lanes (Profile & Organisational events, technical events for Unitary journeys, technical events for Read Audience based journeys), per organization, across all sandboxes. [Learn more](#event-throughput) |
| Reentrance block | By default, a profile cannot reenter the same unitary journey for 5 minutes (configurable with the reentrance wait period) |
| Business events per journey | Maximum 1, must be the first step |
| Mix business + unitary in one journey | Not supported |
| Batch events | Cannot trigger journeys — use a **Read Audience** activity instead |
| Audience qualification — Administration | Not configured in **Administration > Events** — selected directly on the journey canvas |
| Edit a live event | Can only change the name, description, or add payload fields |

## How events reach Journey Optimizer {#data-cycle}

Events must be sent to [!DNL Journey Optimizer] as POST calls through [Adobe Experience Platform Streaming Ingestion APIs](https://experienceleague.adobe.com/docs/experience-platform/xdm/api/getting-started.html){target="_blank"}. The payload must follow XDM formatting. For request limits, see the [Streaming ingestion overview](https://experienceleague.adobe.com/en/docs/experience-platform/ingestion/streaming/overview){target="_blank"}.

Both authenticated and unauthenticated streaming modes are supported. Batch-ingested events and events from internal [!DNL Journey Optimizer] datasets (message feedback, email tracking, and similar) cannot be used to trigger journeys — use a **Read Audience** activity instead for those use cases.

After arriving through Streaming Ingestion APIs, events flow into an internal service called Pipeline and then into Adobe Experience Platform. If the event schema has the Real-Time Customer Profile flag enabled and the dataset also has the Real-Time Customer Profile flag, the event also flows into Real-Time Customer Profile. Profile enablement is optional: it only determines whether the event data is stored in Real-Time Customer Profile. It does not affect whether the event can trigger a journey.

## Event duplication handling {#event-duplication}

Event duplication can occur in various scenarios, such as, but not limited to:

* Internal auto-scaling of infrastructure for executing journeys. Occasionally, data can be rebalanced due to cloud infrastructure volatility.
* Due to duplication from Adobe Experience Platform, as described in [Event duplication](https://experienceleague.adobe.com/en/docs/experience-platform/collection/use-cases/event-duplication){target="_blank"}.

[!DNL Journey Optimizer] is designed to support "at-least-once" processing. Consequently, event duplication may occur in limited, rare situations.

## Event throughput limits {#event-throughput}

Adobe Journey Optimizer enforces throughput limits through three independent lanes. Each lane has its own quota of **5,000 events per second**, at an organization level across all sandboxes. The quota of a lane is not shared with the other lanes.

| Lane | Events included | Limit |
|---|---|---|
| **[Profile & Organisational events](#profile-org-events)** | Events emitted by the organization or by profiles: external unitary events, audience qualification events, reaction events, business events, and analytics events. | 5,000 events per second |
| **[Technical events for Unitary journeys](#technical-events)** | Technical events emitted by Unitary journeys: resume events, wait node completion events, and quiet hours based events. | 5,000 events per second |
| **[Technical events for Read Audience based journeys](#technical-events)** | Technical events emitted by Read Audience based journeys: resume events, wait node completion events, and quiet hours based events. | 5,000 events per second |

These limits apply to all events used in active journeys, which includes **Live**, **Dry run**, **Closed** and **Paused** journeys. A dry run is a journey publication mode that runs your journey against real production data without contacting customers. [Learn more about Journey Dry run](../building-journeys/journey-dry-run.md). When the limit of a lane is reached, new events of that lane get queued and processed at 5,000 per second until the queue is drained.

For more details on journey processing rates and how different journey types impact throughput, [learn more on journey processing rates](../building-journeys/entry-management.md#journey-processing-rate).

### Profile & Organisational events {#profile-org-events}

The following types of events are counted toward the **Profile & Organisational events** quota:

* **External Unitary Events**: Includes both rule-based and system-generated events. If the same raw event qualifies for multiple rule definitions, each matched rule counts as a separate event toward the quota.

* **Audience Qualification Events**: If the same streaming audience is used in multiple journeys, each usage counts separately. For instance, using the same audience in an audience qualification activity in two journeys results in two counted events.

* **Reaction Events**: Events triggered by profile reactions (email opened, email clicked, etc.) within a journey.

* **Business Events**: Events not tied to a specific profile, but to a business-related event.

* **Analytics Events**: If the [integration with Adobe Analytics to trigger journeys](about-analytics.md) has been enabled, these events are also included.

>[!NOTE]
>
>These events also count toward the **Profile & Organisational events** quota when they are used in journeys based on read audiences.

### Technical events {#technical-events}

Technical events are emitted by the journeys themselves. They are counted toward the quota of the lane that matches the journey type: **Technical events for Unitary journeys** or **Technical events for Read Audience based journeys**. This quota is not shared with the **Profile & Organisational events** quota.

The following types of events are technical events:

* **Resume Events**: Technical event triggered when a profile resumes from a paused journey. Learn more about [resuming paused journeys](../building-journeys/journey-pause.md#journey-resume-steps).

* **Wait Node Completion Events**: When a profile exits a wait node, a technical event is generated to resume the journey.

* **Quiet Hours based events**: [Quiet hours](../conflict-prioritization/quiet-hours.md) let you define time-based exclusions for Email, Mobile message, Push, and WhatsApp channels. They ensure that no messages are sent during specific periods of time, helping you respect customer preferences and compliance requirements.

## Updating and deleting an event {#update-event}


To avoid breaking existing journeys, when you edit an event used in a **Draft**, **Live** or **Closed** journey, you can only change the name, the description or add payload fields. 

Any event used in **Live** or **Closed** journeys cannot be deleted. To delete a used event, you must stop journeys using it, and/or remove it from the Draft journeys where it is used. You can check the **[!UICONTROL Used in]** field. It displays the number of journeys that use that particular event. You can click the **[!UICONTROL View journeys]** button to display the list of corresponding journeys.

## Frequently asked questions {#faq}

**Can I use the same event in multiple journeys?**
Yes — several journeys can listen to the same event simultaneously.

**Can I combine a business event and a unitary event in the same journey?**
No — business events cannot be used in the same journey as unitary events or audience qualification activities.

**Do I need to configure anything for audience qualification events?**
No — audience qualification events are not configured in **Administration > Events**. Select the audience directly on the journey canvas as the first step.

**Can I use batch-ingested data to trigger a journey?**
No — only streamed events can trigger journeys. For batch data, build an audience and use a **Read Audience** activity instead.

**My journey is not triggering — what should I check?**

* Confirm that events are streamed — batch-ingested events cannot trigger journeys.
* For rule-based events, verify that the rule condition matches the incoming payload fields.
* Check that the journey is in **Live** status and that the profile meets any entry conditions.

## Next steps {#next-steps}

* [Configure a unitary event](../event/about-creating.md)
* [Configure a business event](../event/about-creating-business.md)
* [Learn more on audience qualification events](../building-journeys/audience-qualification-events.md)
* [Manage journey entry and reentrance](../building-journeys/entry-management.md)

>[!TIP]
>
>If your journey is not triggering, verify that events are streamed — batch-ingested events cannot trigger journeys.

## How-to videos {#video}

Learn how to configure an event, specify the streaming endpoint and the payload for an event.

>[!VIDEO](https://video.tv.adobe.com/v/336253?quality=12)

Understand the applicable use cases for business events. Learn how to build a journey using a business event and which best practices to apply.

>[!VIDEO](https://video.tv.adobe.com/v/334234?quality=12)

{{$include /help/_includes/do-not-localize/event/ai-augmented-about-events.md}}
