---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page is the reference of the journeyStep events action execution fields, with the description and the type of each field.

**Intents:**

* Identify the action processed by a step with `actionID`, `actionName`, `actionType` and `actionBusinessType`.
* Determine when the profile entered the custom action node by subtracting `actionExecutionTime` from `Timestamp`.
* Check the HTTP call made for an action with `actionOriginEndpoint`, `actionOriginMethod`, `actionOriginIsMTLS`, `actionIsProxy`, `actionExecutionOriginStartTime` and `actionExecutionOriginTime`.
* Analyze the throttling of an endpoint with `actionIsThrottled` and `actionWaitTime`.
* Read `deliveryJobID`, `batchDeliveryID` and `fromSegmentTrigger` for the batch Journey.

**Glossary:**

* journeyStep events action execution fields *(product-specific)*: field group shared by the journeyStepEvent and journeyStepProfileEvent. If the step has an action to be processed, these fields are added to the event payload.
* `actionID`: ID of the action that is being executed. Type: string.
* `actionName`: name of the action. If no name has been set, the `stepName` is taken. Type: string.
* `actionType`: type of the action. Type: string.
* `actionParameterized`: indicates if the action is parameterized or not. Type: boolean.
* `actionExecutionTime`: the total time (in milliseconds) taken to execute the action, including both the time the request spent waiting in the queue (if throttling is configured and the rate limit is reached) and the actual execution time (including network latency to the external endpoint). Type: long.
* `Timestamp`: field that indicates the end time of the action execution.
* `actionExecutionErrorCode`: code for action execution error, present if the error has a code, such as an HTTP one. Type: string.
* `actionOriginEndpoint`: URI of the custom action endpoint used in the action. Type: string.
* `actionOriginMethod`: method used in the HTTP request (GET or POST). Type: string.
* `actionOriginIsMTLS`: describes whether MTLS is enabled for the endpoint. Type: boolean.
* `actionIsProxy`: describes whether an HTTP proxy with defined IP address range is used for the call. Type: boolean.
* `actionExecutionOriginStartTime`: timestamp at which the HTTP request is initiated; in case of a retry, the timestamp at which the final retry attempt is initiated. It uses ISO8601 format in UTC time zone and is typically slightly after the profile enters the custom action node, or significantly after it enters the node in case of throttling. Type: timestamp.
* `actionExecutionOriginTime`: response time of the HTTP call; in case of retry, the time taken by the final retry attempt. It measures the time from when the HTTP request is initiated to when the complete response is returned from the server, and excludes any time spent waiting in the queue in case of throttling. Type: long.
* `actionIsThrottled`: describes whether throttling is enabled for the endpoint. Type: boolean.
* `actionWaitTime`: when the configured rate limit is hit for a throttled endpoint, calls are queued and processed at the configured rate; this field reports the amount of time the call spent waiting in the queue before being executed. Only specified if `actionIsThrottled == true`. Type: long.
* `actionBusinessType`: indicates the type of action. Values: builtin (ACS Email, ACS SMS, ACS Push) and customer (for example Epsilon). Type: string.
* `deliveryJobID`: delivery Job Id for the batch Journey. Type: string.
* `batchDeliveryID`: delivery Id for the batch Journey. Type: string.
* `fromSegmentTrigger`: describes if the Batch Journey is triggered from Audience Segment. Type: boolean.
* `actionSchedulerCount`: count of scheduler notification requests sent to the scheduler service during the step processing. Type: long.

**Terminology:**

* Canonical name: Adobe Campaign Standard — Acronym: ACS

**FAQ:**

* **Which events share the journeyStep events action execution fields?** The field group is shared by the journeyStepEvent and journeyStepProfileEvent. If the step has an action to be processed, the fields are added to the event payload.
* **How can you determine when the profile entered the custom action node?** Subtract `actionExecutionTime` from `Timestamp`, which indicates the end time of the action execution.
* **Does `actionExecutionTime` include the time spent waiting in the queue?** Yes. It includes both the time the request spent waiting in the queue (if throttling is configured and the rate limit is reached) and the actual execution time, including network latency to the external endpoint.
* **Does `actionExecutionOriginTime` include the time spent waiting in the queue?** No. It excludes any time spent waiting in the queue in case of throttling.
* **When is `actionWaitTime` specified?** Only if `actionIsThrottled == true`.
* **What does `actionName` contain if no name has been set?** The `stepName` is taken.

**Personas:**

* **developer:** Can read the journeyStep events action execution fields, which are shared by the journeyStepEvent and journeyStepProfileEvent. Can read these fields in the event payload if the step has an action to be processed. Can determine when the profile entered the custom action node by subtracting `actionExecutionTime` from `Timestamp`. Where: "FAQ".
* **admin:** Can read `actionIsThrottled`, which describes whether throttling is enabled for the endpoint. Can read `actionOriginIsMTLS`, which describes whether MTLS is enabled for the endpoint. Can read `actionIsProxy`, which describes whether an HTTP proxy with defined IP address range is used for the call. The page states that `actionWaitTime` is only specified if `actionIsThrottled == true`. Where: "Glossary".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Subtract `actionExecutionTime` from `Timestamp` to determine when the profile entered the custom action node.

+++

<!-- ai-section-version: 1 | source-hash: 42b62c0e -->
