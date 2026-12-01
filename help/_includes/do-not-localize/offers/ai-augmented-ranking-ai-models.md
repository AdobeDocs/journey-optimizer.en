---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** In the legacy Decision Management capability, Journey Optimizer allows you to use a trained model system that ranks offers to display for a given profile, and to create different AI models based on your business goals.

**Intents:**

* Create different AI models based on your business goals to rank offers.
* Choose between the two types of AI models: Auto-optimization models and Personalized optimization models.
* Follow the main steps to create and use an AI model, from creating a dataset to assigning the AI model to a placement in a decision.
* Assign an AI model to a placement in a decision to rank eligible offers.

**Glossary:**

* **AI model** *(product-specific)*: A goal-based strategy that you create based on your business goals and use in a decision to rank offers. The trained model system helps you understand how the different AI models are impacting your goals.
* **Auto-optimization model** *(product-specific)*: An AI model that aims to serve offers that maximize the return (KPIs) set by business clients, for example conversion rates or revenue. It is non-personalized and optimizes based on the "global" performance of the offers. At this point, Auto-optimization focuses on optimizing offer clicks with offer conversion as the target.
* **Personalized optimization model** *(product-specific)*: An AI model that allows you to define business goals and utilizes customer data to train business-oriented models to serve personalized offers and maximize KPIs.

**Prerequisites and permissions:**

* AI models require feedback events to be sent in as experience events in order to be collected.

**Applicability:**

* Applies to: the legacy Decision Management capability. The new Decisioning capability has its own Get started with AI models page.
* Does not apply to: Journey Optimizer authored channels. Currently, AI models are not supported in Journey Optimizer authored channels.

**Terminology:**

* Canonical name: Decision Management — variants: legacy Decision Management, Decision management
* Do not confuse: "Decision Management" (the legacy capability covered by this page) ≠ "Decisioning" (the new capability).
* Do not confuse: "AI model" ≠ "ranking formula" ≠ "priority score". For each channel, the trained model system leverages multiple data points to determine which offer should be presented first for a given placement, rather than taking into account the offers' priority scores or a ranking formula.

**FAQ:**

* **What types of AI models are available in Journey Optimizer?** Two types: Auto-optimization models and Personalized optimization models.
* **What are the main steps to create and use AI models?** Create a dataset where conversion and impression events will be collected, create an AI model that will leverage events from the dataset to rank offers, configure your offer schema to automatically capture events, and assign the AI model to a placement in a decision to rank eligible offers.
* **Are AI models supported in Journey Optimizer authored channels?** No. Currently, AI models are not supported in Journey Optimizer authored channels.
* **How must feedback events be sent for AI models?** AI models require feedback events to be sent in as experience events in order to be collected.
* **Is an Auto-optimization model personalized?** No. Auto-optimization is non-personalized and optimizes based on the "global" performance of the offers.
* **Does this page cover AI models for the new Decisioning capability?** No. This page covers AI models for the legacy Decision Management capability. If you are using the new Decisioning capability, refer to Get started with AI models for Decisioning.

**Examples:**

* AI models per channel: you can select an AI model for the email channel and another one for the push channel.

**Related pages:**

* If you are using the new Decisioning capability: [Get started with AI models](/help/using/experience-decisioning/ranking/ai-models.md)
* If you are not sure which capability you are using: [Learn about Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* For ranking with a formula instead of an AI model: [ranking formula](/help/using/offers/ranking/create-ranking-formulas.md)
* For Auto-optimization models: [Auto-optimization models](/help/using/offers/ranking/auto-optimization-model.md)
* For Personalized optimization models: [Personalized optimization model](/help/using/offers/ranking/personalized-optimization-model.md)
* To create a dataset where conversion and impression events will be collected: [Create a dataset to collect events](/help/using/offers/data-collection/create-dataset.md)
* To create an AI model: [Create AI models](/help/using/offers/ranking/create-ranking-strategies.md)
* To configure your offer schema to automatically capture events: [Configure data collection](/help/using/offers/data-collection/schema-requirement.md)
* For how feedback events are collected: [Learn more about Decision management data collection](/help/using/offers/data-collection/data-collection.md)
* To assign the AI model to a placement in a decision: [Configure offers selection in decisions](/help/using/offers/offer-activities/configure-offer-selection.md)

**Personas:**

* **marketer:** Can create different AI models based on business goals to rank the offers to display for a given profile. Can choose between Auto-optimization models and Personalized optimization models. Can assign an AI model to a placement in a decision to rank eligible offers. Can select an AI model for the email channel and another one for the push channel. The page states that currently, AI models are not supported in Journey Optimizer authored channels. Where: "Creating an AI model".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Create a dataset where conversion and impression events will be collected.

+++

<!-- ai-section-version: 1 | source-hash: 2da15c19 -->
