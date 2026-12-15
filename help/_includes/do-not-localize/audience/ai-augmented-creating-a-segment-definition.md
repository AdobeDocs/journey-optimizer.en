---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to build a segment definition from attributes and events with the Build rule method to create an audience, how to choose the streaming, batch, or edge evaluation method, and how to run flexible audience evaluation on demand.

**Intents:**

* Create an audience from the Audiences menu by selecting Create audience, then Build rule, and adding attributes and events to the workspace.
* Give the audience a name and an optional description in the Audience properties pane, and check the estimated profiles shown there. The estimate is based on a sample of the profiles, so it can differ from the actual number of qualified profiles.
* Choose the streaming, batch, or edge evaluation method for a segment definition, and check which methods the segment definition qualifies for in the Evaluation method eligibility popover.
* Run flexible audience evaluation from the Audience Portal to evaluate selected audiences on demand before using them in journeys and campaigns.
* Plan the timing of batch audiences before a journey or campaign uses them.

**Glossary:**

* **Segment definition:** The rule from which an audience is generated in Adobe Journey Optimizer. Its basic building blocks are attributes and events, and the attributes and events contained in existing audiences can also be used as components for new definitions. *(product-specific)*
* **Streaming segmentation:** An evaluation method where the profiles list for the audience is kept up-to-date in real-time as new data flows into the system. The segment definition is applied against incoming data, and individuals are added to or removed from the audience as their profile data changes. *(product-specific)*
* **Batch segmentation:** An evaluation method where the profiles list for the audience is evaluated every 24 hours. It processes all profile data at once through segment definitions and creates a snapshot of the audience that can be saved and exported for use. *(product-specific)*
* **Edge segmentation:** The ability to evaluate segments in Adobe Experience Platform instantaneously on the edge, enabling same-page and next-page personalization use cases. *(product-specific)*
* **Flexible audience evaluation:** Running a segmentation job on demand for selected audiences from the Audience Portal, so that the audience data is up to date before targeting in Journey Optimizer journeys and campaigns. *(product-specific)*
* **Evaluation method eligibility:** The popover, opened with the browse icon, that shows which evaluation methods the segment definition qualifies for. *(product-specific)*
* **Batch audience snapshot:** Batch audiences are snapshots, not continuously recalculated lists. Data received after evaluation is not reflected until a later evaluation. *(product-specific)*

**Guardrails:**

* The `frequencyMap` attribute is not supported for use in segment definitions and cannot be used as part of audience segmentation criteria.
* The fields available in the left pane vary depending on how the XDM Individual Profile and XDM ExperienceEvent schemas have been configured for your organization.
* You can change the evaluation method after you save the segment definition, but you cannot switch back to streaming or edge once you change to batch.
* As of November 1, 2024, Journey Optimizer send and open events from tracking and feedback datasets are not supported for true streaming segmentation in any customer sandbox or organization.
* Journey Optimizer send and open events can still be used in batch segments. When included in a streaming segment, they are evaluated in a batch manner and cannot provide deterministic same-day exclusion through streaming qualification.
* Related exclusion, bounce, and delay events resulting from send events are also affected by the streaming segmentation restriction on send events. Tracking collection itself is not stopped.
* Click and other tracking events can be used in streaming segmentation when the segment definition meets Adobe Experience Platform's streaming segmentation eligibility criteria.
* For batch segmentation, attempts to force an immediate update do not override the daily cycle.
* Edge segmentation: currently only select query types can be evaluated with edge segmentation.
* After you first define an audience, backfilling the audience from prior data can take up to 24 hours.
* Flexible audience evaluation: you can select up to 20 audiences per evaluation run. All the audiences must have the origin "Segmentation Service", use batch segmentation, and be people-based. Ineligible audiences are automatically excluded.
* On-demand Flexible Audience Evaluation is queued with other segmentation work and can take up to four hours. The audience is not immediately available when the request is submitted.
* For batch audiences, allow approximately two hours after segmentation completes for the audience to become ready for use. Actual timing varies by sandbox, audience size, ingestion volume, export processing, and system load.
* Do not treat a 45- to 60-minute buffer as a universal guarantee for batch audiences.
* The Trigger after batch audience evaluation option for Read Audience journeys is available only for daily recurrence.
* Changes to the batch segmentation schedule through the Schedules API are sandbox-specific.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Experience Data Model — Acronym: XDM
* Canonical name: Segmentation Service — variants: Segmentation service, Adobe Experience Platform Segmentation Service
* Canonical name: Flexible audience evaluation — variants: On-demand Flexible Audience Evaluation
* Do not confuse: "evaluation method" ≠ "event-data capability". A segment can be configured as streaming while a particular event type is processed in a batch manner.
* Do not confuse: "segment definition" ≠ "audience". Audiences are generated from segment definitions using one of the evaluation methods.

**FAQ:**

* **How do I start building a segment definition?** From the Audiences menu, select Create audience, then select Build rule.
* **Where does the audience appear after I save it?** It displays in the list of Adobe Experience Platform audiences, where a search bar is available to search for a specific audience.
* **Why is new data not reflected in my batch audience?** Batch segmentation does not continuously update the audience list in real-time. New data that comes in after the batch process is not reflected until the next batch process. For immediate incremental updates, consider using streaming or flexible audience evaluation.
* **Can I use Journey Optimizer send and open events in a streaming segment?** As of November 1, 2024, they are not supported for true streaming segmentation. When included in a streaming segment, they are evaluated in a batch manner.
* **What should I use for suppression use cases, or for a response to a supported message sent earlier in the same journey?** For suppression use cases, use native frequency capping or other business rules where available. For a response to a supported message sent earlier in the same journey, use a Reaction event rather than rebuilding the logic as an audience.
* **Can I use the frequencyMap attribute for frequency based targeting?** No. The `frequencyMap` attribute is not supported in segment definitions. For frequency based targeting, consider using frequency capping rules under business rules.
* **How should I time a Read Audience journey with daily recurrence on a batch audience?** Use Trigger after batch audience evaluation instead of relying on a fixed buffer, and confirm the actual segmentation and export durations in each sandbox.
* **What happens after a flexible audience evaluation segment job completes?** The corresponding export job runs automatically. Monitor the evaluation status and verify the resulting audience state before depending on it in a journey or campaign.

**Examples:**

* Build rule example: an audience that targets customers living in Atlanta, San Francisco, or Seattle and born after 1980 (attributes), who made a purchase within the last 7 days (events).
* Email opens in a segment definition: use `_experience.customerJourneyManagement.messageInteraction.interactionType = 'open'` from the AJO Email Tracking Experience Event Schema. The `directMarketing.emailOpened` event is not used by AJO's email tracking dataset.
* Batch audience sequence: source data is ingested, batch segmentation evaluates the segment definition, an audience snapshot is created, profile snapshot or export data propagates to the consuming service, and the journey or campaign executes.
* Batch segmentation schedule: the Schedules API exposes the batch segmentation schedule for a sandbox. Use its schedule configuration endpoints to review or update the `batch_segmentation` schedule, then verify a subsequent evaluation and snapshot before relying on the new time for a production journey or campaign.

**Related pages:**

* For the email opens field to use in segment definitions: [Email tracking Experience event dataset](/help/using/data/datasets-query-examples.md)
* To use the audience in your journeys: [About Adobe Experience Platform audiences](/help/using/audience/about-audiences.md)
* For a response to a supported message sent earlier in the same journey: [Reaction event](/help/using/building-journeys/reaction-events.md)

**Personas:**

* **marketer:** Can build a segment definition from the Audiences menu by selecting Create audience, then Build rule, and dragging attributes and events into the workspace. Can provide a name and an optional description in the Audience properties pane, and see the estimated profiles belonging to the audience there. Can select Save so that the audience displays in the list of Adobe Experience Platform audiences. The page states that you cannot switch back to streaming or edge once you change the evaluation method to batch. Where: "Create a segment definition".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** From the Audiences menu, select Create audience, then select Build rule.
* **Success check:** Once you select Save, the audience displays in the list of Adobe Experience Platform audiences.

+++

<!-- ai-section-version: 1 | source-hash: 935835ad -->
