---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Presents the two types of AI models available in Journey Optimizer (Auto-optimization models and Personalized optimization models) and the main steps to be able to create and use AI models, so you can rank offers according to your business goals.

**Intents:**

* Understand what the trained model system does in Journey Optimizer.
* Identify the two types of AI models available in Journey Optimizer, Auto-optimization models and Personalized optimization models, and tell them apart.
* Find the main steps to be able to create and use AI models.
* Check what ranking models require for feedback events to be collected.
* Find the page to read for more on each AI model type and on each step.

**Glossary:**

* **AI models** *(product-specific)*: Models that you can create based on your business goals. An AI model will leverage events from the dataset to rank offers.
* **Trained model system** *(product-specific)*: The system that Journey Optimizer allows you to use to rank offers to display for a given profile.
* **Auto-optimization models** *(product-specific)*: One of the two AI model types. They aim to serve offers that maximize the return (KPIs) set by business clients. These KPIs could be in the form of conversion rates, revenue, etc. At this point, Auto-optimization focuses on optimizing offer clicks with offer conversion as our target.
* **Personalized optimization models** *(product-specific)*: One of the two AI model types. They allow you to define business goals and utilize customer data to train business-oriented models to serve personalized offers and maximize KPIs.

**Guardrails:**

* Ranking models require feedback events to be sent in as experience events in order to be collected (Important note under the step to configure your offer schema to automatically capture events).

**Terminology:**

* Canonical name: Auto-optimization models — variants: Auto-optimization
* Canonical name: Personalized optimization models — variants: personalized optimization
* **Do not confuse:** "Auto-optimization models" ≠ "Personalized optimization models": Auto-optimization is non-personalized and optimizes based on "global" performance of the offers.

**FAQ:**

* **What types of AI models are available in Journey Optimizer?** Two types: Auto-optimization models and Personalized optimization models.
* **How do Auto-optimization models and Personalized optimization models differ?** Auto-optimization is non-personalized and optimizes based on "global" performance of the offers. Personalized optimization models allow you to define business goals and utilize customer data to train business-oriented models to serve personalized offers and maximize KPIs.
* **What are the main steps to be able to create and use AI models?** Create a dataset where conversion and impression events will be collected; create an AI model that will leverage events from the dataset to rank offers; configure your offer schema to automatically capture events; assign the AI model to a selection strategy to rank eligible offers; monitor your AI model's training status and performance.
* **What do ranking models require for feedback events to be collected?** Ranking models require feedback events to be sent in as experience events in order to be collected.
* **What does the trained model system do?** It ranks offers to display for a given profile. This feature enables you to create different AI models based on your business goals; using these different goal-based strategies in a decision, the trained model system will help you understand how the different AI models are impacting your goals.
* **What does Auto-optimization focus on?** At this point, Auto-optimization focuses on optimizing offer clicks with offer conversion as our target.

**Related pages:**

* To learn more about Auto-optimization models: [Auto-optimization models](/help/using/experience-decisioning/ranking/auto-optimization-model.md)
* To learn more about Personalized optimization models: [Personalized optimization model](/help/using/experience-decisioning/ranking/personalized-optimization-model.md)
* For the step to create a dataset where conversion and impression events will be collected: [Create a dataset to collect events](/help/using/experience-decisioning/data-collection/create-dataset.md)
* For the step to create an AI model that will leverage events from the dataset to rank offers: [Create AI models](/help/using/experience-decisioning/ranking/create-ai-models.md)
* For the step to configure your offer schema to automatically capture events: [Configure events capture](/help/using/experience-decisioning/data-collection/schema-requirement.md)
* For Decisioning data collection, linked from the Important note on feedback events: [Learn more about Decisioning data collection](/help/using/experience-decisioning/data-collection/data-collection.md)
* For the step to assign the AI model to a selection strategy to rank eligible offers: [Create selection strategies](/help/using/experience-decisioning/selection-strategies.md)
* For the step to monitor your AI model's training status and performance: [AI model monitoring](/help/using/experience-decisioning/ranking/ai-model-observability.md)

**Personas:**

* **marketer:** Can use a trained model system that ranks offers to display for a given profile. Can create different AI models based on business goals and use them in a decision. Can use two types of AI models available in Journey Optimizer: Auto-optimization models and Personalized optimization models. Can use Auto-optimization models, which aim to serve offers that maximize the return (KPIs) set by business clients. The page states that Auto-optimization is non-personalized and optimizes based on 'global' performance of the offers. The page states that at this point Auto-optimization focuses on optimizing offer clicks with offer conversion as the target. Can define business goals with Personalized optimization models, which utilize customer data to train business-oriented models to serve personalized offers and maximize KPIs. Can create and use AI models by following the main steps the page lists. Can create a dataset where conversion and impression events will be collected. Can create an AI model that will leverage events from the dataset to rank offers. Can configure the offer schema to automatically capture events, and assign the AI model to a selection strategy to rank eligible offers. Can monitor the training status and performance of the AI model. The page states that ranking models require feedback events to be sent in as experience events in order to be collected. Where: "Get started with AI models".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Create a dataset where conversion and impression events will be collected.
* **Success check:** Monitor the training status and performance of your AI model. When you use the AI models in a decision, the trained model system will help you understand how they are impacting your goals.
* **Next:** To learn more about Auto-optimization models: [Auto-optimization models](/help/using/experience-decisioning/ranking/auto-optimization-model.md); To learn more about Personalized optimization models: [Personalized optimization model](/help/using/experience-decisioning/ranking/personalized-optimization-model.md)

+++

<!-- ai-section-version: 1 | source-hash: 98e715dc -->
