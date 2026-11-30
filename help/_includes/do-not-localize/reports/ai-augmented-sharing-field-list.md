---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page lists the journey step event fields of the debugInfo, journey, profile and serviceEvents categories, points to the original step event fields of the stepEvents category, and describes the most frequent discard eventTypes found in journey step events, with their common causes and troubleshooting steps.

**Intents:**

* Look up the step event fields of the debugInfo, journey, profile and serviceEvents categories, with their name, type and description.
* Find the identity fields (ID and namespace) that the profile field group adds for journeyStepEvent.
* Track the lifecycle of the audience export operations of a Read Audience activity with the serviceEvents fields.
* Find where the original step event fields of the stepEvents category are described.
* Troubleshoot the discard eventTypes found when querying journey step events for records with `eventCode = 'discard'`.

**Glossary:**

* **requestId** *(product-specific)*: String field of the debugInfo category that contains the request Id used by Journey Optimizer to track the flow of a request.
* **journey field group** *(product-specific)*: Field group used in the journey schema (in relation with journeyStepEvent). It contains the fields ID (identifier for the given Journey), VersionID (Id of the journey version; this Id represents the identity of a journey), name, description and version.
* **profile field group** *(product-specific)*: Field group specific to journeyStepEvent. journeyStepEvent is in relation with journey and does not have the identityMap. For journeyStepEvent, the profile field group adds fields related to the identity: ID, the profile identifier that identifies the profile sent/used in a journey (for example, foo@adobe.com), and namespace, which describes the Namespace referenced by the Profile used in the Journey (for example, Email, ECID).
* **identityMap**: Attribute describing the profile identity. For the identityMap attribute, the primary identity is defined by default as `primary = true`.
* **serviceEvents** *(product-specific)*: Mixin that contains all fields corresponding to a profile export job, including ID, status (queued, started, finished), exportCountTotal, exportCountRealized, exportCountFailed, exportSegmentID (the identifier of the audience being exported), eventType and eventCode. These events are generated per Read Audience activity to track the lifecycle of audience export operations (queued, started, finished, errors). Unlike regular step events, serviceEvents are not tied to individual profiles but to the Read Audience activity itself, which means they may not have an associated profile identifier.
* **stepEvents** *(product-specific)*: Category that contains the original step event fields.

**Guardrails:**

* The journey runtime has an internal per-profile event stack limit of 10 events for a given journey version (hard limit). This limit is a safety guardrail and is not configurable; additional events are discarded until the stack drains.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Read Audience activity — variants: Read Audience node

**FAQ:**

* **How is the journey version represented in the journey field group?** The version field is a String represented as `major`.`minor`.
* **Which identity fields does the profile field group add for journeyStepEvent?** ID, the profile identifier, and namespace, which describes the Namespace referenced by the Profile used in the Journey.
* **How is the primary identity defined for the identityMap attribute?** By default, the primary identity is defined as `primary = true`.
* **Why may serviceEvents not have an associated profile identifier?** serviceEvents are not tied to individual profiles but to the Read Audience activity itself.
* **Is the per-profile event stack limit configurable?** No. The internal per-profile event stack limit of 10 events for a given journey version is a safety guardrail and is not configurable; additional events are discarded until the stack drains.
* **Does a reentranceNotAllowed discard record show that a new journey instance started?** No. This discard record alone does not show that a new journey instance started or that the Start node ran.

**Troubleshooting:**

* When querying journey step events for records with `eventCode = 'discard'`, you may encounter several eventTypes. The entries below describe the most frequent discard eventTypes.
* `EXTERNAL_KEY_COMPUTATION_ERROR`: The system could not compute a unique identifier (external key) for the customer from the event data. Common causes: missing or malformed customer identifiers (for example, email, customer ID) in the event payload. Troubleshooting: check event configuration for required identifiers, ensure event data is complete and correctly formatted.
* `NO_INTERESTED_JOURNEYS_FOR_SEGMENTMEMBERSHIP_EVENT`: A segment qualification event was received, but no journeys are configured to respond to the segment. Common causes: no journeys use the segment as a trigger, journeys are in draft/stopped state, or segment IDs do not match. Troubleshooting: ensure at least one journey is live and configured for the segment, verify segment IDs.
* `JOURNEY_INSTANCE_ID_NOT_CREATED`: The system failed to create a journey instance for the customer. Common causes: duplicate events, high event volume, system resource constraints. Troubleshooting: implement deduplication, avoid traffic spikes, optimize journey design, contact support if persistent.
* `maxInstanceStackEventsReached`: The journey runtime reached the internal per-profile event stack limit for a given journey version. Common causes: the profile's journey instance is blocked on a long-running step (for example, long waits, slow enrichments, or custom action retries) and events for the same profile, also being used in that journey, pile up beyond the limit. Troubleshooting: reduce long-running steps on paths that can re-trigger frequently, debounce or deduplicate upstream events, and split long scenarios into multiple journeys.
* `reentranceNotAllowed`: The state machine rejected a profile's attempt to re-enter a journey because re-entrance was not allowed. Troubleshooting: check whether the profile entered the same journey ID within the last 91 days, including through another version.
* `EVENT_WITH_NO_JOURNEY`: An event was received but no active journey is configured to respond to it. Common causes: event name/ID mismatch, journey not published, wrong sandbox/organization, test mode/profile mismatch. Troubleshooting: verify event and journey configuration, check journey status, use debugging tools.
* `PAUSED_JOURNEY_VERSION` (discards happening in paused journeys): discards that occurred at the point of journey entrance.
* `JOURNEY_IN_PAUSED_STATE` (discards happening in paused journeys): discards which happened when profiles are in a journey.

**Related pages:**

* For the original step event fields of the stepEvents category: About legacy fields (reports/sharing-legacy-fields.md)
* If JOURNEY_INSTANCE_ID_NOT_CREATED discards persist: contact support (start/user-interface.md)
* For more guidance on maxInstanceStackEventsReached discards: Events discarded due to a blocked journey instance (building-journeys/troubleshooting-execution.md)
* For reentranceNotAllowed discards and re-entrance through another journey version: Re-entrance across journey versions (building-journeys/entry-management.md)
* To learn more about PAUSED_JOURNEY_VERSION and JOURNEY_IN_PAUSED_STATE discards and how to troubleshoot them: Pause a Journey section (building-journeys/journey-pause.md)
* For dataset query samples on journey step events: Dataset query samples - Journey Step Event (data/datasets-query-examples.md)
* For event-based query examples: Examples of queries - Event-based Queries (reports/query-examples.md)
* For business rules query examples: Examples of queries - Business rules queries (reports/query-examples.md)

**Personas:**

* **developer:** Can use the serviceEvents fields to track the lifecycle of the audience export operations of a Read Audience activity. Can use the profile field group to get the fields related to the identity for journeyStepEvent, which does not have the identityMap. Can query journey step events for records with `eventCode = 'discard'` and troubleshoot the most frequent discard eventTypes. The page states that serviceEvents are tied to the Read Audience activity, not to individual profiles, and may not have an associated profile identifier. Where: "serviceEvents".
* **admin:** Can check the event configuration for required identifiers when troubleshooting EXTERNAL_KEY_COMPUTATION_ERROR discards. Can verify event and journey configuration and check journey status when troubleshooting EVENT_WITH_NO_JOURNEY discards. Can check, for reentranceNotAllowed discards, whether the profile entered the same journey ID within the last 91 days, including through another version. The page states that the per-profile event stack limit of 10 events for a given journey version is a safety guardrail and is not configurable. Where: "Troubleshoot discarded event types in Journey step events".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Query journey step events for records with `eventCode = 'discard'`.

+++

<!-- ai-section-version: 1 | source-hash: 34711f29 -->
