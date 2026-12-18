---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains the three journey event types (unitary, business, and audience qualification), their schema requirements, their key constraints, and how to choose the right one for a use case.

**Intents:**

* Understand the difference between unitary events, business events, and audience qualification events.
* Choose the right event type for a journey.
* Check the schema requirements of each event type before configuring events.
* Understand the event ID types (rule-based and system-generated) of unitary events.
* Plan an implementation around the event throughput limits and other key constraints.
* Know what can be changed in an event used in a journey, and when an event can be deleted.

**Glossary:**

* **Unitary event** *(product-specific)*: an event linked to a person. It relates to the behavior of a person (for example, a person bought a product) or something happening linked to a person (for example, a person reached 10,000 loyalty points).
* **Business event** *(product-specific)*: an event not linked to a specific profile, for example a news alert, a flight change or cancellation, or an inventory update. It may be of interest to any number of profiles.
* **Audience qualification event** *(product-specific)*: an event triggered when a profile enters or exits an audience.
* **Event ID type** *(product-specific)*: for unitary events, rule-based or system-generated; for business events, always rule-based.
* **Rule-based event** *(product-specific)*: an event that does not generate an eventID. You define a rule, with the simple expression editor, that the system uses to identify the relevant events that will trigger your journeys. The rule can be based on any field available in the event payload.
* **System-generated event** *(product-specific)*: an event that requires an eventID. The eventID field is automatically generated when creating the event. The system pushing the event should not generate an ID; it should pass the one available in the payload preview.
* **Lane** *(product-specific)*: one of the three independent throughput lanes: Profile & Organisational events, Technical events for Unitary journeys, and Technical events for Read Audience based journeys. The quota of a lane is not shared with the other lanes.
* **Technical events** *(product-specific)*: events emitted by the journeys themselves: resume events, wait node completion events, and quiet hours based events.
* **Dry run** *(product-specific)*: a journey publication mode that runs your journey against real production data without contacting customers.
* **Pipeline** *(product-specific)*: the internal service that events flow into after arriving through Streaming Ingestion APIs, before they flow into Adobe Experience Platform.

**Guardrails:**

* Throughput: 5,000 events per second for each of the three independent lanes, per organization, across all sandboxes. When the limit of a lane is reached, new events of that lane get queued and processed at 5,000 per second until the queue is drained.
* Rule-based events: a capping rule limits the number of qualified events that Journey Optimizer can process to 5,000 per second for a given organization. Refer to your Journey Optimizer license for your entitlement.
* Business events per journey: a journey can contain only one business event (hard limit), which must be the first activity.
* Business events cannot be used in the same journey as unitary events or audience qualification activities.
* Only streamed events can trigger journeys. Events ingested in batch, events inserted via Query Service, and events from internal Journey Optimizer datasets (Message Feedback, Email Tracking, and similar) cannot trigger a journey.
* Reentrance: by default, a profile cannot reenter the same unitary journey for 5 minutes after it entered it (default). This is the Reentrance wait period of the journey, which you can change.
* Read Audience processing: plan for the Read Audience activity to take up to one hour to process after a business event is received.
* Editing an event used in a Draft, Live or Closed journey: you can only change the name, the description, or add payload fields.
* Deleting an event: any event used in Live or Closed journeys cannot be deleted. To delete a used event, you must stop journeys using it, and/or remove it from the Draft journeys where it is used.

**Prerequisites and permissions:**

* Event configuration is mandatory and must be performed by a Data Engineer or an Administrator.
* Before configuring events, make sure you have: the Journey Optimizer Administrator or Data Engineer role, an XDM ExperienceEvent schema, an active streaming endpoint, and access to the correct sandbox.
* Unitary event schema: an XDM ExperienceEvent schema with a person-based primary identity.
* Business event schema: a time-series XDM schema with a non-person primary identity, and the `_id` and `timestamp` fields populated.
* Audience qualification event schema: no additional schema required; the event relies on existing audience definitions already built in Adobe Experience Platform.
* Enabling the schema and dataset for Real-Time Customer Profile is not required to trigger a journey. It is required only to store the event data in Real-Time Customer Profile, for example to use it for segmentation, profile lookups, or profile attributes.
* Events must be sent to Journey Optimizer as POST calls through Adobe Experience Platform Streaming Ingestion APIs, and the payload must follow XDM formatting. Both authenticated and unauthenticated streaming modes are supported.

**Applicability:**

* The throughput limits apply to all events used in active journeys, which includes Live, Dry run, Closed and Paused journeys.
* Unitary events and business events are configured in Administration > Events. Audience qualification events are not configured there; they are selected directly on the journey canvas as the first step of a journey.

**Terminology:**

* Canonical name: Experience Data Model — Acronym: XDM.
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform.
* Synonyms: "Administrator" = "Admin" (the role that, with the Data Engineer, configures unitary and business events).
* Do not confuse: "unitary event" (linked to a person, one profile enters the journey) ≠ "business event" (not linked to a specific profile, multiple profiles enter via an automatic Read Audience step).
* Do not confuse: "rule-based event" (does not generate an eventID) ≠ "system-generated event" (requires an eventID).
* Do not confuse: "Profile & Organisational events" lane (events emitted by the organization or by profiles) ≠ "Technical events for Unitary journeys" and "Technical events for Read Audience based journeys" lanes (events emitted by the journeys themselves).

**FAQ:**

* **Can I use the same event in multiple journeys?** Yes. Several journeys can listen to the same event simultaneously.
* **Can I combine a business event and a unitary event in the same journey?** No. Business events cannot be used in the same journey as unitary events or audience qualification activities.
* **Do I need to configure anything for audience qualification events?** No. Audience qualification events are not configured in Administration > Events. Select the audience directly on the journey canvas as the first step.
* **Can I use batch-ingested data to trigger a journey?** No. Only streamed events can trigger journeys. For batch data, build an audience and use a Read Audience activity instead.
* **Do I need to enable the event schema for Real-Time Customer Profile to trigger a journey?** No. Profile enablement only determines whether the event data is stored in Real-Time Customer Profile.
* **Can event duplication occur?** Yes. Journey Optimizer is designed to support "at-least-once" processing, so event duplication may occur in limited, rare situations.

**Troubleshooting:**

* **My journey is not triggering:** confirm that events are streamed, because batch-ingested events cannot trigger journeys. For rule-based events, verify that the rule condition matches the incoming payload fields. Check that the journey is in Live status and that the profile meets any entry conditions.

**Examples:**

* Unitary event: a customer adds items to their cart and closes the browser. A cart-abandoned event fires, the profile enters the journey in real time, and receives a recovery email one hour later.
* Business event: an airline cancels a flight. A business event fires, Journey Optimizer reads the audience of affected passengers, and sends each a rebooking notification.
* Audience qualification event: a customer's loyalty spend crosses the Gold tier threshold. Their profile qualifies for the Gold audience, the journey triggers automatically, and sends a welcome reward.
* Reentrance: if an event triggers a journey at 12:01 for a profile and another arrives at 12:03, the journey does not restart for that profile.
* Throughput counting: using the same streaming audience in an audience qualification activity in two journeys results in two counted events.

**Best practices:**

* To choose an event type, ask whether you are triggering an action for one specific person, or broadcasting to many profiles.
* Choose a unitary event when the trigger is tied to a specific individual, for example a purchase, a form submission, or a loyalty milestone.
* Choose a business event when the trigger is a global occurrence, for example a product restock, a price drop, or a flight cancellation, and you want to broadcast to a set of profiles related to that signal.
* Choose an audience qualification event when the trigger is a profile entering or exiting an audience, and you need more complex segmentation logic than a single event can provide.
* If you cannot get streamed events, build an audience based on those events and use a Read Audience activity instead.

**Related pages:**

* For event requirements and limitations (streaming, Query Service, batch ingestion): [Journey guardrails - Events](/help/using/start/guardrails.md)
* For a complete overview and configuration checklist of Data Sources, Events, and Actions: [Configure journeys: Data Sources, Events, and Actions](/help/using/configuration/about-data-sources-events-actions.md)
* To create a unitary event: [Learn how to create a unitary event](/help/using/event/about-creating.md)
* To create a business event: [Learn how to create a business event](/help/using/event/about-creating-business.md)
* For audience qualification events: [Learn more on audience qualification events](/help/using/building-journeys/audience-qualification-events.md)
* For reentrance and journey processing rates: [Manage journey entry and reentrance](/help/using/building-journeys/entry-management.md)
* To choose between journey types: [Learn more on journey types](/help/using/building-journeys/journey.md)
* For the Dry run publication mode: [Learn more about Journey Dry run](/help/using/building-journeys/journey-dry-run.md)
* For resume events: [resuming paused journeys](/help/using/building-journeys/journey-pause.md)
* For quiet hours based events: [Quiet hours](/help/using/conflict-prioritization/quiet-hours.md)
* For Analytics events counted in the throughput quota: [integration with Adobe Analytics to trigger journeys](/help/using/event/about-analytics.md)

**Personas:**

* **developer:** Can send events to Journey Optimizer through Adobe Experience Platform Streaming Ingestion APIs, in authenticated or unauthenticated streaming mode. For system-generated events, the system pushing the event should not generate an ID; it should pass the one available in the payload preview. Business events require a time-series XDM schema with a non-person primary identity, and the `_id` and `timestamp` fields populated. The page states that events must be sent as POST calls and that the payload must follow XDM formatting. Where: "How events reach Journey Optimizer".
* **admin:** Can configure unitary and business events in Administration > Events. When an event is used in a Draft, Live or Closed journey, can only change the name, the description or add payload fields. The page states that each of the three lanes has a quota of 5,000 events per second, at an organization level across all sandboxes. Where: "Guardrails".

**Onboarding:**

* **Level:** Intermediate, Experienced
* **First minimal step:** Configure unitary and business events in Administration > Events.

+++

<!-- ai-section-version: 1 | source-hash: 14600e41 -->
