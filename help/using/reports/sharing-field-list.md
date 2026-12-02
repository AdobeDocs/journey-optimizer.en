---
solution: Journey Optimizer
product: journey optimizer
title: Step event field list
description: Step event field list
feature: Journeys, Reporting
topic: Content Management
role: Developer, Admin
level: Experienced
exl-id: e96efa67-ee47-40b9-b680-f5119d8c3481
TQID: 'https://experienceleague.adobe.com/7sYxw--oKKa6SnRgoXnwFxme5n-6L4pe9SR-AKZOmHA'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: b49ca41f-eb7a-4f4b-abeb-a97c06fd0c04
    internal-label: Track and monitor
  - id: d998adac-2f81-400b-a669-d07bb196e4eb
    internal-label: Journeys
  - id: a9f73820-6899-47c2-a597-3fec28ab756a
    internal-label: Reporting
subfeature_v2:
  - id: d145add9-d5b9-481b-aa8a-e15e6bb7f813
    internal-label: Performance monitoring
  - id: a7289281-9ae4-47b1-b8cf-4028b98af776
    internal-label: Deliverability
  - id: b5afe8bf-bda6-41b5-ba06-922638872d63
    internal-label: Metrics catalog
role_v2:
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: c1579802-ddd4-4214-8a91-97b2066abe11
    internal-label: Troubleshooting
---
# Step event field list {#sharing-field-list}

>[!BEGINSHADEBOX]

**On this page:** Reference the journey step event fields organized by category, including debug, journey, profile, and service event fields, and troubleshoot discarded event types.

>[!ENDSHADEBOX]

Step event fields are organized by category.

* Debug information fields
* Journey fields
* Profile fields
* Service event fields

For the identityMap attribute, the primary identity is defined by default as "primary = true".

## debugInfo {#debuginfo-field}

|Field name|Type|Description|
|---|---|------------|
|requestId|String|The request Id used by Journey Optimizer to track the flow of a request.|

## journey {#journey-field}

This field group is used in the journey schema (in relation with journeyStepEvent). It contains the following fields:

|Field name|Type|Description|
|---|---|------------|
|ID|String|Identifier for the given Journey|
|VersionID|String|Id of the journey version. This id represents the identity of a journey|
|name|String|Name of the journey|
|description|String|Description of the journey|
|version|String|version, represented as `major`.`minor`|

## profile {#profile-field}

This field group is specific to journeyStepEvent: this event is in relation with journey, and does not have the identityMap, describing the profile identity, if any.

For journeyStepEvent, we need also to add fields related to the identity:

|Field name|Type|Description|
|---|---|------------|
|ID|String|Profile identifier identifies the profile sent/used in a journey. E.g., foo@adobe.com.|
|namespace|String|This field describes the Namespace referenced by the Profile used in the Journey. E.g., Email, ECID|

## serviceEvents {#servicevents-field}

This mixin contains all fields corresponding to a profile export job. These events are generated per **Read Audience** activity to track the lifecycle of audience export operations (queued, started, finished, errors). Unlike regular step events, serviceEvents are not tied to individual profiles but to the Read Audience node itself, which means they may not have an associated profile identifier. 

|Field name|Type|Description|
|---|---|------------|
|ID|String|The identifier of the audience export job triggered|
|status|String|The status of audience export job: queued, started, finished|
|exportCountTotal|Integer|The max possible value of audience export job|
|exportCountRealized|Integer|The actual number of audiences exported through the job|
|exportCountFailed|Integer|The number of audiences that failed while exporting through the job|
|exportSegmentID|String|The identifier of the audience being exported|
|eventType|String|The event type indicating whether it is an error event or info event: Info, Error|
|eventCode|String|The error code indicating the reason for corresponding eventType|

Learn more about eventTypes [in this section](#discarded-events).

## stepEvents {#stepevents-field}

This category contains the original step event fields. Refer to this [section](../reports/sharing-legacy-fields.md).


## Troubleshoot discarded event types in Journey step events {#discarded-events}

When querying journey step events for records with `eventCode = 'discard'`, you may encounter several eventTypes. 

Below are definitions, common causes, and troubleshooting steps for the most frequent discard `eventTypes`:

* **EXTERNAL_KEY_COMPUTATION_ERROR**: The system could not compute a unique identifier (external key) for the customer from the event data.

    **Common causes**: Missing or malformed customer identifiers (e.g., email, customer ID) in the event payload.
    
    **Troubleshooting**: Check event configuration for required identifiers, ensure event data is complete and correctly formatted.

* **NO_INTERESTED_JOURNEYS_FOR_SEGMENTMEMBERSHIP_EVENT**: A segment qualification event was received, but no journeys are configured to respond to this segment.

    **Common causes**: No journeys use the segment as a trigger, journeys are in draft/stopped state, or segment IDs do not match.
    
    **Troubleshooting**: Ensure at least one journey is live and configured for the segment, verify segment IDs.

* **JOURNEY_INSTANCE_ID_NOT_CREATED**: The system failed to create a journey instance for the customer.

    **Common causes**: Duplicate events, high event volume, system resource constraints.
    
    **Troubleshooting**: Implement deduplication, avoid traffic spikes, optimize journey design, [contact support](../start/user-interface.md#support-ticket-guidelines) if persistent.

* **maxInstanceStackEventsReached**: The journey runtime reached the internal per-profile event stack limit of 10 events for a given journey version.

    **Common causes**: The profile's journey instance is blocked on a long-running step (for example, long waits, slow enrichments, or custom action retries) and events for the same profile, also being used in that journey, pile up beyond the 10-event limit.

    **Troubleshooting**: Reduce long-running steps on paths that can re-trigger frequently, debounce or deduplicate upstream events, and split long scenarios into multiple journeys. This is a safety guardrail and the limit is not configurable; additional events are discarded until the stack drains. For more guidance, see [Events discarded due to a blocked journey instance](../building-journeys/troubleshooting-execution.md#max-instance-stack-events-reached).

* **reentranceNotAllowed**: The state machine rejected a profile's attempt to re-enter a journey because re-entrance was not allowed. This discard record alone does not show that a new journey instance started or that the Start node ran.

    **Troubleshooting**: Check whether the profile entered the same journey ID within the last 91 days, including through another version. See [Re-entrance across journey versions](../building-journeys/entry-management.md#reentrance-versions).

* **EVENT_WITH_NO_JOURNEY**: An event was received but no active journey is configured to respond to it.

    **Common causes**: Event name/ID mismatch, journey not published, wrong sandbox/organization, test mode/profile mismatch.
    
    **Troubleshooting**: Verify event and journey configuration, check journey status, use debugging tools.

* For discards happening in paused journeys:

    * **PAUSED_JOURNEY_VERSION**: Discards that occurred at the point of journey entrance
    * **JOURNEY_IN_PAUSED_STATE**: Discards which happened when profiles are in a journey

    Learn more about these events and how to troubleshoot them in the [Pause a Journey section](../building-journeys/journey-pause.md#discards-troubleshoot).

## Additional resources

* [Dataset query samples - Journey Step Event](../data/datasets-query-examples.md#journey-step-event).
* [Examples of queries - Event-based Queries](query-examples.md#event-based-queries).
* [Examples of queries - Business rules queries](query-examples.md#business-rules-queries).
* [Adobe Journey Optimizer Schema Reference](https://experienceleague.adobe.com/en/tools/ajo-schemas){target="_blank"}

{{$include /help/_includes/do-not-localize/reports/ai-augmented-sharing-field-list.md}}
