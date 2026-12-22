---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page provides commonly used SQL query examples on Journey Step Events in the Adobe Experience Platform Data Lake, to analyze and troubleshoot journeys and profiles, for example Read Audience execution, message or action errors, discarded events, custom action endpoint performance and Engageable Profiles.

**Intents:**

* Count the profiles that entered a journey in a certain time frame, or the profiles that entered a journey each day over a defined period.
* Debug a specific profile's journey path, and find if a profile entered a specific journey or was sent a specific message.
* Investigate Read Audience execution or errors, for example the time taken to finish an audience export job, the export job processing status or the profiles discarded by the journey.
* Troubleshoot message or action errors, and investigate business rules discards, Audience Qualification discards and discarded external events.
* Count the profiles waiting at a specific node of a journey, or the journey instances that exited a journey in a specific period of time.
* Monitor custom action endpoint performance, and track Engageable Profiles and license usage.

**Glossary:**

* id *(product-specific)*: unique for all the step event entries. Two different step events cannot have the same id.
* instanceID *(product-specific)*: the same for all the step events associated to a profile within a journey execution. If a profile reenters the journey, a different instanceID is used, and this new instanceID is the same for all the step events of the reentered instance (from start to end).
* profileID *(product-specific)*: the profile's identity corresponding to the journey namespace.
* Journey Step Events dataset *(product-specific)*: the dataset that contains all the stepEvents and serviceEvents.
* stepEvents *(product-specific)*: events used in reporting, as they relate to activities (event, actions, etc.) of profiles in a journey.
* serviceEvents *(product-specific)*: events stored in the Journey Step Events dataset that indicate additional information for debugging purposes, for example the reason for an experience event discard.
* Engageable Profile *(product-specific)*: a unique profile that has been engaged through journeys or campaigns in the past 12 months.

**Guardrails:**

* In the "Number of profiles that qualified for a journey daily" query, a profile that entered via multiple identities will be counted twice. If reentrance is enabled, the profile count might be duplicated across different days if the profile reentered the journey on a different day.
* In the "Number of daily active journeys" query, a single journey triggering on multiple days will be counted once per day.
* In "Find if a profile was sent a specific message", the Method 1 query only tells whether the message action was successfully executed on the journey side.
* When querying Engageable Profiles, using `distinct` does not merge the identifiers of one person across identity namespaces.
* The "Total unique identities engaged across all journeys in the last 12 months" query counts distinct `profileID` values, which are the identities in the namespace that each journey uses. A person engaged by journeys that use different namespaces (for example, ECID in one journey and a CRM ID in another) is counted once for each identifier, and the result can therefore be higher than the number of distinct people.
* The Engageable Profiles count shown in the License Usage Dashboard may differ slightly from the result of the "Total unique identities engaged across all journeys in the last 12 months" query, as it also includes profiles engaged through campaigns and other Journey Optimizer capabilities beyond journeys.
* In the "Count profiles engaged per journey in the last 12 months" query, both `journeyVersionID` and `journeyVersionName` must be included in the `GROUP BY` clause since they are selected in the query. Omitting fields from the `GROUP BY` clause will cause the query to fail.

**Prerequisites and permissions:**

* Access to Adobe Experience Platform Query Service: you must have access to Query Service in your Adobe Experience Platform sandbox.
* Dataset available: the queries target the `journey_step_events` dataset. Verify that the dataset exists and contains data in your sandbox via Experience Platform > Datasets.
* Correct journey version ID: most queries require a `journeyVersionID`. Find it in Journey Optimizer under Journeys > [your journey] > Properties, or use `journeyVersionName` to locate it in the dataset first.
* Schema field values: make sure that the fields used in your queries have associated values in the corresponding schema. Empty fields return no results without errors.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform, Platform
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Common Table Expressions — Acronym: CTEs
* Canonical name: Journey Step Events — variants: Journey Step Events dataset, `journey_step_events` dataset, journey step events
* Canonical name: Data Lake — variants: Adobe Experience Platform Data Lake

**FAQ:**

* **What is the difference between id, instanceID and profileID?** id is unique for all the step event entries. instanceID is the same for all the step events associated to a profile within a journey execution, and a different instanceID is used if the profile reenters the journey. profileID is the profile's identity corresponding to the journey namespace.
* **Which method finds if a profile was sent a specific message?** Method 1, which filters on `nodeID`, is for a message name that is not unique in the journey (it is used at multiple places). Method 2, which filters on `nodeName`, is for a message name that is unique in the journey.
* **What happens when the fields used in a query have no values?** Empty fields return no results without errors. Make sure that the fields used in your queries have associated values in the corresponding schema.
* **Why can the Engageable Profiles count in the License Usage Dashboard differ from the "Total unique identities engaged across all journeys in the last 12 months" query?** The dashboard count may differ slightly, as it also includes profiles engaged through campaigns and other Journey Optimizer capabilities beyond journeys.
* **What is the difference between the query that gets metrics for each export job and the query that gets aggregated metrics on all export jobs?** The first combines discarded profile counts with export job metrics for each individual export job. The second returns the overall metrics for a given journey version, regardless of the jobs that can have run for it, which is useful for recurring journeys or business event-triggered journeys with topic reuse.
* **How do I run an example query in Query Service?** Open Adobe Experience Platform, navigate to Query Service > Queries, paste the example, replace the placeholder values (for example `<journeyVersionID>`, `<last x hours>`), and select Run.

**Troubleshooting:**

* `ERROR_INSTANCE_DUPLICATION` (Read Audience, `serviceEvents.segmentExportJob.eventCode`): profiles discarded due to instance duplication errors during the Read Audience activity, because they were duplicates.
* `ERROR_INSTANCE_BAD_NAMESPACE` (Read Audience, `serviceEvents.segmentExportJob.eventCode`): profiles discarded because they had an invalid namespace or no identity for that namespace.
* `ERROR_INSTANCE_NO_IDENTITY_MAP` (Read Audience, `serviceEvents.segmentExportJob.eventCode`): profiles discarded because they were missing an identity map required for journey execution.
* `ERROR_INSTANCE_NOT_A_TEST_PROFILE` (Read Audience, `serviceEvents.segmentExportJob.eventCode`): profiles discarded when the journey was running in test mode but the profile did not have the testProfile attribute set to true.
* `ERROR_INSTANCE_INTERNAL` (Read Audience, `serviceEvents.segmentExportJob.eventCode`): profiles discarded due to internal system errors during journey execution.
* Read Audience failures, such as topic creation errors, API call errors, timeouts, and failed export jobs: the "Get Read Audience errors for a given journey version" query filters on the event codes `ERROR_TOPIC_CREATION`, `ERROR_EXPORTJOB_APICALL`, `ERROR_EXPORTJOB_APICALL_TIMEOUT` and `ERROR_EXPORTJOB_FAILED`.
* No event returned by the "Overview of the Read Audience for a given journey version" query: it may be due to one of the following reasons: the journey version has not reached the schedule, or, if the journey version is supposed to have triggered the export job by calling the orchestrator, something went wrong on the upstream flow (issue on journey deployment, business event or issue with scheduler).
* Export jobs which can be stuck: with the "Overview of the Read Audience for a given journey version" query, there is no event regarding the export job termination for the given journey version.
* Worker issues: with the "Overview of the Read Audience for a given journey version" query, an export job termination event was received but no worker processing termination event.
* Errors in topic or export job creation, including timeouts on audience export API calls, can be detected with the "Overview of the Read Audience for a given journey version" query.
* No record returned by the "Get export job processing status" query: either an error has occurred during topic or export job creation, or the export job is still running.
* `ERROR_SEGMENT_REALISATION_CONDITION_MISMATCH` (`serviceEvents.dispatcher.eventType`): profiles discarded because their audience realization status did not match the journey's Audience Qualification configuration (for example, configured for "enters" but profile "exited").
* `ERROR_SERVICE_INTERNAL` (`serviceEvents.dispatcher.eventType`, with `serviceEvents.dispatcher.eventCode` set to `discard`): audience qualification events or external events discarded for a specific profile due to internal service errors.
* `EVENT_WITH_NO_JOURNEY` (`serviceEvents.dispatcher.eventType`, with `serviceEvents.dispatcher.eventCode` set to `discard`): an external event for a specific profile was discarded because there was no active or matching journey configured to receive that event.
* `reentranceNotAllowed` (`serviceEvents.stateMachine.eventType`, with `serviceEvents.stateMachine.eventCode` set to `discard`): events discarded because a profile attempted to reenter a journey when reentrance was not permitted in the journey configuration.
* `businessRuleProfileDiscarded` (`actionExecutionError`, in the results of "Which rule caused a profile to not receive a journey action"): the profile was discarded due to a business rule. The `eventType` field provides additional details on which specific business rule caused the discard.
* `quietHours` (`eventType`, in the results of "Which rule caused a profile to not receive a journey action"): the profile was discarded due to quiet hours configuration.
* `forcedDiscardDueToQuietHours` (`eventType`, in the results of "Which rule caused a profile to not receive a journey action"): the profile was forcibly discarded because guardrail limit was reached for profiles held in quiet hours.
* `LOWER_PRIORITY` (`eventCodeReason`, in the results of "Check all discards due to journey frequency capping exclusions on a specific journey after a specific date"): the profile was discarded due to journey arbitration.
* `CAP_REACHED` (`eventCodeReason`, in the results of "Check all discards due to journey frequency capping exclusions on a specific journey after a specific date"): the profile was discarded because the frequency cap was reached.

**Examples:**

* The "How much time elapsed between two nodes" queries can be used, for example, to estimate the time spent in a wait activity, which allows you to make sure that the wait activity is correctly configured.
* The "Identify journeys that recently engaged large audiences" query filters for journeys that engaged more than 1,000 profiles per day in the past 7 days. Adjust the `HAVING` clause threshold based on your needs (for example, change `> 1000` to `> 10000` for larger thresholds).
* In the sample output of "Count profiles engaged by journeys daily over the past 30 days", November 23 shows a significant spike (125,340 profiles) compared to typical daily engagement (~8,000 profiles), which would warrant investigation to understand what journey or campaign caused the increase in the Engageable Profiles count.
* The sample output of "List of each error encountered in journeys" shows `actionExecutionError` values such as `TimedOut`, `ErrorConnecting` and `InvalidResponse`, each with its `ERROR_COUNT`.

**Best practices:**

* For troubleshooting purposes, it is recommended to use `journeyVersionID` instead of `journeyVersionName` when querying journeys.
* When querying Engageable Profiles, ensure each non-aggregate field is included in the `GROUP BY` clause.
* When querying Engageable Profiles, avoid referencing datasets that do not exist in your sandbox, and confirm dataset names in the Platform UI.
* When querying Engageable Profiles, use `distinct` when counting unique profiles so that the same `profileID` is counted only once.
* When querying Engageable Profiles and using `LIMIT`, place it at the end of the query after `ORDER BY` clauses.

**Related pages:**

* Troubleshooting discarded event types: [troubleshoot discarded event types in journey_step_events](/help/using/reports/sharing-field-list.md)
* Learning more about journey properties attributes: [Journey properties attributes](/help/using/building-journeys/expression/journey-properties.md)
* Learning more about Engageable Profiles and license usage: [Engageable Profiles and license usage](/help/using/audience/get-started-profiles.md)
* Engageable Profiles count shown in the License Usage Dashboard: [License Usage Dashboard](/help/using/audience/license-usage.md)
* To get the end-to-end timeline of a Read Audience journey batch with the Journey Execution Timeline skill: [Coworker for journeys](/help/using/building-journeys/journeys-coworker-skills.md)

**Personas:**

* **developer:** Can query the `journey_step_events` dataset for the number of distinct profiles that entered a given journey in a given time frame. Can query all the step events and service events for a given profile and journey for a specified time in chronological order. Where: "Basic use cases/common queries".
* **admin:** Can ensure access to Query Service in the Adobe Experience Platform sandbox before running any query on this page. Can verify that the `journey_step_events` dataset exists and contains data in the sandbox via Experience Platform > Datasets. Where: "Prerequisites".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Open Adobe Experience Platform, navigate to Query Service > Queries, paste an example query, replace the placeholder values and select Run.

+++

<!-- ai-section-version: 1 | source-hash: 8cd4cede -->
