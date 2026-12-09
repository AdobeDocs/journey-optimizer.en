---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** When a change to a Decisioning object is activated, it is propagated across all related objects, and campaigns and journeys then use the most recently activated objects; runtime behavior differs for unitary and batch journey actions.

**Intents:**

* Understand why a change to one Decisioning object can affect several related objects.
* Know what happens when a change to a Decisioning object is activated.
* Know how long a change can take to fully activate, including in Canada.
* Know whether republishing is required for campaigns and journeys after Decisioning objects are updated and activated.
* Tell when a journey action is a unitary action and when it is a batch action.
* Know which activated Decisioning objects a unitary action and a batch action use.

**Glossary:**

* **Decisioning objects** *(product-specific)*: interdependent objects managed by Decisioning, for example decision items, collections, decision rules, and ranking methods. A single object can be referenced by multiple other objects.
* **Activation** *(product-specific)*: the step that makes sure that all impacted Decisioning objects are synchronized before they become available for delivery. It includes resolving the impacted objects, synchronizing dependencies, and propagating the updates to the hub and edge environments.
* **Propagation** *(product-specific)*: the change is propagated across all related objects, and the updates are distributed to both hub delivery and edge delivery.
* **Unitary action** *(product-specific)*: the default type of journey action. It evaluates decisioning logic for each individual profile as they reach the action, and uses the most recently activated Decisioning objects at the time the individual profile reaches the action.
* **Batch action** *(product-specific)*: a journey action preceded by a Read Audience activity on the journey canvas. It processes a defined audience group and uses the most recently activated Decisioning objects at the time the batch action starts. All profiles processed within that batch use the same activated decisioning state.

**Guardrails:**

* Changes can take up to 15 minutes to fully activate across all data regions, and up to 30 minutes for Canada.
* During this window, previously activated versions may still be in use until propagation completes.

**Terminology:**

* Do not confuse: "activating the message action" ≠ "activating the Decisioning objects that provide content to that action". This page explains how Decisioning objects are activated.
* Do not confuse: "unitary action" (decisioning logic evaluated for each individual profile as they reach the action) ≠ "batch action" (the action processes a defined audience group, with the objects activated at the time the batch action starts).

**FAQ:**

* **Is republishing required after Decisioning objects are updated and activated?** No. Campaigns and journeys that use Decisioning always reference the most recently activated versions of Decisioning objects, and no republishing is required.
* **How long does it take for a change to fully activate?** Up to 15 minutes across all data regions, and up to 30 minutes for Canada.
* **Why might an older version still be used just after I activate a change?** During the activation window, previously activated versions may still be in use until propagation completes.
* **When does a journey action become a batch action?** When it is preceded by a Read Audience activity on the journey canvas. By default, journey actions are unitary actions.
* **Do all profiles in a batch action use the same Decisioning objects?** Yes. All profiles processed within that batch use the same activated decisioning state, the one at the time the batch action starts.
* **Why can one change affect several Decisioning objects?** Decisioning objects are interdependent: a single object can be referenced by multiple other objects, and updates must be propagated across all affected relationships to ensure consistency.

**Related pages:**

* To learn when changes take effect: [When do changes take effect?](/help/using/experience-decisioning/decisioning-troubleshooting.md)
* To learn about the activity that makes a following journey action a batch action: [Read Audience](/help/using/building-journeys/read-audience.md)

**Personas:**

* **marketer:** Can update and activate Decisioning objects without republishing the campaigns and journeys that use them. Can make a journey action a batch action by preceding it with a Read Audience activity on the journey canvas. The page states that changes can take up to 15 minutes to fully activate across all data regions, and up to 30 minutes for Canada. Where: "Runtime behavior in campaigns and journeys".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Change a Decisioning object and activate the change.
* **Next:** To learn more about when changes to Decisioning objects take effect: [When do changes take effect?](/help/using/experience-decisioning/decisioning-troubleshooting.md)

+++

<!-- ai-section-version: 1 | source-hash: e5b3c42e -->
