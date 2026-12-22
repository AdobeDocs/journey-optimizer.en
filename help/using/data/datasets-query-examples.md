---
solution: Journey Optimizer
product: journey optimizer
title: Dataset query examples
description: Dataset query examples
feature: Journeys, Reporting, Use Cases, Datasets, Data Management
topic: Content Management
role: Developer, Admin
level: Experienced
keywords: dataset, optimizer, use cases
exl-id: 26ba8093-8b6d-4ba7-becf-b41c9a06e1e8
TQID: 'https://experienceleague.adobe.com/bbZLNKJ3wg--z3PcVQ4tTvMtuyR7LMsh7qJjrlZ6L7Y'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: aeebb91a-f216-4d5f-8da1-3a7e6f696ed0
    internal-label: Data management activity
  - id: df64005d-8f9a-422e-ba4d-c6f6dc3454b4
    internal-label: Use cases
  - id: d998adac-2f81-400b-a669-d07bb196e4eb
    internal-label: Journeys
  - id: a9f73820-6899-47c2-a597-3fec28ab756a
    internal-label: Reporting
subfeature_v2:
  - id: a1cdc218-59b7-4eef-b5cf-2a7ad74b3371
    internal-label: Journey Optimizer schemas
  - id: d6e5c7fd-c1d6-4137-98cd-138ccde6752f
    internal-label: Datasets
  - id: cf3fbcd7-c075-4ae4-8de5-96e736ab2ea3
    internal-label: Data ingestions
role_v2:
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: a004cc84-67b9-4a33-a3a7-8ec7273ef4dc
    internal-label: Metadata
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: e1e0219c-f879-479f-8427-888ed2a6e9c2
    internal-label: Insights
  - id: ebde5b41-29c9-4f5e-9ef6-1197e85409e3
    internal-label: Data management
---
# Query examples {#query-examples}

>[!BEGINSHADEBOX]

**On this page:** Explore ready-to-use SQL query examples for Journey Optimizer system datasets so you can analyze email and push tracking, message feedback, journey step, and decisioning data for reporting and troubleshooting.

>[!ENDSHADEBOX]

To view the complete list of fields and attributes for each schema, consult the [Adobe Journey Optimizer Schema Reference](https://experienceleague.adobe.com/en/tools/ajo-schemas){target="_blank"}.

See also several commonly used [examples to query Journey Step Events](../reports/query-examples.md).

## Choose the correct dataset {#choose-the-correct-dataset}

Before running a query, confirm which dataset matches the type of action you want to analyze in your journey. Do not ingest customer data into Journey Optimizer system datasets.

1. To check message-delivery feedback for native Journey Optimizer channel actions (such as `sent` or `bounce` statuses), use the [Message Feedback Event Dataset](#message-feedback-event-dataset).
1. To check email interaction events such as opens and clicks, use the [Email Tracking Experience Event Dataset](#email-tracking-experience-event-dataset).
1. To verify that Journey Optimizer executed a custom action, and to inspect its execution status, latency, and error details, use the [Journey Step Event](#journey-step-event) dataset.

>[!NOTE]
>
>A successful custom action HTTP call confirms only that the call completed. It does not confirm that the external system delivered a message. To confirm downstream delivery, check the external system's logs or reporting. Learn how to [troubleshoot your live journey execution](../building-journeys/troubleshooting-execution.md#checking-that-messages-are-sent-successfully).

### If a query returns "Table not provisioned for dataset" {#table-not-provisioned}

This message does not necessarily mean the dataset failed to provision. Before contacting Adobe Support, check the following:

1. In the Datasets workspace, enable **Show system datasets**. System-generated datasets are hidden by default. Learn how to [access datasets](get-started-datasets.md#access).
1. Confirm the exact table name used in your query matches the table name shown in the Datasets workspace for your sandbox.
1. Confirm that the journey action type matches the dataset you are querying. See [Choose the correct dataset](#choose-the-correct-dataset).
1. For datasets that use batch ingestion, such as the Message Feedback Event Dataset, allow up to two hours for data to become available.
1. For custom actions, query the [Journey Step Event](#journey-step-event) dataset rather than expecting a Message Feedback Event record for the external delivery.

>[!NOTE]
>
>The **CJM Consent Service Dataset** and **CJM Push Profile Dataset** are system datasets used by Journey Optimizer for consent and push profile data. They are not available as queryable tables in Query Service, so a query for either dataset can return **Table not provisioned for dataset**. This is expected and does not indicate a provisioning failure. To analyze push delivery and interactions, use the [Message Feedback Event Dataset](#message-feedback-event-dataset) and the [Push Tracking Experience Event Dataset](#push-tracking-experience-event-dataset).

If the dataset should contain data and the table remains unavailable, collect the sandbox name, dataset name, query ID, and timestamp before contacting Adobe Support.

## Choose identifiers for analysis {#choose-identifiers}

The identifier to use depends on what you want to analyze. Before you write a query, check the fields available in your schema in the [Adobe Journey Optimizer Schema Reference](https://experienceleague.adobe.com/en/tools/ajo-schemas){target="_blank"}.

| To analyze | Use | Keep in mind |
|---|---|---|
| A person | The identities in the `identityMap` field of the event. For Journey Step Events, check `profileID` where it is populated, alongside the identities available in the record and your schema. | Namespaces and the position of an identity in the array depend on your configuration. Inspect your own records instead of assuming a fixed namespace or position. In the Message Feedback Event Dataset, `identityMap` reflects only the identity used at runtime. [Learn more about runtime identity in feedback events](#isp-outage-query) |
| Feedback and tracking events for a message | `messageID`, shared by Message Feedback and tracking events | In some journeys, the same `messageID` can be reused. Combine it with other identifiers to count individual sends. [Learn more](#message-feedback-event-dataset) |
| Message and journey metadata | The Entity Dataset, joined to feedback or tracking records | The Entity Dataset is a metadata dataset, not a send or delivery log. [Learn more](#entity-dataset) |

No single identifier works for every pair of datasets. Validate a join on a small sample of records before you rely on it for reporting.

## Email tracking Experience event dataset{#email-tracking-experience-event-dataset}

_Name in the interface: AJO Email Tracking Experience Event Dataset_

System dataset for ingesting email tracking experience events from Journey Optimizer.     

The related schema is AJO Email Tracking Experience Event Schema.

This query shows the counts of different email interactions (opens, clicks) for a given message:

```sql
select
    _experience.customerJourneyManagement.messageInteraction.interactionType AS interactionType,
    count(1) eventCount
from ajo_email_tracking_experience_event_dataset
where
     _experience.customerJourneyManagement.messageExecution.messageExecutionID IN ('UMA-30647505')
group by
    _experience.customerJourneyManagement.messageInteraction.interactionType
```

This query shows the breakdown of counts of different email interactions (opens, clicks) by message for a given journey:

```sql
select
    _experience.customerJourneyManagement.messageExecution.messageExecutionID AS messageExecutionID,
    _experience.customerJourneyManagement.messageInteraction.interactionType AS interactionType,
    count(1) eventCount
from ajo_email_tracking_experience_event_dataset
where
     _experience.customerJourneyManagement.messageExecution.journeyVersionID IN ('0e86ac62-c315-48cc-ab4f-3f8b741ae667')
group by
    _experience.customerJourneyManagement.messageExecution.messageExecutionID,
    _experience.customerJourneyManagement.messageInteraction.interactionType
order by
    _experience.customerJourneyManagement.messageExecution.messageExecutionID,
    _experience.customerJourneyManagement.messageInteraction.interactionType
limit 100;
```

### Landing page events {#landing-page-events}

Landing page tracking records can have the root-level `eventType` value `message.tracked`. This value identifies the event category. It does not by itself identify a visit or a submission. Inspect `_experience.customerJourneyManagement.messageInteraction.interactionType` and `_experience.customerJourneyManagement.messageInteraction.landingpage.landingPageID` to distinguish the action and the page.

This query returns the events recorded with the `message.tracked` event type:

```sql
select
    timestamp,
    eventType,
    _experience.customerJourneyManagement.messageInteraction.interactionType AS interactionType,
    _experience.customerJourneyManagement.messageInteraction.landingpage.landingPageID AS landingPageID
from ajo_email_tracking_experience_event_dataset
where
    eventType = 'message.tracked'
order by
    timestamp
limit 100;
```

To find visits to a specific landing page, add conditions on the full field paths to the `where` clause. The column aliases from the `select` list cannot be used there.

```sql
and _experience.customerJourneyManagement.messageInteraction.interactionType = 'visit'
and _experience.customerJourneyManagement.messageInteraction.landingpage.landingPageID = '<LANDING_PAGE_ID>'
```

Email opens and clicks can be recorded with a different `eventType` value, so do not use `message.tracked` to find all email tracking events. This is not a list of every `eventType` value. For the current field names and paths, see the [Adobe Journey Optimizer Schema Reference](https://experienceleague.adobe.com/en/tools/ajo-schemas){target="_blank"}.

## Message feedback event dataset{#message-feedback-event-dataset}

_Name in the interface: AJO Message Feedback Event Dataset_

The AJO Message Feedback Event Dataset stores message delivery feedback generated by Adobe Journey Optimizer. It supports delivery-feedback analysis across message channels, including Email, Mobile message, Direct Mail, and custom channels. Feedback events can be used for reporting and audience-creation use cases.

The related schema is `AJO Message Feedback Event` Schema.

Join this dataset with the AJO Email Tracking Experience Event Dataset on `messageID`, the correlation ID shared by feedback and tracking events. For example, you can measure opens and clicks for successfully sent messages only, check whether a message without engagement failed to be sent, or align both datasets in an external reporting tool.

>[!NOTE]
>
>* In Adobe Journey Optimizer, `sent` is the value used for successful message delivery outcomes; `delivered` is not used in Message Feedback Event datasets.
>
>* This dataset uses batch ingestion, so data may be delayed by up to 2 hours.
>
>* Channel-specific context fields are not guaranteed to be populated on every event. Use message execution identifiers, feedback status, failure details, timestamps, and identity information as the primary correlation fields.
>
>* [!DNL Journey Optimizer] can append multiple records as delivery events are received for a message. A later event does not update or replace an earlier one in place. The raw status values available depend on the channel and provider, so a message can have multiple records, but not every message produces every status. [Learn more](get-started-datasets.md#system-datasets)

For the complete list of fields, field paths, data types, and descriptions, see the [Adobe Journey Optimizer Schema Reference](https://experienceleague.adobe.com/en/tools/ajo-schemas){target="_blank"}.

### Classify test and non-test executions{#classify-test-executions}

Use the `isTestExecution` field to distinguish test executions from non-test executions when the field is populated.

Before building a query, use the [Adobe Journey Optimizer Schema Reference](https://experienceleague.adobe.com/en/tools/ajo-schemas){target="_blank"} to confirm the current field path, data type, and description for the AJO Message Feedback Event Schema.

Interpret populated values as follows:

| Value | Interpretation |
| ------- | ------- |
| `true` | The message was part of a test execution. |
| `false` | The message was not part of a test execution. |
| `NULL` or missing | No value was recorded for the field. Treat this as unknown unless a channel- and time-specific mapping has been validated. |

Do not automatically convert `NULL` to `false`, and do not assume that every null value represents a production execution. If a reporting implementation has validated that null values represent non-test records for a specific channel or historical period, apply that mapping in a downstream reporting view and document the rule explicitly.

Some historical or channel-specific records may not populate every message-context field. You should therefore test field availability by channel and preserve nulls rather than treating them as empty strings or inferred values.

Run this query only after confirming the `isTestExecution` path in the [Adobe Journey Optimizer Schema Reference](https://experienceleague.adobe.com/en/tools/ajo-schemas){target="_blank"}:

```sql
SELECT
  _experience.customerJourneyManagement.messageProfile.isTestExecution AS isTestExecution,
  _experience.customerJourneyManagement.messageDeliveryfeedback.feedbackStatus AS feedbackStatus,
  COUNT(*) AS eventCount
FROM ajo_message_feedback_event_dataset
GROUP BY
  _experience.customerJourneyManagement.messageProfile.isTestExecution,
  _experience.customerJourneyManagement.messageDeliveryfeedback.feedbackStatus
ORDER BY
  isTestExecution,
  feedbackStatus;
```

This query groups message feedback records by test-execution indicator and delivery-feedback status. The result preserves null or missing `isTestExecution` values so that records without a recorded test-execution value can be reviewed separately.

This query shows the counts of different email feedback status (sent, bounce, etc.) for a given message:

```sql
select
    _experience.customerJourneyManagement.messageDeliveryfeedback.feedbackStatus AS feedbackStatus,
    count(1) eventCount
from ajo_message_feedback_event_dataset
where
     _experience.customerJourneyManagement.messageExecution.messageExecutionID IN ('UMA-30647505')
group by
    _experience.customerJourneyManagement.messageDeliveryfeedback.feedbackStatus;
```

This query shows the breakdown of counts of different email feedback status (sent, bounce, etc.) by message for a given journey:

```sql
select
    _experience.customerJourneyManagement.messageExecution.messageExecutionID AS messageExecutionID,
    _experience.customerJourneyManagement.messageDeliveryfeedback.feedbackStatus AS feedbackStatus,
    count(1) eventCount
from ajo_message_feedback_event_dataset
where
     _experience.customerJourneyManagement.messageExecution.journeyVersionID IN ('0e86ac62-c315-48cc-ab4f-3f8b741ae667')
group by
    _experience.customerJourneyManagement.messageExecution.messageExecutionID,
    _experience.customerJourneyManagement.messageDeliveryfeedback.feedbackStatus
order by
    _experience.customerJourneyManagement.messageExecution.messageExecutionID,
    _experience.customerJourneyManagement.messageDeliveryfeedback.feedbackStatus
limit 100;
```

At aggregate level, domain level report (sorted by top domains): Domain Name, Message Sent, Bounces

```sql
SELECT split_part(_experience.customerJourneyManagement.emailChannelContext.address, '@', 2) AS recipientDomain, SUM( CASE WHEN _experience.customerJourneyManagement.messageDeliveryfeedback.feedbackStatus = 'sent' THEN 1 ELSE 0 END)AS sentCount , SUM( CASE WHEN _experience.customerJourneyManagement.messageDeliveryfeedback.feedbackStatus = 'bounce' THEN 1 ELSE 0 END )AS bounceCount FROM ajo_message_feedback_event_dataset WHERE _experience.customerjourneymanagement.messageprofile.channel._id = 'https://ns.adobe.com/xdm/channels/email' GROUP BY recipientDomain ORDER BY sentCount DESC;
```

Email sends on daily basis:

```sql
SELECT date_trunc('day', TIMESTAMP) AS rolluptimestamp, SUM( CASE WHEN _experience.customerjourneymanagement.messagedeliveryfeedback.feedbackstatus = 'sent' THEN 1 ELSE 0 END) AS sentcount FROM ajo_message_feedback_event_dataset WHERE _experience.customerjourneymanagement.messageprofile.channel._id = 'https://ns.adobe.com/xdm/channels/email' GROUP BY date_trunc('day', TIMESTAMP) ORDER BY rolluptimestamp ASC;
```

Find if a particular email id received an email or not and if not, then what was the error, bounce category, code:

```sql
SELECT _experience.customerjourneymanagement.messagedeliveryfeedback.feedbackstatus AS status, _experience.customerjourneymanagement.messagedeliveryfeedback.messagefailure.reason AS failurereason, _experience.customerjourneymanagement.messagedeliveryfeedback.messagefailure.type AS bouncetype FROM ajo_message_feedback_event_dataset WHERE _experience.customerjourneymanagement.messageprofile.channel._id = 'https://ns.adobe.com/xdm/channels/email' AND _experience.customerjourneymanagement.emailchannelcontext.address = 'user@domain.com' AND TIMESTAMP >= now() - INTERVAL '7' DAY ORDER BY status ASC
```

Find the list of all individual email ids which had a particular error, bounce category or code in the last x hours/days or associated with a particular message delivery:  

```sql
SELECT _experience.customerjourneymanagement.emailchannelcontext.address AS emailid, _experience.customerjourneymanagement.messagedeliveryfeedback.feedbackstatus AS status, _experience.customerjourneymanagement.messagedeliveryfeedback.messagefailure.reason AS failurereason, _experience.customerjourneymanagement.messagedeliveryfeedback.messagefailure.type AS bouncetype FROM ajo_message_feedback_event_dataset WHERE _experience.customerjourneymanagement.messageprofile.channel._id = 'https://ns.adobe.com/xdm/channels/email' AND _experience.customerjourneymanagement.messagedeliveryfeedback.feedbackstatus != 'sent' AND TIMESTAMP >= now() - INTERVAL '10' HOUR AND _experience.customerjourneymanagement.messageexecution.messageexecutionid = 'BMA-45237824' ORDER BY emailid
```

Hard Bounce Rate at aggregate level:

```sql
select hardBounceCount, case when sentCount > 0 then(hardBounceCount/sentCount)*100.0 else 0 end as hardBounceRate from ( select SUM( CASE WHEN _experience.customerJourneyManagement.messageDeliveryfeedback.feedbackStatus = 'bounce' AND _experience.customerJourneyManagement.messageDeliveryfeedback.messageFailure.type = 'Hard' THEN 1 ELSE 0 END)AS hardBounceCount , SUM( CASE WHEN _experience.customerJourneyManagement.messageDeliveryfeedback.feedbackStatus = 'sent' THEN 1 ELSE 0 END )AS sentCount from ajo_message_feedback_event_dataset WHERE _experience.customerjourneymanagement.messageprofile.channel._id = 'https://ns.adobe.com/xdm/channels/email' )
```

Permanent errors grouped by bounce code:

```sql
SELECT _experience.customerjourneymanagement.messagedeliveryfeedback.messagefailure.reason AS failurereason, COUNT(*) AS hardbouncecount FROM ajo_message_feedback_event_dataset WHERE _experience.customerjourneymanagement.messagedeliveryfeedback.feedbackstatus = 'bounce' AND _experience.customerjourneymanagement.messagedeliveryfeedback.messagefailure.type = 'Hard' AND _experience.customerjourneymanagement.messageprofile.channel._id = 'https://ns.adobe.com/xdm/channels/email' GROUP BY failurereason
```

>[!NOTE]
>
>In some journeys, `messageID` may not be unique for each individual delivery. If a journey re-sends the same action to the same profile, the same `messageID` can be reused. Therefore, to accurately track or attribute events at the individual send level, combine the `journeyVersionID`, `journeyActionID`, and `batchInstanceID` (for batch journeys) or `identityMap` fields for more precise uniqueness.


### Identify quarantined addresses after an ISP outage{#isp-outage-query}

In case of an Internet Service Provider (ISP) outage, you need to identify email addresses wrongly marked as bounces (quarantined) for specific domains, during a timeframe. To get those addresses, use the following query:

```sql
SELECT
    _experience.customerJourneyManagement.emailChannelContext.address AS RecipientAddress,
    timestamp AS EventTime,
    _experience.customerJourneyManagement.messageDeliveryfeedback.messageFailure.reason AS "Invalid Recipient"
FROM ajo_message_feedback_event_dataset
WHERE
    eventtype = 'message.feedback' AND
    DATE(timestamp) BETWEEN '<start-date-time>' AND '<end-date-time>' AND
    _experience.customerjourneymanagement.messagedeliveryfeedback.feedbackstatus = 'bounce' AND
    _experience.customerJourneyManagement.emailChannelContext.address ILIKE '%domain.com%'
ORDER BY timestamp DESC;
```

where the format of dates is: `YYYY-MM-DD HH:MM:SS`.

Once identified, remove those addresses from the Journey Optimizer suppression list. [Learn more](../configuration/manage-suppression-list.md#remove-from-suppression-list).

>[!NOTE]
>
>When referencing the identityMap in the Message Feedback Event Dataset, please note that it only reflects the identity used at runtime. For push notifications, a 'sent' event would rely only on the ECID linked to the push token used to send this notification while an 'exclusion' event could rely on a custom identity. For instance, if a profile was excluded because no push token was found, the identity used at the journey or action campaign level will be selected to register this event. If you need additional namespaces (e.g., custom IDs), join these feedback records with a profile-related dataset (eg: profile_snapshot ones) to retrieve the full identity list.


### Troubleshoot malformedNotification errors in push notifications {#malformed-notification-push}

When a push notification payload is rejected because of a missing or invalid field, the failure is recorded in the Message Feedback Event Dataset with a `feedbackStatus` of `error` and a `messageFailure.reason` of `malformedNotification`. The error comes from one of two sources:

* Journey Optimizer detects the problem **before** the notification reaches FCM (Firebase Cloud Messaging) or APNs (Apple Push Notification service). See **Resolution steps**.
* FCM or APNs rejects the notification and returns an error. See **Errors returned by FCM and APNs**.

>[!NOTE]
>
>The `messageFailure.reason` field identifies only the failure category (`malformedNotification`). The dataset does not show which field caused the error, so check each possible cause listed in this section.

**Query to identify malformedNotification errors for push**

Use the following query to retrieve all `malformedNotification` events in the feedback dataset for a given time range. The query returns the execution ID and platform for each affected delivery:

```sql
SELECT
    _experience.customerJourneyManagement.messageExecution.messageExecutionID AS messageExecutionID,
    _experience.customerJourneyManagement.pushChannelContext.platform AS platform,
    _experience.customerJourneyManagement.messageDeliveryfeedback.feedbackStatus AS feedbackStatus,
    _experience.customerJourneyManagement.messageDeliveryfeedback.messageFailure.reason AS failureReason,
    timestamp
FROM ajo_message_feedback_event_dataset
WHERE
    _experience.customerJourneyManagement.messageDeliveryfeedback.feedbackStatus = 'error'
    AND _experience.customerJourneyManagement.messageDeliveryfeedback.messageFailure.reason = 'malformedNotification'
    AND TIMESTAMP >= now() - INTERVAL '7' DAY
ORDER BY timestamp DESC;
```

**Resolution steps**

When Journey Optimizer detects the error before sending, there are six possible causes. Check the following areas in your push channel configuration and journey or campaign setup:

1. **Missing IMS Org** — Verify that the push action is tied to the correct sandbox and that the `imsOrg` value is propagated correctly at execution time.
1. **Empty push token** — Confirm that profiles targeted by the journey or campaign have a valid, non-empty push token registered in their profile. Profiles without a token should be excluded by a pre-journey filter or an audience condition.
1. **Missing or null push provider payload** — Ensure that the message template defines a non-empty notification body. Empty templates or templates that render to null (e.g., due to a failed personalization lookup) produce a null `pushProviderPayload`.
1. **Missing App ID** — Verify that the mobile app surface used in the campaign or journey is correctly configured with a valid App ID in **[!UICONTROL Administration > Channels > Push settings]**.
1. **Missing platform** — Confirm the push surface targets a defined platform (iOS or Android). Surfaces with no platform selected will trigger this error.
1. **Invalid payload JSON** — If you use custom payload fields or advanced JSON personalization, validate the resulting JSON structure. Invalid escaping or unclosed brackets produce an unparseable payload.

**Errors returned by FCM and APNs**

The same `malformedNotification` reason is also recorded when the push provider rejects the notification. The provider returns one of the following errors:

| Platform | Provider error |
|---|---|
| iOS | `PayloadTooLarge`, `PayloadEmpty`, `InvalidPushType`, `BadTopic`, `MissingTopic` |
| Android | `INVALID_ARGUMENT` |

For iOS, the topic is the App ID of your mobile app surface. For the meaning of each error, refer to the [APNs](https://developer.apple.com/documentation/usernotifications/handling-notification-responses-from-apns){target="_blank"} and [FCM](https://firebase.google.com/docs/reference/fcm/rest/v1/ErrorCode){target="_blank"} documentation.

>[!TIP]
>
>To investigate a specific live campaign, filter by `messageExecutionID` and join with the Entity Dataset to correlate the failure with the campaign name and message template. Cross-referencing with the Journey Step Event dataset can also help identify which profiles entered the push action node and whether they had a valid token at that point.


## Push tracking Experience event dataset {#push-tracking-experience-event-dataset}

_Name in the interface: AJO Push Tracking Experience Event Dataset_

Dataset for ingesting mobile tracking experience events for push from Journey Optimizer.       

The related schema is AJO Push Tracking Experience Event Schema.

Query example:

```sql
select _experience.customerJourneyManagement.pushChannelContext.platform, sum(pushNotificationTracking.customAction.value)  from ajo_push_tracking_experience_event_dataset
group by _experience.customerJourneyManagement.pushChannelContext.platform

select  _experience.customerJourneyManagement.pushChannelContext.platform, SUM (_experience.customerJourneyManagement.messageInteraction.offers.offerCount) from ajo_email_tracking_experience_event_dataset
  group by _experience.customerJourneyManagement.pushChannelContext.platform
```

## Journey step event{#journey-step-event}

_Internal name: Journey Step Events (system dataset)_

Dataset for ingesting step events in the journey.     

The related schema is Journey Step Event schema for Journey Orchestration.

>[!NOTE]
>
>For certain reaction-activity records, the following fields can be empty by design:
>
>* `_experience.journeyOrchestration.stepEvents.profileID`
>* `_experience.journeyOrchestration.stepEvents.nodeID`
>
>These reaction records do not require the full correlated details for subsequent journey progression. Empty values in these fields do not necessarily indicate missing or corrupted data.

This query shows the breakdown of action success counts by action label for a given journey:

```sql
select
    _experience.journeyOrchestration.stepEvents.actionName AS actionLabel,
    count(1) actionSuccessCount
from journey_step_events
where
     _experience.journeyOrchestration.stepEvents.journeyVersionID IN ('0e86ac62-c315-48cc-ab4f-3f8b741ae667')
     AND _experience.journeyOrchestration.stepEvents.actionID IS NOT NULL
     AND _experience.journeyOrchestration.stepEvents.actionType IS NOT NULL
     AND _experience.journeyOrchestration.stepEvents.actionExecutionErrorCode IS NULL
group by
    _experience.journeyOrchestration.stepEvents.actionName;   
```

This query shows the breakdown of step entered counts by nodeId & nodeLabel for a given journey. nodeId is included here as nodeLabel can be the same for different journey nodes.

```sql
select
    _experience.journeyOrchestration.stepEvents.nodeID AS nodeID,
    _experience.journeyOrchestration.stepEvents.nodeName AS nodeLabel,
    count(1) stepEnteredCount
from journey_step_events
where
     _experience.journeyOrchestration.stepEvents.journeyVersionID IN ('0e86ac62-c315-48cc-ab4f-3f8b741ae667')
     AND _experience.journeyOrchestration.stepEvents.journeyNodeProcessed = TRUE
     AND _experience.journeyOrchestration.stepEvents.eventID IS DISTINCT FROM 'createInstance'
group by
    _experience.journeyOrchestration.stepEvents.nodeID,
    _experience.journeyOrchestration.stepEvents.nodeName; 
```




This query retrieves which nodes (by nodeID and nodeName) in the journey are associated with the delivery of a message to a profile, using its profile ID and the Message Feedback Event dataset:

```sql
select
    _experience.journeyorchestration.stepevents.nodeID, JSE._experience.journeyorchestration.stepevents.nodeName
from journey_step_events JSE
where 
    _experience.journeyOrchestration.stepEvents.actionID 
    in

    (
    select
        _experience.customerJourneyManagement.messageExecution.journeyActionID
    from  ajo_message_feedback_event_dataset
    where 
        _experience.customerJourneyManagement.messageProfile.messageProfileID = '<PROFILE ID>'
    group by
        _experience.customerJourneyManagement.messageExecution.journeyActionID
    )

group by
    _experience.journeyorchestration.stepevents.nodeID, JSE._experience.journeyorchestration.stepevents.nodeName  
```


See also several commonly used [examples to query Journey Step Events](../reports/query-examples.md). 

Learn how to [troubleshoot discarded event types in journey_step_events](../reports/sharing-field-list.md#discarded-events).

## Decisioning event dataset{#ode-decisionevents}

_Name in the interface: ODE DecisionEvents (system dataset)_

Dataset for ingesting offer propositions to the users.

The related schema is ODE DecisionEvents.

This query shows all the offers returned today:

```sql
SELECT date_format(Decision.Timestamp, 'MM/dd/yyyy') as Date
,HOUR(Decision.timestamp) as Hour
,COUNT(*)  as Count
FROM ode_decisionevents_b699fa78_efec_41b1_99fa_78efecc1b1ef_decision AS Decision
WHERE date_format(Decision.timestamp, 'MM/dd/yyyy') = date_format(CURRENT_DATE, 'MM/dd/yyyy') and Decision._experience.decisioning.propositionDetails.activity[0].id = 'xcore:offer-activity:13ab41890a335ad6'
GROUP BY date_format(Decision.Timestamp, 'MM/dd/yyyy')
,HOUR(Decision.timestamp)
ORDER BY 1, 2 DESC;
```

This query shows the number of times offers were proposed over the last 30 days of a particular activity/decision and its associated offer priority.

```sql
select proposedOffers.id,proposedOffers.name, po._experience.decisioning.ranking.priority, count(proposedOffers.id) as ProposedCount from (
select explode(propositionexplode.selections) AS proposedOffers from
(select explode(_experience.decisioning.propositionDetails) AS propositionexplode,timestamp FROM ode_decisionevents_itca_decisioning_20230925_235340_379  where date_format(timestamp, 'MM/dd/yyyy') >= date_format(DATE_ADD(CURRENT_DATE, -30), 'MM/dd/yyyy') and _experience.decisioning.propositionDetails.activity[0].id = 'xcore:offer-activity:12ae6f35a055c6f0')) a, decision_object_repository_personalized_offers po where proposedOffers.id LIKE 'xcore:personalized-offer%' and po._id=proposedOffers.id
group by proposedOffers.id, proposedOffers.name, po._experience.decisioning.ranking.priority;
```

<!--
## Consent service dataset{#consent-service-dataset}

_Name in the interface: CJM Consent Service Dataset (system dataset)_

Dataset for Journey Optimizer Consent service.

The related schema is CJM Consent Service Schema.

Query to list email IDs that have consented to receive email:

```sql
select key as email FROM (
  select explode(value) FROM (
  select explode(consents.idSpecific)
  from cjm_consent_service_dataset
 )
)
where value.marketing.email.val == 'y'
```

Query to return consent value for an email ID where email ID would be the input:

```sql
select value.marketing.email.val FROM (
  select explode(value) FROM (
  select explode(consents.idSpecific)
  from cjm_consent_service_dataset
 )
```
-->

## Secondary recipient feedback event dataset (BCC){#bcc-feedback-event-dataset}

_Name in the interface: AJO Secondary Recipient Feedback Event Dataset (system dataset). In Query Service, the dataset table may still be named `ajo_bcc_feedback_event_dataset`._

Dataset for email BCC (secondary recipient) messages when BCC archiving is enabled.

Query for all BCC messages within 2 days (for a particular campaign):

```sql
SELECT bcc.*
FROM ajo_bcc_feedback_event_dataset AS bcc
WHERE 
    bcc._experience.customerJourneyManagement.messageExecution.messageExecutionID = '<message-execution-id>' AND 
    bcc.timestamp >= now() - INTERVAL '2' day; 
```

To list the recipients who did not receive a message and who have a BCC entry, use the query in [BCC reporting data](../configuration/archiving-support.md#bcc-reporting).

## Entity Dataset{#entity-dataset}

_Name in the interface: ajo_entity_dataset (system dataset)_

Dataset to store entity metadata for messages sent to the end user.

The related schema is the AJO Entity Record Schema. For field names and paths, see the [Adobe Journey Optimizer Schema Reference](https://experienceleague.adobe.com/en/tools/ajo-schemas){target="_blank"}.

This dataset gives you access to marketer defined metadata which allows you to get better reporting insights when Journey Optimizer datasets are exported out for reporting visualization in external tools. This is achieved using the messageID attribute which helps stitch various datasets such as Message Feedback Dataset and Experience Event Tracking Datasets to get details of a message delivery from sending to tracking at a profile level.

The Entity Dataset is a metadata dataset, not a send or delivery log. It does not record per-send delivery or interaction events. Use the Message Feedback Event Dataset or the Tracking Experience Event Datasets for delivery and interaction analysis.

**Important notes**

* An entry for a message is created after the journey or campaign is published. For journeys, journey tag metadata requires an action activity that sends a message.

* You may see the entry 30 minutes after the publication of the campaign/journey.

* Records from earlier publications can retain the previous journey name after a rename. The Entity Dataset can contain multiple rows for a message publication, so do not use the journey name as a unique identifier. Use the relevant technical identifiers and deduplicate records according to your reporting grain.

* `lastModifiedAt` is the time the message metadata was last modified. It is not the send or delivery time.

>[!NOTE]
>
>For the time being, there are two entries for each message publication in the entity dataset for future compatibility reasons. This does not impact your ability to use join queries as needed across datasets to fetch the desired information.

If you want to sort, in your reports, the emails sent by a specific journey according to the action that sent them, you can join the Message Feedback dataset with the Entity dataset. The fields to use are: `_experience.decisioning.propositions.scopeDetails.correlationID` and `_id field in entity dataset`.

>[!NOTE]
>
>The `campaignActionID` value is unique only within a campaign. When you join or report on campaign actions, use `campaignVersionID` and `campaignActionID` together. See [AJO Message Export schema](../configuration/message-export-schema.md).

The following query helps you get the associated message template for a given campaign:

```sql
SELECT
  AE._experience.customerJourneyManagement.entities.channelDetails.template
from
  ajo_entity_dataset AE
    WHERE AE._experience.customerJourneyManagement.entities.campaign.campaignVersionID = 'd7a01136-b113-4ef2-8f59-b6001f7eef6e'
```

The following query helps get the Journey Details and email subject associated with all feedback events:

```sql
SELECT 
  AE._experience.customerJourneyManagement.entities.journey.journeyActionName, 
  AE._experience.customerJourneyManagement.entities.journey.journeyActionID, 
  AE._experience.customerJourneyManagement.entities.journey.journeyVersionID, 
  AE._experience.customerJourneyManagement.entities.channelDetails.email.subject 
from 
  ajo_entity_dataset AE 
  INNER JOIN ajo_message_feedback_event_dataset MF ON AE._experience.customerJourneyManagement.entities.channelDetails.messageID = MF._experience.customerJourneyManagement.messageExecution.messageID 
WHERE 
  AE._experience.customerJourneyManagement.entities.channelDetails.channel._id = 'https://ns.adobe.com/xdm/channels/email' 
  AND MF._experience.customerJourneyManagement.messageDeliveryfeedback.feedbackStatus = 'sent' 
  AND AE._experience.customerJourneyManagement.entities.journey.journeyVersionID IS NOT NULL
```

You can stitch journey step events, Message Feedback and tracking datasets to get the stats for a particular profile:

```sql
SELECT 
  AE._experience.customerJourneyManagement.entities.journey.journeyActionName, 
  AE._experience.customerJourneyManagement.entities.journey.journeyActionID, 
  AE._experience.customerJourneyManagement.entities.journey.journeyVersionID, 
  AE._experience.customerJourneyManagement.entities.channelDetails.email.subject,
    JE._EXPERIENCE.JOURNEYORCHESTRATION.STEPEVENTS.PROFILEID,
    JE._EXPERIENCE.JOURNEYORCHESTRATION.STEPEVENTS.NODENAME
from 
  ajo_entity_dataset AE 
  INNER JOIN ajo_message_feedback_event_dataset MF 
    ON AE._experience.customerJourneyManagement.entities.channelDetails.messageID = MF._experience.customerJourneyManagement.messageExecution.messageID 
    INNER JOIN journey_step_events JE
    ON AE._experience.customerJourneyManagement.entities.journey.journeyActionID = JE._experience.journeyOrchestration.stepEvents.actionID
WHERE 
  AE._experience.customerJourneyManagement.entities.channelDetails.channel._id = 'https://ns.adobe.com/xdm/channels/email' 
  AND MF._experience.customerJourneyManagement.messageDeliveryfeedback.feedbackStatus = 'sent' 
  AND AE._experience.customerJourneyManagement.entities.journey.journeyVersionID IS NOT NULL
```

## Custom channel delivery data {#custom-channel-delivery-data}

Messages sent through a [custom channel](../custom-channel/get-started-custom-channel.md) are described in two datasets. The [Entity Dataset](#entity-dataset) stores the message details, such as the name and endpoint of the custom channel. The [Message Feedback Event Dataset](#message-feedback-event-dataset) stores the delivery outcome for each recipient.

Use these datasets to validate deliveries, investigate failures, and report on custom channel activity. To combine them, join the two datasets on the `messageID` field.

>[!NOTE]
>
>The queries below use the same table names as the other examples on this page. Confirm the exact table names in the Datasets workspace of your sandbox before you run them. See [If a query returns "Table not provisioned for dataset"](#table-not-provisioned).

### Fields to use for custom channels {#custom-channel-fields}

The following fields help you identify and analyze custom channel messages.

In the Entity Dataset, the fields are under `_experience.customerJourneyManagement.entities.channelDetails`.

| Field | Description |
| --- | --- |
| `customChannel.name` | Name of the custom channel. Populated only for custom channels. |
| `customChannel.endpoint` | URL of the REST endpoint that receives the message. Populated only for custom channels. |
| `customChannel.httpMethod` | HTTP method used to call the endpoint, such as POST or PUT. Populated only for custom channels. |
| `channelConfigID` | ID of the channel configuration used to send the message. |
| `channel._id` | Identifier of the channel. For a custom channel, the value is unique to that channel. |

In the Message Feedback Event Dataset, the fields are under `_experience.customerJourneyManagement.messageDeliveryfeedback`.

| Field | Description |
| --- | --- |
| `feedbackStatus` | Delivery outcome of the message. For a custom channel, `sent` means that the endpoint returned a 2xx response code. |
| `responseCode` | HTTP status code that the endpoint returned, such as 200, 404, or 503. Populated only for custom channels. |
| `responseDurationMillis` | Time that the endpoint took to respond, in milliseconds. Populated only for custom channels. |

>[!NOTE]
>
>For a successful custom channel send, the `messageFailure` field is empty and `responseCode` holds a 2xx value.

### Custom channel query examples {#custom-channel-queries}

The following query lists the custom channel messages that use a specific channel configuration. Replace `<CHANNEL_CONFIG_ID>` with the ID of your channel configuration.

```sql
SELECT
  AE._experience.customerJourneyManagement.entities.channelDetails.messageID AS message_id,
  AE._experience.customerJourneyManagement.entities.channelDetails.channelConfigName AS channel_config,
  AE._experience.customerJourneyManagement.entities.channelDetails.customChannel.name AS custom_channel_name,
  AE._experience.customerJourneyManagement.entities.channelDetails.customChannel.endpoint AS endpoint,
  AE._experience.customerJourneyManagement.entities.channelDetails.customChannel.httpMethod AS http_method,
  AE._experience.customerJourneyManagement.entities.channelDetails.messagePublishedAt AS published_at
FROM
  ajo_entity_dataset AE
WHERE
  AE._experience.customerJourneyManagement.entities.channelDetails.channelConfigID = '<CHANNEL_CONFIG_ID>'
  AND AE._experience.customerJourneyManagement.entities.channelDetails.customChannel IS NOT NULL
ORDER BY
  published_at DESC
```

The following query finds the failed and bounced deliveries of a campaign, with the response code and response time of the endpoint. Replace `<CAMPAIGN_ID>` with the ID of your campaign.

```sql
SELECT
  MF.timestamp,
  MF._experience.customerJourneyManagement.messageExecution.messageExecutionID AS execution_id,
  MF._experience.customerJourneyManagement.messageDeliveryfeedback.feedbackStatus AS status,
  MF._experience.customerJourneyManagement.messageDeliveryfeedback.messageFailure.code AS failure_code,
  MF._experience.customerJourneyManagement.messageDeliveryfeedback.messageFailure.reason AS failure_reason,
  MF._experience.customerJourneyManagement.messageDeliveryfeedback.responseCode AS http_status,
  MF._experience.customerJourneyManagement.messageDeliveryfeedback.responseDurationMillis AS latency_ms
FROM
  ajo_message_feedback_event_dataset MF
WHERE
  MF._experience.customerJourneyManagement.messageExecution.campaignID = '<CAMPAIGN_ID>'
  AND MF._experience.customerJourneyManagement.messageDeliveryfeedback.feedbackStatus IN ('error', 'bounce')
ORDER BY
  MF.timestamp DESC
```

The following query joins the custom channel messages of a campaign with their delivery feedback on the `messageID` field. Replace `<CAMPAIGN_ID>` with the ID of your campaign.

```sql
SELECT
  AE._experience.customerJourneyManagement.entities.campaign.name AS campaign_name,
  AE._experience.customerJourneyManagement.entities.channelDetails.customChannel.name AS custom_channel_name,
  AE._experience.customerJourneyManagement.entities.channelDetails.customChannel.endpoint AS endpoint,
  MF._experience.customerJourneyManagement.messageDeliveryfeedback.feedbackStatus AS status,
  MF._experience.customerJourneyManagement.messageDeliveryfeedback.responseCode AS http_status
FROM
  ajo_message_feedback_event_dataset MF
  INNER JOIN ajo_entity_dataset AE
    ON MF._experience.customerJourneyManagement.messageExecution.messageID = AE._experience.customerJourneyManagement.entities.channelDetails.messageID
WHERE
  MF._experience.customerJourneyManagement.messageExecution.campaignID = '<CAMPAIGN_ID>'
  AND AE._experience.customerJourneyManagement.entities.channelDetails.customChannel IS NOT NULL
```

{{$include /help/_includes/do-not-localize/data/ai-augmented-datasets-query-examples.md}}
