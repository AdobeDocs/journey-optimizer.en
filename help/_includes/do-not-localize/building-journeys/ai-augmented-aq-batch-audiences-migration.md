---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to migrate journeys that use a batch audience in an Audience Qualification activity or in Exit criteria, because Journey Optimizer blocks their publication starting September 2026.

**Intents:**

* Understand why a batch audience should not be used with an Audience Qualification activity or in Exit criteria.
* Find out which journeys are blocked from publication after September 2026 and which keep running.
* Choose a migration path for an audience built on Journey Optimizer message tracking events.
* Replace an Audience Qualification activity used to wait for fresh batch segmentation data.
* Process a large periodic batch audience activation with a Read Audience journey.
* Know what to do when none of the alternatives work for your use case.

**Glossary:**

* **Audience Qualification activity** *(product-specific)*: designed to react in near-real time as individual profiles enter or exit an audience; qualification events arrive continuously, one by one.
* **Batch audience**: when used with an Audience Qualification activity, all its qualification events arrive simultaneously during the ingestion window. This can trigger tens of thousands or millions of journey entries at the same instant, causing severe system strain and unpredictable behavior in downstream systems.
* **Read Audience activity** *(product-specific)*: built to handle scheduled, bulk processing in a controlled and predictable way.
* **Exit criteria** *(product-specific)*: relies on the same Audience Qualification mechanism as the entry activity, so it is subject to the same limitations.
* **Trigger after batch audience evaluation** *(product-specific)*: a Read Audience option that holds journey execution until the segmentation job completes, then starts immediately when fresh data is available.
* **Reaction event activity** *(product-specific)*: purpose-built to respond to opens and clicks from a message sent within that same journey, without requiring a separate audience.

**Guardrails:**

* Enforcement date: September 2026.
* A live journey that uses a batch audience in an Audience Qualification activity or in Exit criteria continues to run after September 2026. If you stop, duplicate, or republish it, publication is blocked until you update its configuration.
* A validation warning has been surfaced in the journey canvas since the June 2026 release.
* Since November 2024, streaming segmentation no longer supports send and open events from Journey Optimizer tracking datasets. Audiences based on these events are now evaluated in batch mode.

**Applicability:**

| Journey status | Impact after September 2026 |
| --- | --- |
| Live journeys | Not impacted. No automatic stopping. |
| New journeys | Blocked from publication until the batch audience is replaced. |
| Draft journeys | Blocked from publication until the batch audience is replaced. |
| Duplicated journeys | Blocked from publication until the batch audience is replaced. |

**Terminology:**

* Canonical name: Audience Qualification activity.
* Canonical name: Read Audience activity.
* Canonical name: Reaction event activity — variants: Reaction events.
* Canonical name: Exit criteria — variants: Exit Criteria.
* Do not confuse: "batch audience" ≠ "streaming audience". The Audience Qualification activity is intended for streaming audiences; the Read Audience activity is the right tool for batch-based use cases.

**FAQ:**

* **Will my live journey stop in September 2026?** No. Existing live journeys continue to run, with no automatic stopping. If you stop, duplicate, or republish the journey, publication is blocked until you update its configuration.
* **Which journeys cannot be published after September 2026?** New, draft, and duplicated journeys that use a batch audience in an Audience Qualification activity or in Exit criteria.
* **Why is a batch audience a problem in an Audience Qualification activity?** All qualification events arrive simultaneously during the ingestion window, which can trigger millions of journey entries at the same instant.
* **My audience uses email sends, opens, or clicks. What should I use instead?** Use a Reaction event activity, a streaming audience built from click events, the suppression list, or a Read Audience journey on a scheduled run, depending on the use case.
* **How do I make a journey wait for fresh batch segmentation data?** Use a Read Audience journey with the Trigger after batch audience evaluation option enabled.
* **What if none of the alternatives work for my use case?** Contact your Adobe representative. Cases that cannot be addressed with existing alternatives are reviewed individually.

**Examples:**

* Use case 1, audience built on Journey Optimizer message tracking events: the Audience Qualification audience uses conditions based on email sends, opens, or clicks from Journey Optimizer internal tracking datasets, for example "profile received an email" or "profile opened an email".
* Use case 2, journey waiting for fresh batch segmentation data: you schedule a journey to run after a daily segmentation job and use an Audience Qualification activity to ensure the journey only fires once the latest audience data is available.
* Use case 3, large periodic batch audience activation: you activate or refresh a large audience (potentially millions of profiles) on a periodic basis, and the Audience Qualification journey fires for all newly qualified profiles at once.

**Best practices:**

* Exit criteria: going forward, use a streaming audience when configuring Exit criteria.
* Use case 1 (recommended alternatives):
  * Reacting to opens or clicks within the same journey: use the Reaction event activity.
  * Cross-journey click targeting: build a streaming audience from click events and use the Audience Qualification activity with that streaming audience.
  * Bounce-based suppression: use the Journey Optimizer native suppression list rather than modeling bounce behavior as an audience condition.
  * Any remaining send or open logic: switch to a Read Audience journey on a scheduled run to process the batch audience safely.
* Use case 2 (recommended alternative): use a Read Audience journey with the Trigger after batch audience evaluation option enabled, without requiring an Audience Qualification activity.
* Use case 3 (recommended alternative): use a Read Audience journey, which handles profiles in controlled batches and delivers more predictable, reliable journey execution at scale.

**Related pages:**

* For the full configuration guide and guardrails of the Audience Qualification activity: [Audience Qualification events](/help/using/building-journeys/audience-qualification-events.md)
* For how to configure scheduled batch audience entry and the Trigger after batch audience evaluation option: [Read Audience activity](/help/using/building-journeys/read-audience.md)
* For Exit criteria: [Exit criteria](/help/using/building-journeys/journey-properties.md)
* For how to react to opens and clicks within the same journey: [Reaction events](/help/using/building-journeys/reaction-events.md)
* For batch, streaming, and edge segmentation: [Audience evaluation methods](/help/using/audience/creating-a-segment-definition.md)
* For audience types and how they are built in Journey Optimizer: [About audiences](/help/using/audience/about-audiences.md)
* For how to access and configure bounce suppression: [Manage the suppression list](/help/using/configuration/manage-suppression-list.md)
* For journey guardrails: [Journey guardrails and limitations](/help/using/building-journeys/limitations.md)
* For real-time versus batch entry patterns with real-world examples: [Journey entry and exit criteria](/help/using/building-journeys/entry-exit-criteria-guide.md)
* For an end-to-end use case combining Read Audience, Reaction events, email, and push: [Send multi-channel messages](/help/using/building-journeys/journeys-uc.md)
* For an end-to-end use case for bulk audience activation with Read Audience: [Send a message to subscribers](/help/using/building-journeys/message-to-subscribers-uc.md)

**Personas:**

* **marketer:** Can replace a batch audience in an Audience Qualification activity with a Read Audience journey, a Reaction event activity or a streaming audience. Can use a Read Audience journey with the Trigger after batch audience evaluation option enabled, and use a streaming audience when configuring Exit criteria. The page states that, starting September 2026, publication is blocked for journeys using a batch audience in an Audience Qualification activity or in Exit criteria. Where: "Migration guide".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Identify your use case and follow the recommended migration path.
* **Next:** To configure scheduled batch audience entry: [Read Audience activity](/help/using/building-journeys/read-audience.md); To react to opens and clicks within the same journey: [Reaction events](/help/using/building-journeys/reaction-events.md)

+++

<!-- ai-section-version: 1 | source-hash: 68d0bd6e -->
