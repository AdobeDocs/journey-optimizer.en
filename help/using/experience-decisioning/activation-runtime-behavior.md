---
solution: Journey Optimizer
product: journey optimizer
title: Decisioning activation and runtime behavior
description: Learn how changes to Decisioning objects are activated and propagated, and how campaigns and journeys use the most recently activated objects in unitary and batch actions.
feature: Decisioning
topic: Personalization
role: User
level: Intermediate
keywords: decisioning, activation, propagation, republish, runtime, unitary action, batch action, read audience
---
# Decisioning activation and runtime behavior {#activation-runtime-behavior}

>[!BEGINSHADEBOX]

**On this page:** Learn how changes to Decisioning objects are activated and propagated, how long activation takes, and how campaigns and journeys use the most recently activated objects, in unitary and in batch journey actions.

>[!ENDSHADEBOX]

Decisioning provides the optimal experience for each profile: it selects the content of the message actions in your campaigns and journeys. In this context, activation can mean activating the message action, or activating the Decisioning objects that provide content to that action. This page explains how Decisioning objects are activated.

Decisioning manages a network of interconnected objects. Because these objects have complex relationships, a change to one object can impact many others across the decisioning model.

## Relationships between Decisioning objects {#entity-relationships}

Decisioning objects (for example, decision items, collections, decision rules, and ranking methods) are interdependent.

* A single object can be referenced by multiple other objects.
* A change to one object can affect several related objects.
* Updates must be propagated across all affected relationships to ensure consistency.

Because of this interconnected structure, activation makes sure that all impacted objects are synchronized before they become available for delivery.

## Activation and propagation {#activation-propagation}

When you change a Decisioning object and the change is activated:

1. The change is propagated across all related objects.
1. The updates are distributed to both hub delivery and edge delivery.

### Activation timing {#activation-timing}

Changes can take **up to 15 minutes** to fully activate across all data regions, and **up to 30 minutes** for Canada. This includes:

* Resolving the impacted objects
* Synchronizing dependencies
* Propagating the updates to the hub and edge environments

During this window, previously activated versions may still be in use until propagation completes. Learn more in [When do changes take effect?](decisioning-troubleshooting.md#timing)

## Runtime behavior in campaigns and journeys {#runtime-behavior}

Campaigns and journeys that use Decisioning always reference the most recently activated versions of Decisioning objects. No republishing is required when these objects are updated and activated.

However, runtime behavior differs depending on whether the journey action is **unitary** or **batch**.

## Unitary vs batch actions in journeys {#unitary-vs-batch}

Journey actions behave differently based on how they are triggered.

### Unitary actions {#unitary-actions}

By default, journey actions are **unitary actions**.

* A unitary action evaluates decisioning logic **for each individual profile as they reach the action**.
* The action uses the **most recently activated Decisioning objects at the time the individual profile reaches the action**.
* This allows real-time alignment with the latest activated decision logic.

### Batch actions {#batch-actions}

A journey action becomes a **batch action** if it is preceded by a [Read Audience](../building-journeys/read-audience.md) activity on the journey canvas.

* In this case, the action processes a defined audience group.
* The action uses the **most recently activated Decisioning objects at the time the batch action starts**.
* All profiles processed within that batch use the same activated decisioning state.

This ensures consistency within the batch execution window.

{{$include /help/_includes/do-not-localize/experience-decisioning/ai-augmented-activation-runtime-behavior.md}}
