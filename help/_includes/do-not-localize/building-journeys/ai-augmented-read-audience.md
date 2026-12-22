---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to configure, schedule, test and publish a journey that uses the Read Audience activity to bring the profiles of an Adobe Experience Platform audience into the journey once or on a recurring schedule, and how to troubleshoot audience counts and entries.

**Intents:**

* Add a Read Audience activity from the Orchestration category and set its mandatory Audience, Namespace and Reading rate settings, with an optional Label and supplemental identifier.
* Decide whether a use case needs the Read Audience activity or the Audience Qualification activity.
* Schedule the journey (by default, journeys are configured to run once) with Edit journey schedule and the Scheduler type drop-down list and, for recurring journeys, manage the entry of profiles with options such as Incremental read and Force reentrance on recurrence.
* Validate the journey, test it on a unitary profile, view the test results with the Show logs button, then publish it.
* Orchestrate the profiles of an audience-based journey with Condition activities: segment them, exclude part of the population, or merge branches back together (union).
* Troubleshoot audience count mismatches, zero profiles processed, and delayed or missing entries.

**Glossary:**

* **Read Audience** *(product-specific)*: the journey entry-point activity that adds all profiles from a selected Adobe Experience Platform audience to a journey. You can run the entrance once or on a recurring schedule.
* **Reading rate** *(product-specific)*: the maximum number of profiles that can enter the journey per second. This rate applies only to the Read Audience activity and no others in the journey, and its value is stored in the journey version payload.
* **Namespace**: the identity namespace used to identify the individuals who enter the journey. By default, the Namespace field is pre-filled with the last used namespace.
* **Supplemental identifier** *(product-specific)*: a secondary identifier (for example, an order ID or booking ID) in the context of which the journey runs, in addition to the profile ID, when Use a supplemental identifier is enabled. It allows multiple entrances of the same profile when the supplemental identifier differs. For Read audience journeys, the supplemental identifier is prepared from the union/profile schema for Unified Profile Service audiences, or selected from eligible attributes on external audiences (for example, audiences imported from a CSV file or resulting from composition workflows).
* **Incremental read** *(product-specific)*: an option of recurring Read audience journeys. When the journey executes for the first time, all the profiles in the audience enter the journey; after the first occurrence, Incremental read targets only the individuals who entered the audience since the last execution of the journey.
* **Force reentrance on recurrence** *(product-specific)*: an option that makes all profiles still present in the journey automatically exit it on the next execution. When Force reentrance on recurrence is off, profiles who are still active in the journey are not reset automatically on the next run.
* **Trigger after batch audience evaluation** *(product-specific)*: an option that makes the journey wait for fresh audience data from batch segmentation jobs within a configured time window before the journey runs.
* **Fresh audience**: an audience newer than the one used in the previous journey execution.
* **Read Audience alert** *(product-specific)*: an alert that warns you if a Read Audience activity has not processed any profile 10 minutes after the scheduled execution time. Unsuccessful Read Audience triggers are captured and displayed in Alerts.
* **`segmentExportJob` events** *(product-specific)*: internal events that the system generates when a Read Audience activity executes, to track the lifecycle of the audience export operation. They are recorded at the activity level, not per individual profile, and can be queried for monitoring and troubleshooting purposes.
* **Segmentation**: the use of the Condition activity to make profiles take different paths. The segmentation can be based on data source data, the context of events part of the journey data, a date, a time, or an algorithm splitting the audience flowing in the journey based on a percentage.
* **Exclusion**: the use of the Condition activity to exclude part of the population. The exclusion can happen right after audience retrieval, for population counting purposes, or along a multistep journey.
* **Union**: the creation of N branches that are joined together after a segmentation; as a result, two audiences can return to a common experience. After a union, you can split the audience again by performing a segmentation or an exclusion.

**Guardrails:**

* One Read Audience activity per journey. The Read Audience activity must be the first activity of the journey, or come right after a business event, where it is added automatically.
* One audience per Read Audience activity.
* Up to five concurrent Read Audience runs per organization.
* 12-hour job timeout.
* Reading rate of a Read Audience activity: 5,000 profiles per second (default). You can modify this value from 500 to 20,000 profiles per second.
* Overall reading rate per sandbox: 20,000 profiles per second (hard limit). The reading rates of all the read audiences that run simultaneously in the same sandbox add up to at most 20,000 profiles per second, and you cannot modify this cap.
* When a supplemental identifier is used, the reading rate is limited to 500 profiles per second per journey instance.
* Only the individuals with the Realized audience participation status enter the journey.
* Individuals belonging to an audience who do not have the selected identity (namespace) among their different identities cannot enter the journey.
* A namespace defined for a lookup table (for example, a ProductID namespace for a Product lookup) is not available in the Namespace dropdown list.
* Audiences imported from a CSV file or resulting from composition workflows can be selected in the Read Audience activity, but they are not available in the Audience Qualification activity.
* Trigger after batch audience evaluation is available only for daily recurrence, and it does not control audience evaluation for Action campaigns. For journeys scheduled daily and targeting batch audiences, the time window to wait for fresh audience data can be up to 6 hours.
* Incremental read is not functionally supported today for custom upload audiences (CSV upload) and other external audiences (for example, Federated Audience Composition): on each recurrence, the entire audience is processed, regardless of the Incremental read toggle setting.
* Incremental read looks back 24 hours from the time of the last audience evaluation job performed by the Adobe Experience Platform segmentation service. Enabling Trigger after batch audience evaluation extends the look-back period to the time of the last successful journey execution, regardless of how long ago it occurred.
* After segmentation completes, a profile snapshot export job begins, which allows Journey Optimizer to detect and process new profiles. If a journey with Incremental read is scheduled between the segmentation job and the profile snapshot export job, the incremental read will not pick up profiles that became members of the audience since the last execution of the journey.
* Retries are applied by default on audience-triggered journeys (starting with a Read Audience or a Business Event) while retrieving the export job. If an error occurs during the export job creation, retries are made every 10 minutes, for 1 hour maximum; after that, it is considered a failure. These journeys can therefore be executed up to 1 hour after the scheduled time.
* Guardrails for Real-time Customer Profile data and segmentation also apply to Adobe Journey Optimizer.

**Prerequisites and permissions:**

* An Adobe Experience Platform audience that is built and evaluated (Realized status).
* A people-based identity namespace selected for the journey.
* For recurring runs, an understanding of the scheduling and throughput limits.

**Terminology:**

* Canonical name: Read Audience — variants: segment-trigger, audience-based journey entry
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Federated Audience Composition — Acronym: FAC
* Synonyms: "Force reentrance on recurrence" = "Force reentrance"
* Do not confuse: "Read Audience" ≠ "Audience Qualification": use Read Audience to run a journey once or on a schedule (batch), with a batch-evaluated audience (for example, a daily snapshot), when you are okay with a delay between audience evaluation and journey entry; use Audience Qualification when profiles need to enter the journey in real time as they qualify, with a streaming or event-based audience.
* Do not confuse: "journey schedule" ≠ "batch audience evaluation schedule": they are separate, and changing the journey's start time does not change when the audience is evaluated.
* Do not confuse: "91-day global timeout" ≠ "91-day reporting window": the 91-day timeout applies to individual profiles flowing through the journey (maximum time a profile can remain active), not to the journey's Live status; the 91-day reporting window is a separate concept: the UI shows performance data for approximately the last 91 days, and older data is not accessible in the UI but the journey continues to run.

**FAQ:**

* **Which audiences can be selected in the Read Audience activity?** Any Adobe Experience Platform audience generated using segment definitions, audiences created using audience compositions, and audiences uploaded from a CSV file. Audiences imported from a CSV file or resulting from composition workflows are not available in the Audience Qualification activity.
* **Does Journey Optimizer recalculate a batch audience in real time when a Read Audience journey starts?** No. Each Read Audience execution uses the audience membership available at the time that execution runs. For batch audiences, Journey Optimizer reads from the latest available batch audience snapshot and does not recalculate the audience in real time when the journey starts. For recurring journeys, each occurrence uses the snapshot available for that occurrence.
* **Does Force reentrance on recurrence disable Incremental read?** No. Incremental read controls which profiles are selected from the audience for the next recurring run, and Force reentrance on recurrence controls what happens to profiles who are still active in the journey when the next recurring run starts. If both options are enabled, profiles are removed from their active journey instance before the next occurrence starts, but the next occurrence still selects only the audience members considered new since the last execution. A profile removed by Force reentrance on recurrence is not automatically treated as a new audience member for Incremental read.
* **When does a journey with Trigger after batch audience evaluation wait, and when is its execution skipped?** If a batch segmentation job is already in progress, the journey always waits for it to complete within the time window. If no batch segmentation job is in progress, but the only available snapshot is the same batch used on the previous run, the journey waits for a newer batch instead of reusing it. If no fresher batch is found by the end of the time window, the journey execution is skipped for that occurrence.
* **When does a non-recurring Read audience journey move to Stopped status?** It automatically transitions to Stopped status once the last active profile exits, unless the journey includes activities that cause waiting periods (Wait activities, Reaction activities, or event-triggered transitions); in that case, the standard 91-day global timeout applies.
* **How does a recurring Read audience journey end?** A recurring audience-based journey automatically closes once its last occurrence is executed. If no end date/time has been specified, you have to close the journey to new entrances manually to end it. Recurring Read audience journeys with no end date remain Live as long as the journey is published, and move to Finished status 91 days after the execution of their last occurrence.

**Troubleshooting:**

* Fewer (or more) profiles entered than the audience size, or entries delayed or missing for batch audiences: check timing and data propagation. Ensure that the daily batch segmentation job has completed and snapshots are updated before the journey runs; batch audiences become ready for use approximately 2 hours after segmentation job completion. Verify that profile data ingestion has fully completed before the journey execution: profiles ingested shortly before the journey starts may not be reflected in the audience yet.
* Fewer (or more) profiles entered than the audience size, or a need to verify segment job status: check data validation. Monitor batch segmentation job completion times in the Adobe Experience Platform monitoring dashboard, verify that the merge policy configured for the audience matches the expected behavior for combining profile data from different sources, and confirm that segment definitions are configured correctly and include all expected qualification criteria, paying special attention to time-based conditions that may exclude profiles based on event timestamps, attribute qualifications that depend on recently updated data, and streaming vs. batch evaluation methods.
* Read Audience processed zero profiles; alert fired: check if the audience is empty (an empty or not-yet-evaluated audience will result in zero entries), check that the namespace selected in the Read Audience activity is present on the profiles in the audience, and review Alerts and retries. The Read Audience failure can be caused by technical issues or an empty audience; if the failure is due to technical issues, retries can still occur depending on the issue type.
* Timing of `inAudience()` in a Condition activity of a Read Audience journey: segment membership is read from the batch projection of the profile, and data in this projection is refreshed within 2 hours after ingestion.
* Count mismatches or zero-profile runs that persist after the troubleshooting checks: contact Adobe support, with the audience name/ID, journey name/ID, scheduled run time(s), sandbox, and a short description of the discrepancy.

**Examples:**

* Weekly newsletter (Read Audience): the audience is a daily batch snapshot, the journey is scheduled every Monday at 9 AM, and all qualified profiles enter together.
* Loyalty tier upgrade (Audience Qualification): as soon as a profile reaches Gold status in a streaming audience, the profile enters the journey immediately to receive a congratulations email.
* Re-engagement series (Read Audience): a recurring journey runs every 30 days, targeting profiles inactive for 90+ days.
* Entry point: the `Luma app opening and checkout` audience created in the Build audiences use case can be used as the entry point of a journey; all qualified profiles enter the journey and progress through individualized paths using conditions, timers, events, and actions.
* Audience name and ID: once the audience is added, the Copy button copies its name and ID, for example `{"name":"Luma app opening and checkout","id":"8597c5dc-70e3-4b05-8fb9-7e938f5c07a3"}`.
* Trigger after batch audience evaluation: for a journey scheduled for 6 PM daily, you can specify a number of minutes or hours to wait before the journey runs. At 6 PM, the journey checks for a fresh audience; during the specified time window, the journey executes immediately upon detecting the fresh audience, and if no fresh audience is detected, the journey execution is skipped for that day.
* Segmentation with a Condition activity: VIP persons take a particular path and non-VIP flow in another path; an algorithm splitting the audience based on a percentage, for example 90% - 10%, excludes a control group.
* Exclusion with a Condition activity: VIP persons are excluded by making them flow into a branch with an end step right after.
* Union: after following a different experience during ten days in a journey, VIP and non-VIP customers can return to the same path.

**Best practices:**

* As a best practice, use batch audiences in a Read Audience activity for reliable and consistent counts; Read audience is designed for batch use cases.
* For batch audiences, schedule journey execution at least 2-3 hours after the typical batch segmentation job completion time.
* For daily scheduled journeys using batch audiences, consider enabling the Trigger after batch audience evaluation option; this ensures the journey waits for fresh audience data before executing.
* For streaming audiences with recently ingested data, consider adding a Wait activity at the beginning of the journey to allow time for data propagation and profile qualification.
* Before launching large-scale journeys, test with a smaller subset to validate that counts match expectations.
* Set up regular monitoring of audience sizes and journey entry metrics to detect discrepancies early.
* Review the batch evaluation schedule of the audience separately before coordinating it with a production journey.
* If the lifespan of profiles in a recurring journey may be longer than the recurrence frequency, do not activate Force reentrance on recurrence, to make sure that profiles can finish their journey.

**Related pages:**

* For all guardrails and limitations of the Read Audience activity (concurrency, throughput, one audience per activity, job timeout, retries, and more): [Guardrails and limitations](/help/using/start/guardrails.md)
* To trigger journeys in real time as profiles enter or exit an audience, instead of processing them in batch: [Audience Qualification activity](/help/using/building-journeys/audience-qualification-events.md)
* To create and manage the audience segments to target in Read Audience journeys: [Build audiences](/help/using/audience/about-audiences.md)
* To review the batch evaluation schedule separately from the journey schedule: [Batch evaluation and audience freshness](/help/using/audience/creating-a-segment-definition.md)
* To target audiences created using audience compositions: [audience compositions](/help/using/audience/get-started-audience-orchestration.md)
* For custom upload audiences (CSV upload): [custom upload audiences](/help/using/audience/custom-upload.md)
* For identity namespaces: [identity namespaces](/help/using/event/about-creating.md)
* To run a Read audience journey in the context of a supplemental identifier: [Use supplemental identifiers in journeys](/help/using/building-journeys/supplemental-identifier.md)
* To define a throttling rate on custom actions with the throttling API: [Throttling API](/help/using/configuration/throttling.md)
* For journey processing rates and throughput: [Journey processing rates and entry management](/help/using/building-journeys/entry-management.md)
* For the 91-day global timeout: [91-day global timeout](/help/using/building-journeys/journey-properties.md)
* For the automatic stop of non-recurring Read audience journeys: [Journey ending](/help/using/building-journeys/end-journey.md)
* To validate and publish the journey: [Publish a journey](/help/using/building-journeys/publish-journey.md)
* To test the journey and view the test logs: [Test a journey](/help/using/building-journeys/testing-the-journey.md)
* For the alert raised when a Read Audience activity has not processed any profile: [Read Audience alert](/help/using/reports/alerts.md)
* To query Read Audience events: [querying Read Audience events](/help/using/reports/query-examples.md)
* When a custom-upload enrichment attribute is missing or "Enriched audience not found" appears: [Troubleshoot enrichment attributes](/help/using/audience/enrichment-attributes.md)
* To add a Wait activity that allows time for data propagation: [Learn more about the Wait activity](/help/using/building-journeys/wait-activity.md)
* For the propagation timing of `inAudience()`: [inAudience function documentation](/help/using/building-journeys/functions/functioninaudience.md)
* For an end-to-end use case that targets a subscription list with a Read Audience journey: [Send a message to subscribers](/help/using/building-journeys/message-to-subscribers-uc.md)
* To create audience-targeted journeys with the Journey Create skill: [Coworker for journeys](/help/using/building-journeys/journeys-coworker-skills.md)
* To check how long a Read Audience batch took, and which stage caused a delay, with the Journey Execution Timeline skill: [Coworker for journeys](/help/using/building-journeys/journeys-coworker-skills.md)

**Personas:**

* **marketer:** Can drop a Read Audience activity from the Orchestration category into the canvas and set its mandatory Audience, Namespace and Reading rate settings. Can modify the reading rate from 500 to 20,000 profiles per second, with a default value of 5,000. Can select Edit journey schedule and select the frequency in the Scheduler type drop-down list. Can manage the entry of profiles into recurring journeys with the Incremental read and Force reentrance on recurrence options. Can enable Trigger after batch audience evaluation, available only for daily recurrence, so that the journey waits for fresh audience data from batch segmentation jobs. Can select Validate in the journey header, test the journey on a unitary profile and view the results with the Show logs button. Can publish the journey once the tests are successful and validation is current and passed. Can segment profiles, exclude part of the population or merge branches back together with Condition activities. The page states that the Read Audience activity must be the first activity, or come right after a business event, where it is added automatically. Where: "Intents".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Unfold the Orchestration category and drop a Read Audience activity into your canvas.
* **Success check:** Once the journey is published, individuals belonging to the audience enter the journey on the date/time specified in the Scheduler section of the journey properties.
* **Previous:** For recurring runs, understand the scheduling and throughput limits: [scheduling and throughput limits](/help/using/start/guardrails.md)
* **Next:** To configure and run the test mode on the journey: [Learn how to test a journey](/help/using/building-journeys/testing-the-journey.md); Once the tests are successful and validation is current and passed: [publish your journey](/help/using/building-journeys/publish-journey.md)

+++

<!-- ai-section-version: 1 | source-hash: 119f1acb -->
