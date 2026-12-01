---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Learn how to troubleshoot a live journey's execution, including verifying that events are sent, confirming that profiles enter and progress through the journey, and checking that messages are sent successfully.

**Intents:**

* Check that events are properly sent, including whether an API call sent through tools such as Postman is sent correctly.
* Check if people enter the journey when the event is sent successfully but no entrance appears in the journey.
* Troubleshoot test mode transitions, including test profiles that do not progress through the journey in test mode.
* Check how people navigate through the journey and identify where and why a person got stopped.
* Check that messages are sent successfully to individuals who flow the right way in the journey.
* Identify events discarded with the `maxInstanceStackEventsReached` reason by querying journey step events.

**Glossary:**

* **Identity namespace**: used to uniquely identify the test profiles.
* **Journey reporting**: measures people's entrances in a journey in real-time, and measures the progress of individuals inside a journey.
* **`isValidTransition`** *(product-specific)*: a UI-only property found in the journey's technical details. It does not impact backend processing or journey performance.
* **Trace Journey Profile** *(product-specific)*: a skill in Coworker that you can use to investigate a published journey. You can ask how many profiles entered each node and how they split across branches, which profiles errored and why, or what path a single profile followed.
* **Rebalancing**: in the microservices architecture of Adobe Journey Optimizer, an operation that redistributes workload across service instances during periods of high load or system optimization.

**Guardrails:**

* The journey runtime has an internal per-profile event stack limit of 10 events for a specific journey version. It is a safety guardrail that prevents too many pending events from stacking up while another event for the same profile is still being processed, and it is not a time-window or throughput limit.
* In Audience Qualification journeys with streaming audiences, when an Audience Qualification activity is the journey entry point, not all profiles qualifying for the audience will necessarily enter the journey, due to timing factors, quick exits from the audience, or if profiles were already in the audience before publishing.
* For a message sent via a custom action, the only thing that can be checked during journey test is whether the call of the custom action's system leads to an error or not.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Synonyms: "auto-scaling operations" = "rebalancing"
* Do not confuse: `sent` ≠ `delivered` — in Adobe Journey Optimizer, `sent` is the relevant status for successful message delivery outcomes; the `delivered` value is not used in Adobe Journey Optimizer Message Feedback Event datasets.

**FAQ:**

* **Are events pushed directly from the source to journeys?** No. Journeys rely on the streaming ingestion APIs of Adobe Experience Platform. In case of event related issues, you can refer to the Adobe Experience Platform documentation for Streaming ingestion APIs troubleshooting.
* **Which dataset do I query to confirm delivery status or the execution of a custom action?** For an Action activity with a native Journey Optimizer channel selected, query the Message Feedback Event Dataset to confirm delivery status such as `sent` or `bounce`. For custom actions, query the Journey Step Event dataset to confirm that Journey Optimizer executed the action successfully; a successful HTTP call does not by itself confirm that the external system delivered a message.
* **Why do I see multiple journey step event entries with the same journey instance, profile, node, and request ids?** These entries share `profileID`, `instanceID`, `nodeID` and `requestID` but have different `_id` values. They come from rebalancing: the same journey step event may be reprocessed by another service instance, creating a second log entry with a different `_id`. This is an expected system behavior and is working as designed.
* **Do duplicate journey step event entries from rebalancing impact journey execution or message delivery?** No. The impact is limited to logging only. Adobe Journey Optimizer has built-in deduplication mechanisms at the message execution layer that ensure that only one message (such as an email, mobile message or push notification) is sent to each profile, that actions are executed only once, and that journey execution proceeds correctly. You can verify this by querying the `ajo_message_feedback_event_dataset` or checking action execution logs.
* **How can I identify duplicate journey step event entries from rebalancing in my queries?** Check the `_id` field: true system-level duplicates would have the same `_id`, while different `_id` values indicate separate log entries from the rebalancing scenario. Cross-reference with message feedback data to confirm only one message was sent, and use `_id` when counting executions to get accurate counts.
* **What should I do if I observe duplicate journey step event entries from rebalancing?** No action is required: this is normal system behavior, and the duplicate logging does not indicate a problem with your journey configuration or message delivery. If you are building reports or analytics based on journey step events, use `_id` as the primary key for counting unique events, cross-reference with message feedback datasets when analyzing message delivery, and be aware that timing analysis may show entries clustered within seconds of each other.

**Troubleshooting:**

* **An API call sent through tools such as Postman returns an error:** your call has an issue. Check the payload again, the header (and especially the organization ID) and the destination URL. You can ask your administrator for the right URL to hit.
* **Journey fails to enable test mode with error `ERR_MODEL_RULES_16`:** ensure the event used includes an identity namespace when using an Action activity with a channel selected.
* **Event sent successfully but no entrance in the journey:** something goes wrong between the event sending and the event reception in the journey. You can start troubleshooting with these questions: is the journey where you expect the incoming event in test mode or live; did you save your event before copying the payload from the payload preview; does your event payload contain an event id; did you hit the right URL; did you follow the streaming ingestion APIs payload structure, using the payload structure preview in the event configuration pane; did you use the right key-value pairs in the header of your event (`X-gw-ims-org-id` with your organization's ID, and `Content-type` with `application/json`).
* **Event condition and schema data types:** mismatched data types between the event condition (rule) and the event schema (for example, string vs. integer) cause rule evaluation to fail and events to be dropped. Ensure the data types used in your event condition match the event schema.
* **Verify event identity (event-based journey):** confirm that the payload's identity field matches the namespace selected in the event. If the event includes fields for profile matching, verify the letter case and data type in the event condition exactly match the inbound data. To validate your event condition, use the payload preview in the event configuration and ensure the types and values in the rule match the payload structure.
* **Event discarded – qualification condition not met:** for rule-based events, if the qualification condition is not satisfied by the event payload (for example, a required field is empty or missing, or a condition such as `isNotEmpty` on a field fails), the event is received but discarded and the journey is not triggered for that profile. This is expected behavior. Logs and Splunk traces can show that the event was received but discarded because it did not meet the qualification condition, with discard codes such as `notSuitableInitialEvent`. Verify your event payload contains the expected fields and values, and that the rule in the event configuration matches the data you send.
* **Test profiles fail to progress through the journey in test mode, or the visual flow does not display green arrows indicating step progression:** the issue may be related to transition validation.
* **Test profiles enter the journey but do not advance past the initial step:** check the journey start date, the test profile configuration and for an identity namespace mismatch. The most common cause is a journey start date set in the future. Confirm that the profile is correctly flagged as a test profile in Adobe Experience Platform. Always verify your journey timing configuration first when troubleshooting test profile progression.
* **`DISPATCHER DISCARD #16 — unqualified on journey version enablements`:** test profiles are immediately discarded, producing this log entry, if the current time falls outside the journey's configured start and end dates/time window. Events sent outside the journey's active date window are silently discarded with this log entry and no UI error. To resolve: verify the journey start date is not set in the future, ensure the current time falls within the journey's active date window, and if necessary, temporarily set the start date to a time before the current moment for testing, then restore it before publishing.
* **Identity namespace mismatch:** a namespace mismatch causes a silent drop: the event is accepted and returns a success response, but the profile never enters the journey and no error is surfaced in the UI. Ensure the namespace in the Profile Identifier matches the namespace defined in the event schema exactly (case-sensitive).
* **`isValidTransition` set to null in the journey's technical details:** a null value can indicate a journey misconfiguration (the journey start date is set in the future, causing test events to be silently discarded) or a corrupted transition (in rare cases, journey nodes may need to be reconnected). If you encounter persistent transition issues: verify the journey start date is current, deactivate and reactivate test mode, if the issue persists consider duplicating the affected journey nodes and reconnecting them, and for unresolved cases contact support with journey logs, the impacted profile IDs and details about the null transition.
* **A person got stopped in the journey:** check whether it is due to a condition excluding the person (a business user can perform this check if the condition is not too complex), or due to a call to a data source not responding. For a call to a data source not responding: when the journey is in test, this information can be seen in test mode logs; when the journey is live, an administrator can test direct calls to the data source and check the answer received, and can also duplicate the journey and test it.
* **Individuals flow the right way in the journey but do not receive messages they should receive:** you can check if Journey Optimizer has correctly taken into account the request to send the message (business users can access the message supposed to be sent and check if the time of the latest execution corresponds to the execution time of your journey, and can also check the latest API calls/events received), and if Journey Optimizer has successfully sent the message (check the journey reporting to make sure that there are no errors).
* **The call to the external system associated with a custom action does not lead to an error but does not lead to a message sending:** investigate on the external system's side.
* **Events discarded with the `maxInstanceStackEventsReached` reason:** the journey runtime has reached its per-profile event stack limit for a specific journey version. It occurs when the profile's journey instance is blocked on a long-running step (for example, a long wait, enrichment, or custom action retries) and events for the same profile, also being used in that journey, pile up beyond the limit. To identify it, query journey step events where the discard reason equals `maxInstanceStackEventsReached` (for example, in `serviceEvents.stateMachine.eventType` or similar fields). What you can do: reduce long waits or slow steps on paths that can re-trigger frequently; deduplicate or debounce upstream events when possible; split long-running scenarios into multiple journeys to avoid stacking.
* **Metrics displayed in the Overview dashboard do not match the actual number of journeys in the Browse tab:** ensure the journeys in question have had traffic in the last 24 hours, as journeys without recent activity are excluded from the dashboard; check that you have the appropriate access permissions to view all journeys in your organization; allow up to 30 minutes for metrics to refresh after making changes to your journeys. If discrepancies persist, contact Adobe Support with screenshots of both the Overview and Browse tabs for investigation.
* **Tracking URLs in sent emails contain empty placeholders such as `cid=em-acou-adob{}`:** this may indicate that a context field such as `context.system.source.actionId` could not be resolved. This happens when a journey was closed and has not been republished after a relevant product change; only republished journeys correctly populate these context fields in tracking URLs. To resolve this, either republish the journey (create a new version and publish it), or remove the reference to the affected context field from the URL tracking parameters in the channel configuration or email content.

**Examples:**

* Identity namespace for test profiles: if email is used to identify the test profiles, the identity namespace Email should be selected; if the unique identifier is the phone number, the identity namespace Phone should be selected.
* Event condition data type: if the event schema defines `roStatus` as a string, the journey rule must also evaluate it as a string.
* Condition excluding a person in a journey: the condition is "gender = male" and the person is a woman.
* Verifying message delivery for duplicate journey step event entries: select `timestamp`, `_experience.customerJourneyManagement.messageExecution.messageExecutionID` and `_experience.customerJourneyManagement.messageDeliveryfeedback.feedbackStatus` from `ajo_message_feedback_event_dataset`, where `_experience.customerJourneyManagement.messageExecution.journeyVersionID = '<journeyVersionID>'` and `TO_JSON(identityMap) like '%<profileID>%'`, ordered by `timestamp DESC`.
* Counting unique executions in journey step events: `SELECT COUNT(DISTINCT _id) as unique_executions FROM journey_step_events`, where `_experience.journeyOrchestration.stepEvents.journeyVersionID = '<journeyVersionID>'` and `_experience.journeyOrchestration.stepEvents.profileID = '<profileID>'`.

**Related pages:**

* To troubleshoot errors before testing or publishing a journey: [Troubleshoot errors before testing or publishing your journey](/help/using/building-journeys/troubleshooting.md)
* If you are using inbound actions: [Troubleshoot inbound actions in journeys](/help/using/building-journeys/troubleshooting-inbound.md)
* For identity namespaces: [identity namespace](/help/using/audience/get-started-identity.md)
* To preview the payload in the event configuration: [Preview the payload](/help/using/event/about-creating.md)
* If a discarded event is triggered by a custom action from another journey: [Handling discard events and idle-timeouts](/help/using/action/troubleshoot-custom-action.md)
* For Audience Qualification journeys with streaming audiences: [streaming audience qualification timing considerations](/help/using/building-journeys/audience-qualification-events.md)
* For the journey start and end dates: [start and end dates/time](/help/using/building-journeys/journey-properties.md)
* To create test profiles: [how to create test profiles](/help/using/audience/creating-test-profiles.md)
* For details on the Profile Identifier: [Profile Identifier expression format](/help/using/building-journeys/testing-the-journey.md)
* For unresolved transition issues: [contact support](/help/using/start/user-interface.md)
* For the Trace Journey Profile skill: [Learn more about Coworker skills for journeys](/help/using/building-journeys/journeys-coworker-skills.md)
* For discarded event types: [step event field list](/help/using/reports/sharing-field-list.md)
* To choose the correct dataset for your use case: [choose the correct dataset](/help/using/data/datasets-query-examples.md)
* For more information about querying Journey Step Events: [Examples of queries](/help/using/reports/query-examples.md)
* To republish a closed journey: [create a new version and publish it](/help/using/building-journeys/publish-journey.md)
* For URL tracking parameters: [URL tracking parameters](/help/using/email/url-tracking.md)
* For journey step events: [Journey step events](/help/using/reports/journey-step-events-overview.md)
* For error codes: [Error codes reference](/help/using/building-journeys/error-codes-reference.md)

**Personas:**

* **marketer:** Can troubleshoot a live journey by checking that events are sent, that people enter and navigate through the journey, and that messages are sent. Can check whether a condition excluding the person stopped them, a check a business user can perform if the condition is not too complex. Can use the Trace Journey Profile skill in Coworker to investigate a published journey, for example which profiles errored and why. Can check the journey reporting to make sure that there are no errors when individuals flow the right way but do not receive messages. Can verify the journey start date is current and deactivate and reactivate test mode when encountering persistent transition issues. The page states that test profiles are immediately discarded if the current time falls outside the journey's configured start and end dates/time window. Where: "Troubleshooting".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** When troubleshooting test profile progression, verify your journey timing configuration first.
* **Success check:** In test mode, test profiles progress through your journey and the visual flow displays green arrows indicating step progression.
* **Next:** If you are using inbound actions: [Troubleshoot inbound actions in journeys](/help/using/building-journeys/troubleshooting-inbound.md)

+++

<!-- ai-section-version: 1 | source-hash: 3e836a8a -->
