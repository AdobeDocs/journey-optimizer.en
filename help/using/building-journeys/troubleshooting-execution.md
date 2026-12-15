---
solution: Journey Optimizer
product: journey optimizer
title: Troubleshoot your live journey execution
description: Learn how to troubleshoot a live journey by checking that events are sent, that profiles enter and progress, and that messages are delivered
feature: Journeys, Monitoring
topic: Content Management
role: User
level: Intermediate
keywords: troubleshoot, troubleshooting, journey, check, errors
exl-id: fd670b00-4ebb-4a3b-892f-d4e6f158d29e
version: Journey Orchestration
TQID: https://experienceleague.adobe.com/2YZ6Cjph9Le-HtwKdz4GBgEdhwIMPpVtj9yWKlV3hQ4
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d998adac-2f81-400b-a669-d07bb196e4eb
    internal-label: Journeys
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
subfeature_v2:
  - id: d08afb72-92f6-4856-88e3-11ec34313c2f
    internal-label: Event configuration
  - id: fa683eda-48de-4558-af32-2673edcd44fe
    internal-label: Events
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: c1579802-ddd4-4214-8a91-97b2066abe11
    internal-label: Troubleshooting
  - id: cdd65e7e-8839-44a2-bc21-0e03623b5dd1
    internal-label: Optimization
---
# Troubleshoot your live journey execution {#troubleshooting-execution}

>[!BEGINSHADEBOX]

**On this page:** Learn how to troubleshoot a live journey's execution, including verifying that events are sent, confirming profiles enter and progress through the journey, and checking that messages are delivered.

>[!ENDSHADEBOX]

In this section, learn how to troubleshoot journey events, check if profiles entered your journey, how they navigate through it, and if messages are sent.

You can also troubleshoot errors before testing or publishing a journey. Learn how in [Troubleshoot errors before testing or publishing your journey](troubleshooting.md).

If you are using inbound actions, learn how to troubleshoot them in [Troubleshoot inbound actions in journeys](troubleshooting-inbound.md).

## Check that events are properly sent {#checking-that-events-are-properly-sent}

The starting point of a journey is always an event. You can perform tests using tools such as Postman.

You can check if the API call you send through these tools is sent correctly or not. If you get an error back, it means that your call has an issue. Check the payload again, the header (and especially the organization ID) and the destination URL. You can ask your administrator what the right URL to hit is.

Events are not pushed directly from the source to journeys. Indeed, journeys rely on [!DNL Adobe Experience Platform]'s streaming ingestion APIs. As a result, in case of event related issues, you can refer to [[!DNL Adobe Experience Platform] documentation](https://experienceleague.adobe.com/docs/experience-platform/ingestion/streaming/troubleshooting.html){target="_blank"} for Streaming ingestion APIs troubleshooting.

If your journey fails to enable test mode with error `ERR_MODEL_RULES_16`, ensure the event used includes an [identity namespace](../audience/get-started-identity.md) when using a channel action.

The identity namespace is used to uniquely identify the test profiles. For example, if email is used to identify the test profiles, the identity namespace **Email** should be selected. If the unique identifier is the phone number, then the identity namespace **Phone** should be selected.

## Check if people enter the journey {#checking-if-people-enter-the-journey}

Journey reporting measures people's entrances in a journey in real-time.

If you are successfully sending the event but see no entrance in the journey, it means that something goes wrong between the event sending and the event reception in the journey.

You can start troubleshooting with the questions below:

* Are you sure the journey where you expect the incoming event is in test mode or live?
* Did you save your event before copying the payload from the payload preview?
* Does your event payload contain an event id?
* Did you hit the right URL?
* Did you follow the streaming ingestion APIs payload structure, using the payload structure preview in the event configuration pane? See [Preview the payload](../event/about-creating.md#preview-the-payload).
* Did you use the right key-value pairs in the header of your event?

    ```
    X-gw-ims-org-id - your organization's ID
    Content-type - application/json
    ```

* **Event condition and schema data types** - Ensure the data types used in your event condition (rule) match the event schema. Mismatched types (for example, string vs. integer) cause rule evaluation to fail and events to be dropped. See [Verify event identity](#verify-event-identity-and-rule-data-types).

* **Event discarded – qualification condition not met** - For rule-based events, if the **qualification condition** is not satisfied by the event payload (for example, a required field is empty or missing, or a condition such as `isNotEmpty` on a field fails), the event is **received but discarded** and the journey is not triggered. Logs and Splunk traces can show that the event was received but discarded because it did not meet the qualification condition, with discard codes such as `notSuitableInitialEvent`. This is expected behavior: if the qualification condition is not met, the event will be discarded and the journey will not be triggered for that profile. Verify your event payload contains the expected fields and values, and that the rule in the event configuration matches the data you send. If the event is triggered by a **custom action** from another journey, see [Handling discard events and idle-timeouts](../action/troubleshoot-custom-action.md#handling-discard-events-and-idle-timeouts) in custom action troubleshooting.

>
>**For Audience Qualification journeys with streaming audiences**: If you are using an Audience Qualification activity as the journey entry point, be aware that not all profiles qualifying for the audience will necessarily enter the journey due to timing factors, quick exits from the audience, or if profiles were already in the audience before publishing. Learn more about [streaming audience qualification timing considerations](audience-qualification-events.md#streaming-entry-caveats).

### Verify event identity {#verify-event-identity-and-rule-data-types}

When configuring an event-based journey, confirm that the payload's identity field matches the [namespace selected in the event](../event/about-creating.md#select-the-namespace). If the event includes fields for profile matching, verify the **letter case** and **data type** in the event condition exactly match the inbound data. For example, if the event schema defines `roStatus` as a string, the journey rule must also evaluate it as a string. Mismatched data types (for example, string vs. integer) cause rule evaluation to fail and valid events to be dropped. Similarly, if the event has a **qualification condition** (for example, a field must be non-empty), events that do not satisfy that condition are **discarded** and do not trigger the journey; logs may show discard codes such as `notSuitableInitialEvent`.

To validate your event condition in [!DNL Journey Optimizer], use the payload preview in the event configuration and ensure the types and values in the rule match the payload structure. Learn how to [preview the payload](../event/about-creating.md#preview-the-payload) and [configure rule-based events](../event/about-creating.md).

## Troubleshoot test mode transitions {#troubleshooting-test-transitions}

If test profiles fail to progress through your journey in test mode or the visual flow does not display green arrows indicating step progression, the issue may be related to transition validation. This section provides guidance on diagnosing and resolving common test mode issues.

### Test profiles not progressing {#test-profiles-not-progressing}

If test profiles enter the journey but do not advance past the initial step, check the following:

* **Journey start date** - The most common cause is when the journey's start date is set in the future. Test profiles are immediately discarded if the current time falls outside the journey's configured [start and end dates/time](journey-properties.md#dates) window, producing the log entry: `DISPATCHER DISCARD #16 — unqualified on journey version enablements`. To resolve:
    * Verify the journey start date is not set in the future
    * Ensure the current time falls within the journey's active date window
    * If necessary, temporarily set the start date to a time before the current moment for testing, then restore it before publishing

* **Test profile configuration** - Confirm that the profile is correctly flagged as a test profile in [!DNL Adobe Experience Platform]. See [how to create test profiles](../audience/creating-test-profiles.md) for more information.

* **Identity namespace mismatch** - A namespace mismatch causes a silent drop: the event is accepted and returns a success response, but the profile never enters the journey and no error is surfaced in the UI. Ensure the namespace in the **Profile Identifier** matches the namespace defined in the event schema exactly (case-sensitive). See the [Profile Identifier expression format](testing-the-journey.md#trigger-events-prerequisites) for details.

### Null transition indicators {#null-transition-indicators}

During technical troubleshooting, you may encounter an `isValidTransition` property set to null in the journey's technical details. This UI-only property does not impact backend processing or journey performance. However, a null value can indicate:

* **Journey misconfiguration** - The journey start date is set in the future, causing test events to be silently discarded
* **Corrupted transition** - In rare cases, journey nodes may need to be reconnected

If you encounter persistent transition issues:

1. Verify the journey start date is current
1. Deactivate and reactivate test mode
1. If the issue persists, consider duplicating the affected journey nodes and reconnecting them
1. For unresolved cases, [contact support](../start/user-interface.md#support-ticket-guidelines) with journey logs, the impacted profile IDs, and details about the null transition

>[!NOTE]
>
>Events sent outside the journey's active date window are silently discarded with the log entry `DISPATCHER DISCARD #16 — unqualified on journey version enablements` and no UI error. Always verify your journey timing configuration first when troubleshooting test profile progression.

## Check how people navigate through the journey {#checking-how-people-navigate-through-the-journey}

Journey reporting measures the progress of individuals inside a journey. It is easy to identify where and why a person got stopped.

Check the following:

* Is it due to a condition excluding the person? For example, the condition is "gender = male" and the person is a woman. This check can be performed by a business user if the condition is not too complex.
* Is it due to a call to a data source not responding? When the journey is in test, this information can be seen in test mode logs. When the journey is live, an administrator can test direct calls to the data source and check the answer received. An administrator can also duplicate the journey and test it.

>[!BEGINSHADEBOX]

![Coworker icon](../start/assets/coworker-icon.png){width="20"} **Ask Coworker** - If you have access to Coworker, you can also use the **Trace Journey Profile** skill to investigate a published journey. Ask how many profiles entered each node and how they split across branches, which profiles errored and why, or what path a single profile followed.

Try this prompt: *Show me profile [ID or email]'s path through [Journey Name], including why it went down each branch.*

[Explore Coworker skills for journeys](journeys-coworker-skills.md#trace-journey-profile)

>[!ENDSHADEBOX]

## Events discarded due to a blocked journey instance {#max-instance-stack-events-reached}

If you see events discarded with the `maxInstanceStackEventsReached` reason, the journey runtime has reached its internal per-profile event stack limit of 10 events for a specific journey version. This is a safety guardrail that prevents too many pending events from stacking up while another event for the same profile is still being processed.

This is **not** a time-window or throughput limit. It occurs when the profile's journey instance is blocked on a long-running step (for example, a long wait, enrichment, or custom action retries) and events for the same profile, also being used in that journey, pile up beyond the 10-event limit.

To identify it, query journey step events where the discard reason equals `maxInstanceStackEventsReached` (for example, in `serviceEvents.stateMachine.eventType` or similar fields). Learn more about discarded event types in the [step event field list](../reports/sharing-field-list.md#discarded-events). For the fields of the journey step events, see the [Adobe Journey Optimizer Schema Reference](https://experienceleague.adobe.com/en/tools/ajo-schemas){target="_blank"}.

**What you can do**

* Reduce long waits or slow steps on paths that can re-trigger frequently.
* Deduplicate or debounce upstream events when possible.
* Split long-running scenarios into multiple journeys to avoid stacking.

## Check that messages are sent successfully {#checking-that-messages-are-sent-successfully}

If individuals flow the right way in the journey but do not receive messages they should receive, you can check if:

* [!DNL Journey Optimizer] has correctly taken into account the request to send the message. Business users can access the message supposed to be sent and check if the time of the latest execution corresponds to the execution time of your journey. They can also check the latest API calls/events received.
* [!DNL Journey Optimizer] has successfully sent the message. Check the journey reporting to make sure that there are no errors.

In case of a message sent via a custom action, the only thing that can be checked during journey test is the fact that the call of the custom action's system leads to an error or not. If the call to the external system associated with the custom action does not lead to an error but does not lead to a message sending, investigate on the external system's side.

>[!NOTE]
>
>For native Journey Optimizer channel actions, query the Message Feedback Event Dataset to confirm delivery status such as `sent` or `bounce`. In Adobe Journey Optimizer, `sent` is the relevant status for successful message delivery outcomes; the `delivered` value is not used in Adobe Journey Optimizer Message Feedback Event datasets. For custom actions, query the Journey Step Event dataset to confirm that Journey Optimizer executed the action successfully — a successful HTTP call does not by itself confirm that the external system delivered a message. Learn how to [choose the correct dataset](../data/datasets-query-examples.md#choose-the-correct-dataset) for your use case.

## Understanding duplicate entries in Journey step events {#duplicate-step-events}

Use this section to understand why duplicate rows can appear in journey step events.

### Why do I see multiple entries with the same journey instance, profile, node, and request ids? {#duplicate-entries-why}

When querying journey step events data, you may occasionally observe what appears to be duplicate log entries for the same journey execution. These entries share identical values for:

* `profileID` - The profile identity
* `instanceID` - The journey instance identifier  
* `nodeID` - The specific journey node
* `requestID` - The request identifier

However, these entries have **different `_id` values**, which is the key indicator that distinguishes this scenario from actual data duplication.

### What causes this behavior? {#duplicate-entries-cause}

This occurs due to backend auto-scaling operations (also called "rebalancing") in [!DNL Adobe Journey Optimizer]'s microservices architecture. During periods of high load or system optimization:

1. A journey step event begins processing and is logged to the Journey Step Events dataset
2. An auto-scaling operation redistributes workload across service instances
3. The same event may be reprocessed by another service instance, creating a second log entry with a different `_id`

This is an expected system behavior and is **working as designed**.

### Is there any impact on journey execution or message delivery? {#duplicate-entries-impact}

**No.** The impact is limited to logging only. [!DNL Adobe Journey Optimizer] has built-in deduplication mechanisms at the message execution layer that ensure:

* Only one message (email, mobile message, push notification, etc.) is sent to each profile
* Actions are executed only once
* Journey execution proceeds correctly

You can verify this by querying the `ajo_message_feedback_event_dataset` or checking action execution logs - you will see that only one message was actually sent, despite the duplicate journey step event entries.

### How can I identify these cases in my queries? {#duplicate-entries-queries}

When analyzing journey step events data:

1. **Check the `_id` field**: True system-level duplicates would have the same `_id`. Different `_id` values indicate separate log entries from the rebalancing scenario described above.

2. **Verify message delivery**: Cross-reference with message feedback data to confirm only one message was sent:

    ```sql
    SELECT
      timestamp,
      _experience.customerJourneyManagement.messageExecution.messageExecutionID,
      _experience.customerJourneyManagement.messageDeliveryfeedback.feedbackStatus
    FROM ajo_message_feedback_event_dataset
    WHERE
      _experience.customerJourneyManagement.messageExecution.journeyVersionID = '<journeyVersionID>'
      AND TO_JSON(identityMap) like '%<profileID>%'
    ORDER BY timestamp DESC;
    ```

3. **Group by unique identifiers**: When counting executions, use `_id` to get accurate counts:

    ```sql
    SELECT
      COUNT(DISTINCT _id) as unique_executions
    FROM journey_step_events
    WHERE
      _experience.journeyOrchestration.stepEvents.journeyVersionID = '<journeyVersionID>'
      AND _experience.journeyOrchestration.stepEvents.profileID = '<profileID>'
    ```

### What should I do if I observe this? {#duplicate-entries-action}

This is normal system behavior and **no action is required**. The duplicate logging does not indicate a problem with your journey configuration or message delivery. 

If you are building reports or analytics based on journey step events:

* Use `_id` as the primary key for counting unique events
* Cross-reference with message feedback datasets when analyzing message delivery
* Be aware that timing analysis may show entries clustered within seconds of each other

For more information about querying Journey Step Events, see [Examples of queries](../reports/query-examples.md).

## Troubleshoot dashboard metric discrepancies {#dashboard-metrics}

If the metrics displayed in the **Overview** dashboard do not match the actual number of journeys in the **Browse** tab, verify the following:

* Ensure the journeys in question have had traffic in the last 24 hours, as journeys without recent activity are excluded from the dashboard.
* Check that you have the appropriate access permissions to view all journeys in your organization.
* Allow up to 30 minutes for metrics to refresh after making changes to your journeys.

If discrepancies persist, [contact Adobe Support](../start/user-interface.md#support-ticket-guidelines) with screenshots of both the Overview and Browse tabs for investigation.

## Tracking parameters showing empty placeholders in closed journeys {#tracking-parameters-closed-journeys}

If tracking URLs in sent emails contain empty placeholders such as `cid=em-acou-adob{}`, this may indicate that a context field such as `context.system.source.actionId` could not be resolved. This happens when a journey was closed and has not been republished after a relevant product change — only republished journeys correctly populate these context fields in tracking URLs.

To resolve this, either republish the journey ([create a new version and publish it](publish-journey.md#journey-create-new-version)), or remove the reference to the affected context field from the [URL tracking parameters](../email/url-tracking.md) in the channel configuration or email content.

## Related topics {#related}

* [Troubleshoot errors before testing or publishing your journey](troubleshooting.md)
* [Troubleshoot inbound actions in journeys](troubleshooting-inbound.md)
* [Journey step events](../reports/journey-step-events-overview.md)
* [Error codes reference](error-codes-reference.md)

{{$include /help/_includes/do-not-localize/building-journeys/ai-augmented-troubleshooting-execution.md}}
