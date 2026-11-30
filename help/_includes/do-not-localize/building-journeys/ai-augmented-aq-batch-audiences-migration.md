---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to identify your use case and follow the recommended migration path for journeys that use a batch audience in an Audience Qualification node or in Exit criteria.

**Intents:**

* Understand why journeys that use a batch audience in an Audience Qualification node or in Exit criteria will be blocked from publication.
* Check how live, new, draft and duplicated journeys are affected after September 2026.
* Identify the use case of a journey that uses a batch audience in an Audience Qualification node.
* Follow the recommended migration path for that use case.
* Know what to do when none of the migration paths solves your use case.

**Glossary:**

* **Audience Qualification node** *(product-specific)*: A journey node designed to react in near-real time as individual profiles enter or exit an audience, with qualification events arriving continuously, one by one. It is intended for streaming audiences. When a batch audience is used with an Audience Qualification node, all qualification events arrive simultaneously during the ingestion window. This can trigger tens of thousands or millions of journey entries at the same instant, causing severe system strain and unpredictable behavior in downstream systems.
* **Read Audience activity** *(product-specific)*: The right tool for batch-based use cases. It is built to handle scheduled, bulk processing in a controlled and predictable way.
* **Trigger after batch audience evaluation** *(product-specific)*: A built-in feature of a Read Audience journey that holds journey execution until the segmentation job completes, then starts immediately when fresh data is available.

**Guardrails:**

* Enforcement date: September 2026. After this date, new, draft, and duplicated journeys using a batch audience in an Audience Qualification node or in Exit criteria cannot be published until the configuration is updated.
* A live journey that uses a batch audience in an Audience Qualification node or Exit criteria continues to run after September 2026, with no automatic stopping. If you stop, duplicate, or republish the journey, it will be blocked until the configuration is updated.
* Exit criteria relies on the same Audience Qualification mechanism as the entry node, so it is subject to the same limitations. Going forward, use a streaming audience when configuring Exit criteria.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Do not confuse: "batch audience" ≠ "streaming audience".

**FAQ:**

* **Will my live journey stop after September 2026?** No. Existing live journeys continue to run, with no automatic stopping. If you stop, duplicate, or republish the journey, it will be blocked until the configuration is updated.
* **Is a warning shown before the enforcement date?** Yes. A validation warning has been surfaced in the journey canvas since the June 2026 release.
* **Why are audiences based on send and open events from Journey Optimizer tracking datasets evaluated in batch mode?** Since November 2024, streaming segmentation no longer supports send and open events from Journey Optimizer tracking datasets. Audiences based on these events are now evaluated in batch mode.
* **How can a journey wait for fresh batch segmentation data without an Audience Qualification node?** Use a Read Audience journey with the Trigger after batch audience evaluation option enabled.
* **What if none of the alternatives work for my use case?** Contact your Adobe representative. Cases that cannot be addressed with existing alternatives will be reviewed individually.

**Best practices:**

* **Use case 1 — Audience built on Journey Optimizer message tracking events:** Your Audience Qualification audience uses conditions based on email sends, opens, or clicks from Journey Optimizer's internal tracking datasets, for example "profile received an email" or "profile opened an email". Recommended alternatives:
  * To react to opens or clicks within the same journey: use the Reaction event node. It is purpose-built to respond to opens and clicks from a message sent within that same journey, without requiring a separate audience.
  * For cross-journey click targeting: build a streaming audience from click events and use the Audience Qualification node with that streaming audience instead.
  * For bounce-based suppression: use the native suppression list of Journey Optimizer rather than modeling bounce behavior as an audience condition.
  * For any remaining send/open logic: switch to a Read Audience journey on a scheduled run to process the batch audience safely.
* **Use case 2 — Journey waiting for fresh batch segmentation data:** You schedule a journey to run after a daily segmentation job, and use an Audience Qualification node to ensure the journey only fires once the latest audience data is available. Recommended alternative: use a Read Audience journey with the Trigger after batch audience evaluation option enabled, without requiring an Audience Qualification node.
* **Use case 3 — Large periodic batch audience activation:** You activate or refresh a large audience (potentially millions of profiles) on a periodic basis, and the Audience Qualification journey fires for all newly qualified profiles at once. Recommended alternative: use a Read Audience journey. It is purpose-built for processing large audiences in bulk, handling profiles in controlled batches and delivering more predictable, reliable journey execution at scale.

**Related pages:**

* For Audience Qualification configuration and guardrails: Audience Qualification events (building-journeys/audience-qualification-events.md)
* For scheduled batch audience entry: Read Audience activity (building-journeys/read-audience.md)
* For reacting to opens and clicks within the same journey: Reaction events (building-journeys/reaction-events.md)
* For audience evaluation methods: Audience evaluation methods (audience/creating-a-segment-definition.md)
* For audience types: About audiences (audience/about-audiences.md)
* For bounce suppression: Manage the suppression list (configuration/manage-suppression-list.md)
* For Exit criteria: Exit criteria (building-journeys/journey-properties.md)
* For journey guardrails: Journey guardrails and limitations (building-journeys/limitations.md)
* For real-time and batch entry patterns: Journey entry and exit criteria (building-journeys/entry-exit-criteria-guide.md)
* For an end-to-end use case combining Read Audience and Reaction events: Send multi-channel messages (building-journeys/journeys-uc.md)
* For an end-to-end use case of bulk audience activation with Read Audience: Send a message to subscribers (building-journeys/message-to-subscribers-uc.md)

**Personas:**

* **marketer:** Can update a journey that uses a batch audience in an Audience Qualification node or in Exit criteria, using a streaming audience when configuring Exit criteria. Can use the Reaction event node to react to opens or clicks from a message sent within the same journey. Can build a streaming audience from click events for cross-journey click targeting. Can use a Read Audience journey with the Trigger after batch audience evaluation option enabled to wait for fresh batch segmentation data. Can use a Read Audience journey for large periodic batch audience activation. The page states that new, draft, and duplicated journeys with this configuration cannot be published after September 2026. Where: "Migration guide".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Identify your use case and follow the recommended migration path.
* **Previous:** To understand batch, streaming, and edge segmentation: Audience evaluation methods (audience/creating-a-segment-definition.md)
* **Next:** If your audience uses Journey Optimizer message tracking events and you react to opens or clicks within the same journey, use the Reaction event node: Reaction event (building-journeys/reaction-events.md); If your journey waits for fresh batch segmentation data, use a Read Audience journey: Read Audience (building-journeys/read-audience.md)

+++

<!-- ai-section-version: 1 | source-hash: b717ee92 -->
