---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains the three types of journey events (unitary events, business events and audience qualification events), their schema requirements, their key constraints and throughput limits, and how to choose the right one for your use case.

**Intents:**

* Choose between a unitary event, a business event and an audience qualification event, based on whether you are triggering an action for one specific person or broadcasting to many profiles.
* Identify who configures each event type and where: unitary and business events in Administration > Events, audience qualification events selected directly on the journey canvas.
* Check the schema requirement of each event type before configuring events.
* Plan an implementation within the key constraints: throughput lanes, reentrance, business events per journey and streamed events.
* Update or delete an event that is used in journeys.
* Check why a journey is not triggering.

**Glossary:**

* **Unitary event** *(product-specific)*: An event linked to a person. It relates to the behavior of a person (for example, a person bought a product, visited a shop or exited a website) or to something happening linked to a person (for example, a person reached 10,000 loyalty points). Journey Optimizer listens to it in journeys to orchestrate the best next actions. Unitary events can be rule-based or system generated. One profile enters the journey in real time, and you can listen to several unitary events across journey steps.
* **Business event** *(product-specific)*: An event not linked to a specific profile, for example a news alert, a sports update, a flight change or cancellation, an inventory update or weather events. While not specific to a profile, it may be of interest to any number of profiles, such as passengers on a flight. Business events are always rule-based.
* **Audience qualification event** *(product-specific)*: An event triggered when a profile enters or exits an audience. The qualification triggers the journey for that profile in real time (for streaming audiences) or at the next batch evaluation. Unlike unitary events, audience qualification lets you build complex triggering logic using the full power of audience definitions, without requiring implementation changes to send a new event. It has no event ID: it is based on audience membership evaluation. Audience qualification events are not configured in Administration > Events; they are selected directly on the journey canvas as the first step of a journey.
* **Rule-based events** *(product-specific)*: An event ID type that does not generate an eventID. Using the simple expression editor, you define a rule that the system uses to identify the relevant events that trigger your journeys. The rule can be based on any field available in the event payload, for example the profile's location or the number of items added to the profile's cart. Business events are always rule-based; unitary events can be rule-based or system-generated.
* **System-generated events** *(product-specific)*: Unitary events that require an eventID. The eventID field is automatically generated when creating the event. The system pushing the event should not generate an ID; it should pass the one available in the payload preview.
* **Read Audience activity** *(product-specific)*: An activity that Journey Optimizer automatically adds right after a business event in a journey, to define which profiles receive the journey triggered by that event. The page also recommends a Read Audience activity, with an audience built on those events, when you cannot get streamed events.
* **Dry run** *(product-specific)*: A journey publication mode that runs your journey against real production data without contacting customers.
* **Technical events** *(product-specific)*: Events emitted by the journeys themselves: Resume Events (triggered when a profile resumes from a paused journey), Wait Node Completion Events (generated to resume the journey when a profile exits a wait node) and Quiet Hours based events.
* **Quiet hours** *(product-specific)*: Time-based exclusions for the Email, Mobile message, Push and WhatsApp channels. They ensure that no messages are sent during specific periods of time.
* **Reaction Events** *(product-specific)*: Events triggered by profile reactions (email opened, email clicked, etc.) within a journey.
* **At-least-once processing**: Journey Optimizer is designed to support "at-least-once" processing. Consequently, event duplication may occur in limited, rare situations.

**Guardrails:**

* Journey Optimizer enforces throughput limits through three independent lanes. Each lane has its own quota of 5,000 events per second, at an organization level across all sandboxes, and the quota of a lane is not shared with the other lanes.
* The Profile & Organisational events lane includes events emitted by the organization or by profiles: external unitary events, audience qualification events, reaction events, business events and analytics events. Analytics events are included if the integration with Adobe Analytics to trigger journeys has been enabled.
* The Technical events for Unitary journeys lane includes the resume events, wait node completion events and quiet hours based events emitted by Unitary journeys.
* The Technical events for Read Audience based journeys lane includes the resume events, wait node completion events and quiet hours based events emitted by Read Audience based journeys.
* The throughput limits apply to all events used in active journeys, which includes Live, Dry run, Closed and Paused journeys. When the limit of a lane is reached, new events of that lane get queued and processed at 5,000 per second until the queue is drained.
* If the same raw event qualifies for multiple rule definitions, each matched rule counts as a separate event toward the Profile & Organisational events quota.
* If the same streaming audience is used in multiple journeys, each usage counts separately: using the same audience in an audience qualification activity in two journeys results in two counted events.
* The events of the Profile & Organisational events lane also count toward its quota when they are used in journeys based on read audiences.
* A capping rule is defined for rule-based events: it limits the number of qualified events that Journey Optimizer can process to 5,000 per second for a given organization. This is the same limit as the event throughput limits. Refer to your Journey Optimizer license for your entitlement.
* Unitary journeys include a reentrance guardrail: by default, a profile cannot reenter the same journey for 5 minutes after it entered it (default). This default is the Reentrance wait period of the journey, which you can change. For example, if an event triggers a journey at 12:01 for a profile and another arrives at 12:03, the journey does not restart for that profile.
* A journey can contain only one business event, which must be the first activity.
* Business events cannot be used in the same journey as unitary events or audience qualification activities.
* Plan for the Read Audience activity of a business event journey to take up to one hour to process after the event is received.
* Only streamed events can trigger journeys. Events ingested in batch, events inserted via Query Service and events from internal Journey Optimizer datasets (Message Feedback, Email Tracking, and similar) cannot be used to trigger a journey.
* When you edit an event used in a Draft, Live or Closed journey, you can only change the name, the description or add payload fields.
* Any event used in Live or Closed journeys cannot be deleted. To delete a used event, you must stop journeys using it, and/or remove it from the Draft journeys where it is used.

**Prerequisites and permissions:**

* Before configuring events, make sure you have the Journey Optimizer Administrator or Data Engineer role, an XDM schema with Real-Time Customer Profile enabled, an active streaming endpoint, and access to the correct sandbox.
* Event configuration is mandatory and must be performed by a Data Engineer or an Administrator.
* The Data Engineer designs and creates the XDM schema and sets up the streaming endpoint. A Data Engineer or Admin configures unitary and business events (Administration > Events). A Journey practitioner uses events in a journey and configures audience qualification events (selected on the canvas).
* A unitary event requires an XDM ExperienceEvent schema with a person-based primary identity and Real-Time Customer Profile enabled.
* A business event requires a time-series XDM schema with a non-person primary identity, and the `_id` and `timestamp` fields populated.
* An audience qualification event requires no additional schema: the event relies on existing audience definitions already built in Adobe Experience Platform.
* Events must be sent to Journey Optimizer as POST calls through Adobe Experience Platform Streaming Ingestion APIs. The payload must follow XDM formatting, and the event schema must have Real-Time Customer Profile enabled. Both authenticated and unauthenticated streaming modes are supported.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Experience Data Model — Acronym: XDM
* Canonical name: Read Audience — variants: Read audience
* Canonical name: eventID — variants: event ID
* Canonical name: non-person primary identity — variants: non-people primary identity
* Canonical name: System-generated events — variants: system generated

**FAQ:**

* **Can I use the same event in multiple journeys?** Yes. Several journeys can listen to the same event simultaneously, and you can use multiple events in different steps of a journey.
* **Can I combine a business event and a unitary event in the same journey?** No. Business events cannot be used in the same journey as unitary events or audience qualification activities.
* **Do I need to configure anything for audience qualification events?** No. Audience qualification events are not configured in Administration > Events. Select the audience directly on the journey canvas as the first step.
* **Can I use batch-ingested data to trigger a journey?** No. Only streamed events can trigger journeys. If you cannot get streamed events, build an audience based on those events and use a Read Audience activity instead. To use events for segmentation only, enable the dataset for Real-Time Customer Profile.
* **How do I see which journeys use an event?** The Used in field displays the number of journeys that use that particular event. Select the View journeys button to display the list of corresponding journeys.
* **When can event duplication occur?** Event duplication can occur in various scenarios, such as, but not limited to, internal auto-scaling of infrastructure for executing journeys (data can occasionally be rebalanced due to cloud infrastructure volatility) and duplication from Adobe Experience Platform.

**Troubleshooting:**

* **The journey is not triggering:** Verify that your event schema has Real-Time Customer Profile enabled. Confirm that events are streamed, because batch-ingested events cannot trigger journeys. For rule-based events, verify that the rule condition matches the incoming payload fields. Check that the journey is in Live status and that the profile meets any entry conditions.

**Examples:**

* Unitary event: a customer adds items to their cart and closes the browser. A cart-abandoned event fires, the profile enters the journey in real time, and receives a recovery email one hour later.
* Business event: an airline cancels a flight. A business event fires, Journey Optimizer reads the audience of affected passengers, and sends each a rebooking notification.
* Audience qualification event: a customer's loyalty spend crosses the Gold tier threshold. Their profile qualifies for the Gold audience, the journey triggers automatically, and sends a welcome reward.
* Typical use cases of unitary events include cart abandonment recovery, form submission, app login and loyalty milestone; of business events, flight cancellation, stock replenishment alert, breaking news and weather event; of audience qualification events, re-engagement of lapsed customers, loyalty tier changes and VIP offboarding flows.

**Related pages:**

* For event requirements and limitations (streaming, Query Service, batch ingestion): [Journey guardrails - Events](/help/using/start/guardrails.md)
* For a complete overview and configuration checklist of Data Sources, Events, and Actions: [Configure journeys: Data Sources, Events, and Actions](/help/using/configuration/about-data-sources-events-actions.md)
* To create or configure a unitary event: [Learn how to create a unitary event](/help/using/event/about-creating.md)
* To create or configure a business event: [Learn how to create a business event](/help/using/event/about-creating-business.md)
* To learn more on audience qualification events: [audience qualification events](/help/using/building-journeys/audience-qualification-events.md)
* For reentrance, journey entry and journey processing rates: [Learn more about reentrance](/help/using/building-journeys/entry-management.md)
* For journey types: [Learn more on journey types](/help/using/building-journeys/journey.md)
* For the Dry run publication mode: [Learn more about Journey Dry run](/help/using/building-journeys/journey-dry-run.md)
* For analytics events counted toward the Profile & Organisational events quota: [integration with Adobe Analytics to trigger journeys](/help/using/event/about-analytics.md)
* For Resume Events: [resuming paused journeys](/help/using/building-journeys/journey-pause.md)
* For Quiet Hours based events: [Quiet hours](/help/using/conflict-prioritization/quiet-hours.md)

**Personas:**

* **developer:** Can send events to Journey Optimizer; events must be sent as POST calls through Adobe Experience Platform Streaming Ingestion APIs, and the payload must follow XDM formatting. Can use both authenticated and unauthenticated streaming modes. The page states that batch-ingested events and events from internal Journey Optimizer datasets cannot be used to trigger journeys. Where: "How events reach Journey Optimizer".
* **admin:** Can only change the name, the description or add payload fields when editing an event used in a Draft, Live or Closed journey. Can check the Used in field, which displays the number of journeys that use that particular event. Can select the View journeys button to display the list of corresponding journeys. The page states that any event used in Live or Closed journeys cannot be deleted. Where: "Updating and deleting an event".

**Onboarding:**

* **Level:** Intermediate, Experienced
* **First minimal step:** Configure unitary and business events in Administration > Events.
* **Next:** When you are ready to configure a unitary event: [Configure a unitary event](/help/using/event/about-creating.md); When you are ready to configure a business event: [Configure a business event](/help/using/event/about-creating-business.md)

+++

<!-- ai-section-version: 1 | source-hash: d3efc3c6 -->
