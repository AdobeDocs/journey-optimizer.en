---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Learn how to migrate journeys that use a batch audience in an Audience Qualification activity or in Exit criteria, by identifying your use case and following the recommended migration path.

**Intents:**

* Understand how a journey that uses a batch audience in an Audience Qualification activity or in Exit criteria is affected, by journey status.
* Identify your use case and follow the recommended migration path for a batch audience used in an Audience Qualification activity.
* Contact your Adobe representative when your use case cannot be solved using any of the migration paths.

**Glossary:**

* **Audience Qualification activity** *(product-specific)*: Activity designed to react in near-real time as individual profiles enter or exit an audience, with qualification events arriving continuously, one by one. It is intended for streaming audiences. When a batch audience is used with an Audience Qualification activity, all qualification events arrive simultaneously during the ingestion window. This can trigger tens of thousands or millions of journey entries at the same instant, causing severe system strain and unpredictable behavior in downstream systems.
* **Read Audience activity** *(product-specific)*: The right tool for batch-based use cases. It is built to handle scheduled, bulk processing in a controlled and predictable way.
* **Reaction event activity** *(product-specific)*: Activity purpose-built to respond to opens and clicks from a message sent within that same journey, without requiring a separate audience.
* **Trigger after batch audience evaluation** *(product-specific)*: Read Audience option that holds journey execution until the segmentation job completes, then starts immediately when fresh data is available, without requiring an Audience Qualification activity.

**Guardrails:**

* Enforcement date: September 2026. After this date, new, draft, and duplicated journeys that use a batch audience in an Audience Qualification activity or in Exit criteria are blocked from publication until the batch audience is replaced.
* A live journey that uses a batch audience in an Audience Qualification activity or Exit criteria continues to run after September 2026, with no automatic stopping. If you stop, duplicate, or republish the journey, it will be blocked until the configuration is updated.
* Exit criteria relies on the same Audience Qualification mechanism as the entry activity, so it is subject to the same limitations. Going forward, use a streaming audience when configuring Exit criteria.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Do not confuse: "batch audience" ≠ "streaming audience".

**FAQ:**

* **Why are audiences based on send and open events from Journey Optimizer tracking datasets evaluated in batch mode?** Since November 2024, streaming segmentation no longer supports send and open events from Journey Optimizer tracking datasets. Audiences based on these events are now evaluated in batch mode.
* **Can a new, draft, or duplicated journey that uses a batch audience in an Audience Qualification activity or in Exit criteria be published after September 2026?** No. It is blocked from publication until the batch audience is replaced.
* **What happens to a live journey that uses a batch audience in an Audience Qualification activity or Exit criteria after September 2026?** It continues to run. If you stop, duplicate, or republish the journey, it will be blocked until the configuration is updated.
* **Is there a warning in the journey canvas?** Yes. A validation warning has been surfaced in the journey canvas since the June 2026 release.
* **What if none of the alternatives work for your use case?** Contact your Adobe representative. Cases that cannot be addressed with existing alternatives will be reviewed individually.

**Examples:**

* Use case 1 — Audience built on Journey Optimizer message tracking events: your Audience Qualification audience uses conditions based on email sends, opens, or clicks from Journey Optimizer's internal tracking datasets, for example "profile received an email" or "profile opened an email."
* Use case 1, reacting to opens or clicks within the same journey: use the Reaction event activity.
* Use case 1, cross-journey click targeting: build a streaming audience from click events and use the Audience Qualification activity with that streaming audience instead.
* Use case 1, bounce-based suppression: use Journey Optimizer's native suppression list rather than modeling bounce behavior as an audience condition.
* Use case 1, any remaining send/open logic: switch to a Read Audience journey on a scheduled run to process the batch audience safely.
* Use case 2 — Journey waiting for fresh batch segmentation data: you schedule a journey to run after a daily segmentation job, and use an Audience Qualification activity to ensure the journey only fires once the latest audience data is available. Recommended alternative: use a Read Audience journey with the Trigger after batch audience evaluation option enabled.
* Use case 3 — Large periodic batch audience activation: you activate or refresh a large audience (potentially millions of profiles) on a periodic basis, and the Audience Qualification journey fires for all newly qualified profiles at once. Recommended alternative: use a Read Audience journey, which handles profiles in controlled batches and delivers more predictable, reliable journey execution at scale.

**Related pages:**

* For Audience Qualification events: Audience Qualification events (building-journeys/audience-qualification-events.md)
* For the Read Audience activity: Read Audience activity (building-journeys/read-audience.md)
* For Reaction events: Reaction events (building-journeys/reaction-events.md)
* For Exit criteria: Exit criteria (building-journeys/journey-properties.md)
* For audience evaluation methods: Audience evaluation methods (audience/creating-a-segment-definition.md)
* For audience types: About audiences (audience/about-audiences.md)
* For the suppression list: Manage the suppression list (configuration/manage-suppression-list.md)
* For journey guardrails: Journey guardrails and limitations (building-journeys/limitations.md)
* For entry and exit patterns: Journey entry and exit criteria (building-journeys/entry-exit-criteria-guide.md)
* For an end-to-end example with Read Audience and Reaction events: Send multi-channel messages (building-journeys/journeys-uc.md)
* For an end-to-end example of bulk audience activation: Send a message to subscribers (building-journeys/message-to-subscribers-uc.md)

**Personas:**

* **marketer:** Can migrate a journey that uses a batch audience in an Audience Qualification activity by identifying its use case and following the recommended migration path. The page states that new, draft, and duplicated journeys of this kind are blocked from publication after September 2026 until the batch audience is replaced. Can use a Read Audience journey with the Trigger after batch audience evaluation option enabled for a journey waiting for fresh batch segmentation data. Where: "Migration guide".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Identify your use case and follow the recommended migration path.
* **Previous:** Batch, streaming, and edge segmentation explained: Audience evaluation methods (audience/creating-a-segment-definition.md)
* **Next:** In Use case 1, reacting to opens or clicks within the same journey: Reaction event (building-journeys/reaction-events.md); How to configure scheduled batch audience entry: Read Audience activity (building-journeys/read-audience.md)

+++

<!-- ai-section-version: 1 | source-hash: f640a8c7 -->
