---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to pause a Live journey and choose whether the profiles currently in it are held or discarded, how to resume or stop a paused journey, how to apply a Profile Attribute-based exit criteria during the pause, and the execution logic and guardrails that apply to paused journeys.

**Intents:**

* Pause a Live journey from the journey canvas and choose how to manage the profiles which are currently in the journey, or pause one or several Live journeys from the list of your journeys.
* Resume a paused journey manually, from the journey canvas or from the list of your journeys.
* Stop a paused journey from the Paused state without resuming it first.
* Apply a Profile Attribute-based exit criteria in a paused journey to exclude profiles based on their attributes.
* See when a journey was last paused or resumed, and by whom, from the journey properties.
* Troubleshoot profile discards in paused journeys by querying step events with Adobe Experience Platform Query Service.

**Glossary:**

* **Hold** *(product-specific)*: the pause option under which profiles currently in the journey wait on the next Action node for the journey to be resumed.
* **Discard** *(product-specific)*: the pause option under which profiles currently in the journey are excluded from the journey on the next Action node.
* **Bulk pause**: pausing a group of journeys from the list of your journeys.
* **Bulk resume**: resuming a group of journeys from the list of your journeys.
* **Resuming** *(product-specific)*: the status a journey switches to when it is resumed. As all profiles have to be resumed for the journey to be Live again, the transition from the Resuming to the Live status can take some time.
* **Profile Attribute-based exit criteria** *(product-specific)*: an exit criteria based on profile attributes that you can apply when a journey is paused. This filter enables the exclusion of profiles that match the defined expression at resume time.
* **Resume events** *(product-specific)*: events triggered when a journey is resumed. Resume events are technical events.
* **Copy technical details**: the button in the journey properties that copies technical information that includes the date and time of the last pause and resume, the display name and identifier of the user who performed the last pause and the last resume, and the paused journey settings (pause behavior, max pause duration, auto-resume state, pause ID).

**Guardrails:**

* A journey version can be paused for up to 14 days (hard limit). When pausing a journey, you can define how long the journey should stay paused (between 1 and 14 days); after the selected number of days, the journey automatically resumes.
* A maximum of 10 million profiles (hard limit) is allowed in paused journeys across your organization. This limit counts the total number of profiles held across all paused journeys, not distinct profiles: for example, if the same 5M profiles are held in two paused journeys, the 10M limit is reached.
* The 10 million profiles limit for paused journeys is checked every 30 minutes: you might temporarily exceed the 10 million threshold, but once the system detects it, any additional profiles will be automatically discarded.
* If you resume journeys to bring the number of held profiles back under the 10 million profiles limit, the journey resumes immediately, but it can take up to 30 minutes for the profile count to update. During that time, the system may still consider those profiles as paused.
* In the list of your journeys, the Pause button in the blue bar at the bottom of the screen is only available when Live journeys are selected.
* In the list of your journeys, the Resume button in the blue bar at the bottom of the screen is only available when Paused journeys are selected.
* When a journey resumes, fresh entrances start within a minute. Resuming profiles that were held can take some time: profiles are resumed at a 5k tps rate.
* When a journey is paused, fresh entrances are always discarded, irrespective of Hold / Discard mode.
* When a journey is paused, no communications are sent, and profiles remain in a suspended state until the journey is resumed. For journeys that include inbound activities (for example in-app or web), pausing the journey does not interrupt communications that have already been triggered: if a profile has qualified for an inbound activity before the pause, the corresponding message will still be delivered. To fully stop all inbound communications, you must stop the journey.
* Pausing a journey does not cancel a Custom Action request that has already been dispatched for execution. For example, a Custom Action request already sent to an external endpoint may still be processed and may trigger a push notification after the pause. Profiles that have not yet reached the next Action node are held or discarded there, according to the pause option selected. To halt further journey processing, stop the journey; stopping terminates profiles' progression through the journey and should not be understood to recall requests already dispatched to an external endpoint.
* Audience Qualification activity in a paused journey: at the first node in the canvas, any profile qualification to the audience is discarded. In other nodes, the behavior is the same as in a live journey; however, if the audience qualification is after an Action activity and the user is paused on that action, the audience qualification is discarded.
* Unitary Event activity in a paused journey: at the first node in the canvas, the event is discarded. In other nodes, the behavior is the same as in a live journey; however, if the event is after an Action activity and the user is paused on that action, the event is discarded.
* Read Audience activity in a paused journey: the behavior is the same as in a live journey, with a few specificities. If Pause was pressed after the Read audience activity had started, profiles which have entered the journey will continue until the next Action activity; as the journey reads audiences at a certain speed, if the complete audience has not entered yet, remaining profiles in the queue will be discarded. For single executions, no error will be shown at resume time if the scheduled date was before the resume date, and that schedule would be ignored. For incremental journeys, if pause happens before the first occurrence, the complete audience would be played on resume; if pause happens, for instance, on the 4th day of a daily recurrence and the journey remains paused until the 9th day, all the profiles that have entered from the 4th to the 9th day would be included on resume.
* Reaction activity in a paused journey: the behavior is the same as in a live journey; however, if the reaction is after an Action activity and the user is paused on that action, the reaction event is discarded.
* When a journey is paused, the Wait, Optimize, External Data Source and Exit Criteria journey activities have the same behavior as in a live journey.
* When a journey is paused, in the Content Decision activity, the Action activity with a channel selected, and the Custom Action, Update Profile and Jump activities, profiles are parked or discarded based on what the user has chosen when the journey has been paused.
* Profiles that stay on a wait during the time a journey is paused and exit that wait after the journey has resumed continue the journey and are not discarded.
* Paused journeys are counted towards the live journey quota.
* Profiles that had entered the journey but were discarded during the pause would still be counted as engageable profiles.
* Paused journeys are considered in all business rules, in the same way as if they were live.
* The journey global timeout still applies for paused journeys. For instance, if a profile was in a journey for 90 days and the journey is paused, this profile will still exit the journey on the 91st day.
* Resume events are counted toward the technical events quota of 5,000 events per second, which is independent from the quota of the other event types.
* When profiles are held in a paused journey, profile attributes are refreshed at resume time.
* Conditions are still executed in paused journeys, so if a journey has been paused because of data quality issues, any condition prior to an action node can be evaluated with wrong data.
* Profiles that have already passed through an Optimize activity before the journey was paused keep the path assignment made at that time. This assignment is not re-evaluated retroactively, even if the underlying audience or criteria definition changes during the pause. Only profiles that reach the Optimize activity after the journey resumes are evaluated against the latest definition.
* For incremental audience based Read audience journeys, paused duration is taken into consideration. This is not the case for audience qualification or event-based journeys.
* If profiles are held in a journey and this journey automatically resumes after a few days, profiles continue the journey and are not dropped. If you want to drop them, you must stop the journey.
* In paused journeys, alerts do not fire for batch segment alerting.
* There are no audit logs in the system when the pause state of a journey is terminated after 14 days.
* Some discarded profiles of paused journeys can be visible in the Journey Step Event but not visible in the reporting, for example discard business events for Read Audience, Read Audience jobs getting dropped due to the paused journey, and discarded events when the Event activity was after an action activity where the profile was waiting.
* You cannot restart or delete a closed or stopped journey. You can create a new version of it or duplicate it.
* You can only set one Profile Attribute-based exit criteria per journey (hard limit).
* You can only create, update or delete a Profile Attribute-based exit criteria in Paused journeys.
* Once a Profile Attribute-based exit criteria is set, it is enforced on action nodes, even for new profile entrances: existing profiles and new profiles entering the journey that match the criteria are excluded from the journey on the next action node they encounter. Profile exclusions only occur when profiles reach an action node.

**Prerequisites and permissions:**

* Permissions to pause and resume journeys are restricted to users with the Publish journeys high-level permission.
* Stopping a journey requires the Manage journeys permission. If the journey includes inline campaigns or messaging nodes, users also need Campaigns > Publish Campaigns permissions.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: pause and resume journeys — variants: pause/resume capability
* Canonical name: Journey Step Event — variants: step events
* Synonyms: "Action node" = "Action activity"
* Synonyms: "held" = "parked"

**FAQ:**

* **Who can pause and resume journeys?** Permissions to pause and resume journeys are restricted to users with the Publish journeys high-level permission.
* **What happens to profiles currently in the journey when I pause it?** With Hold, profiles wait on the next Action node for the journey to be resumed. With Discard, profiles are excluded from the journey on the next Action node. Fresh entrances are always discarded, irrespective of Hold / Discard mode.
* **How long can a journey stay paused?** Up to 14 days. When you pause a journey, you can define how long it should stay paused (between 1 and 14 days); after the selected number of days, the journey automatically resumes. A paused journey can also be resumed manually at any time.
* **Can I stop a paused journey without resuming it first?** Yes. You can end a paused journey from the Paused state, from the journey canvas (...More, then Stop) or from the list of your journeys (Ellipsis, then Stop). Ending it from the Paused state ends all journey processing immediately and stops every profile still in the journey.
* **Where can I see how many profiles can be held in paused journeys?** The maximum number of profiles that can be held in paused journeys for your Organization is visible in the journey inventory, only when at least one journey is paused. This indicator also shows the total number of paused journeys and is refreshed every 30 minutes.
* **How can I see when a journey was last paused or resumed, and by whom?** Open the journey, go to its properties (pencil icon next to the journey name) and use the Copy technical details button: the copied information includes the date and time of the last pause and resume and the display name and identifier of the user who performed the last pause and the last resume.

**Troubleshooting:**

* **Discards that occurred at the point of journey entrance:** query step events with Adobe Experience Platform Query Service on `journey_step_events`, with `_experience.journeyOrchestration.serviceEvents.dispatcher.eventType = 'PAUSED_JOURNEY_VERSION'` and `_experience.journeyOrchestration.journey.versionID=<jvId>`. The page lists two cases: when an audience journey is running and the first node is still processing, if the journey is paused, all unprocessed profiles are discarded; when a new unitary event arrives for the start node (to trigger an entrance) while the journey is paused, the event is discarded.
* **Discards that happened when profiles are in a journey:** query step events with Adobe Experience Platform Query Service on `journey_step_events`, with `_experience.journeyOrchestration.serviceEvents.stateMachine.eventType = 'JOURNEY_IN_PAUSED_STATE'` and `_experience.journeyOrchestration.journey.versionID=<jvId>`. The page lists two cases: if the journey is paused with the discard option enabled and a profile has already entered before the pause, that profile will be discarded when it reaches the next action node; if the journey was paused with the hold option selected but profiles were discarded due to exceeding the 10-million quota, those profiles will still be discarded when they reach the next action node.

**Examples:**

* Profile Attribute-based exit criteria: to exclude all French customers from a paused journey, the expression excludes profiles where the country attribute equals France. At resume time, all profiles with the country attribute set to France will automatically be excluded from the journey at the next action node, and any new profiles with the country attribute set to France trying to enter the journey are also blocked at the next action node.
* End-to-end sample journey: at the AddToCart activity, all new profile entrances are blocked, and a profile that has already entered the journey before a pause continues up to the next action node. You can see profile numbers increasing on the paused journey, mostly in activities before Action activities: in that example, the Wait activity is still enabled, increasing the number of profiles going through the Optimize (Data source condition) activity as they exit it. When the journey is resumed, profiles that were waiting on Action activities can then enter the Action they were waiting for, and continue the journey.

**Related pages:**

* To manage Journey Optimizer users' access rights: [Get started with access control](/help/using/administration/permissions-overview.md)
* To learn more about stopping a journey and the stop permissions: [Learn more about stopping a journey](/help/using/building-journeys/end-journey.md)
* To create a new version of a closed or stopped journey: [create a new version](/help/using/building-journeys/publish-journey.md)
* To duplicate a closed or stopped journey: [duplicate it](/help/using/building-journeys/journey-ui.md)
* For the complete list of fields copied with the Copy technical details button: [Access the properties of a journey](/help/using/building-journeys/journey-properties.md)
* For inbound activities: [inbound activities](/help/using/channels/gs-channels.md)
* For event throughput limits: [Learn more about event throughput limits](/help/using/event/about-events.md)
* For batch segment alerting: [batch segment alerting](/help/using/reports/alerts.md)

**Personas:**

* **marketer:** Can pause a Live journey from the journey canvas with ...More, then Pause, and select Hold or Discard for the profiles currently in the journey. Can define how long the journey should stay paused, between 1 and 14 days, after which the journey automatically resumes. Can pause one or several Live journeys from the list of your journeys with the Pause button in the blue bar. Can resume a paused journey manually at any time, from the journey canvas with ...More, then Resume, or from the list of your journeys. Can stop a paused journey from the Paused state without resuming it first, from the journey canvas or from the list of your journeys. Can apply a Profile Attribute-based exit criteria in a paused journey with the Exit criteria icon and Add exit criteria, then select Update journey. Can see when a journey was last paused or resumed, and by whom, with the Copy technical details button in the journey properties. Can query step events with Adobe Experience Platform Query Service for more information about profile discards in paused journeys. The page states that a maximum of 10 million profiles is allowed in paused journeys across your organization. Where: "How to pause a journey".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Open a Live journey, select the ...More button on the upper-right section of the journey canvas, and select Pause.
* **Success check:** The journey inventory shows the maximum number of profiles that can be held in paused journeys for your Organization. This indicator also shows the total number of paused journeys and is refreshed every 30 minutes.
* **Next:** To create a new version of a closed or stopped journey, which you cannot restart or delete: [create a new version](/help/using/building-journeys/publish-journey.md); For the complete list of fields copied with the Copy technical details button: [Access the properties of a journey](/help/using/building-journeys/journey-properties.md)

+++

<!-- ai-section-version: 1 | source-hash: a581ad87 -->
