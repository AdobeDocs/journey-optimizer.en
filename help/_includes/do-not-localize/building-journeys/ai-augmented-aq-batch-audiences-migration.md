---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how journeys that use a batch audience in an Audience Qualification activity or in Exit criteria are affected, and how to identify your use case and follow the recommended migration path.

**Intents:**

* Check the impact after September 2026, for each journey status (Live journeys, New journeys, Draft journeys, Duplicated journeys), on journeys that use a batch audience in an Audience Qualification activity or in Exit criteria.
* Match a journey that uses a batch audience in an Audience Qualification activity to Use case 1 (Audience built on Journey Optimizer message tracking events), Use case 2 (Journey waiting for fresh batch segmentation data) or Use case 3 (Large periodic batch audience activation).
* Find out which audience to use when configuring Exit Criteria.
* Find out what to do if none of the alternatives work for your use case.

**Glossary:**

* **Audience Qualification activity** *(product-specific)*: Designed to react in near-real time as individual profiles enter or exit an audience; qualification events arrive continuously, one by one. It is intended for streaming audiences. When a batch audience is used with an Audience Qualification activity instead, all qualification events arrive simultaneously during the ingestion window. This can trigger tens of thousands or millions of journey entries at the same instant, causing severe system strain and unpredictable behavior in downstream systems. This is not the intended design of the Audience Qualification activity. Exit criteria relies on the same Audience Qualification mechanism as the entry activity, so it is subject to the same limitations.
* **Read Audience activity** *(product-specific)*: The right tool for batch-based use cases; it is built to handle scheduled, bulk processing in a controlled and predictable way.
* **Trigger after batch audience evaluation** *(product-specific)*: Option of a Read Audience journey. This built-in feature holds journey execution until the segmentation job completes, then starts immediately when fresh data is available, without requiring an Audience Qualification activity.

**Guardrails:**

* Enforcement date: September 2026. After this date, new, draft, and duplicated journeys using a batch audience in an Audience Qualification activity or in Exit criteria cannot be published: they are blocked from publication until the batch audience is replaced.
* Live journeys are not impacted after September 2026: a live journey that uses a batch audience in an Audience Qualification activity or Exit criteria continues to run, with no automatic stopping.
* The page also states that if you stop, duplicate, or republish a live journey that uses a batch audience in an Audience Qualification activity or Exit criteria, publication is blocked until you update its configuration.
* Going forward, use a streaming audience when configuring Exit Criteria.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Do not confuse: "batch audience" ≠ "streaming audience".

**FAQ:**

* **Why are audiences based on send and open events from Journey Optimizer tracking datasets evaluated in batch mode?** Since November 2024, streaming segmentation no longer supports send and open events from Journey Optimizer tracking datasets. Audiences based on these events are now evaluated in batch mode.
* **Is a validation warning surfaced in the journey canvas for journeys that use a batch audience in an Audience Qualification activity or in Exit criteria?** Yes. A validation warning has been surfaced in the journey canvas since the June 2026 release.
* **Does a live journey that uses a batch audience in an Audience Qualification activity or Exit criteria continue to run after September 2026?** Yes. It continues to run after September 2026. However, if you stop, duplicate, or republish the journey, publication is blocked until you update its configuration.
* **Which audience should be used when configuring Exit Criteria?** Going forward, use a streaming audience when configuring Exit Criteria. Exit criteria relies on the same Audience Qualification mechanism as the entry activity, so it is subject to the same limitations.
* **How can a journey wait for fresh batch segmentation data without an Audience Qualification activity?** Use a Read Audience journey with the Trigger after batch audience evaluation option enabled. This built-in feature holds journey execution until the segmentation job completes, then starts immediately when fresh data is available.
* **What if none of the alternatives work for your use case?** If your use case cannot be solved using any of the migration paths, contact your Adobe representative. Cases that cannot be addressed with existing alternatives will be reviewed individually.

**Examples:**

* **Use case 1 — Audience built on Journey Optimizer message tracking events:** The Audience Qualification audience uses conditions based on email sends, opens, or clicks from Journey Optimizer's internal tracking datasets, for example "profile received an email" or "profile opened an email".
* **Use case 1, recommended alternative for reacting to opens or clicks within the same journey:** Use the Reaction event activity. It is purpose-built to respond to opens and clicks from a message sent within that same journey, without requiring a separate audience.
* **Use case 1, recommended alternative for cross-journey click targeting:** Build a streaming audience from click events and use the Audience Qualification activity with that streaming audience instead.
* **Use case 1, recommended alternative for bounce-based suppression:** Use Journey Optimizer's native suppression list rather than modeling bounce behavior as an audience condition.
* **Use case 1, recommended alternative for any remaining send/open logic:** Switch to a Read Audience journey on a scheduled run to process the batch audience safely.
* **Use case 2 — Journey waiting for fresh batch segmentation data:** You schedule a journey to run after a daily segmentation job, and use an Audience Qualification activity to ensure the journey only fires once the latest audience data is available. Recommended alternative: use a Read Audience journey with the Trigger after batch audience evaluation option enabled.
* **Use case 3 — Large periodic batch audience activation:** You activate or refresh a large audience (potentially millions of profiles) on a periodic basis, and the Audience Qualification journey fires for all newly qualified profiles at once. Recommended alternative: use a Read Audience journey. It is purpose-built for processing large audiences in bulk, handling profiles in controlled batches and delivering more predictable, reliable journey execution at scale.

**Related pages:**

* For the full configuration guide and guardrails of the Audience Qualification activity: [Audience Qualification events](/help/using/building-journeys/audience-qualification-events.md)
* To configure scheduled batch audience entry: [Read Audience activity](/help/using/building-journeys/read-audience.md)
* To react to opens and clicks within the same journey: [Reaction events](/help/using/building-journeys/reaction-events.md)
* To understand batch, streaming, and edge segmentation: [Audience evaluation methods](/help/using/audience/creating-a-segment-definition.md)
* For audience types and how they are built in Journey Optimizer: [About audiences](/help/using/audience/about-audiences.md)
* To access and configure bounce suppression: [Manage the suppression list](/help/using/configuration/manage-suppression-list.md)
* For journey guardrails and limitations: [Journey guardrails and limitations](/help/using/building-journeys/limitations.md)
* For Exit criteria: [Exit criteria](/help/using/building-journeys/journey-properties.md)
* For real-time versus batch entry patterns with real-world examples: [Journey entry and exit criteria](/help/using/building-journeys/entry-exit-criteria-guide.md)
* For an end-to-end use case combining Read Audience, Reaction events, email, and push: [Send multi-channel messages](/help/using/building-journeys/journeys-uc.md)
* For an end-to-end use case for bulk audience activation with Read Audience: [Send a message to subscribers](/help/using/building-journeys/message-to-subscribers-uc.md)

**Personas:**

* **marketer:** Can identify the use case of a journey that uses a batch audience in an Audience Qualification activity and follow the recommended migration path. Can use the Reaction event activity to respond to opens and clicks from a message sent within that same journey. Can build a streaming audience from click events and use the Audience Qualification activity with that streaming audience for cross-journey click targeting. Can use the native suppression list for bounce-based suppression rather than modeling bounce behavior as an audience condition. Can switch any remaining send/open logic to a Read Audience journey on a scheduled run to process the batch audience safely. Can use a Read Audience journey with the Trigger after batch audience evaluation option enabled, which holds journey execution until the segmentation job completes. Can use a Read Audience journey for large periodic batch audience activation, handling profiles in controlled batches. Can use a streaming audience when configuring Exit Criteria. The page states that a validation warning has been surfaced in the journey canvas since the June 2026 release. Where: "Migration guide".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** If you are using a batch audience in an Audience Qualification activity, identify your use case and follow the recommended migration path.
* **Previous:** To understand batch, streaming, and edge segmentation: [Audience evaluation methods](/help/using/audience/creating-a-segment-definition.md); For the full configuration guide and guardrails of the Audience Qualification activity: [Audience Qualification events](/help/using/building-journeys/audience-qualification-events.md)
* **Next:** To configure scheduled batch audience entry: [Read Audience activity](/help/using/building-journeys/read-audience.md); To react to opens and clicks within the same journey: [Reaction events](/help/using/building-journeys/reaction-events.md)

+++

<!-- ai-section-version: 1 | source-hash: f640a8c7 -->
