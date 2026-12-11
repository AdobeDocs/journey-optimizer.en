---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create AI models in the legacy Decision Management capability of Journey Optimizer to rank offers based on your business goals.

**Intents:**

* Create an AI model from the AI models list, reached from the Ranking tab of the Components menu.
* Choose the type of AI model to create: Auto-optimization or Personalized optimization.
* Select the dataset(s) where the conversion and impression events are collected.
* Select the segment(s) used to train a Personalized optimization AI model.
* Save and activate an AI model.

**Glossary:**

* **AI model** *(product-specific)*: In Decision Management, a model that Journey Optimizer uses to rank offers based on your business goals.
* **Auto-optimization** *(product-specific)*: A type of AI model that optimizes offers based on past offer performance.
* **Personalized optimization** *(product-specific)*: A type of AI model that optimizes and personalizes offers based on audiences and offer performance.
* **Optimization metric** *(product-specific)*: The section of the AI model that provides information on the conversion event used by the AI model to calculate offers' ranking.
* **Conversion rate**: The metric Journey Optimizer uses to rank offers: Total number of conversion events / Total number of impression events.
* **Impression events**: Offers that are displayed.
* **Conversion events**: Offers that result in clicks via email or web.

**Guardrails:**

* Only the datasets created from schemas associated with the Experience Event - Proposition Interactions field group are displayed in the dataset drop-down list of an AI model.
* For a Personalized optimization AI model, you can select up to 50 audiences.

**Prerequisites and permissions:**

* To create, edit, or delete AI models, you must have the Manage Ranking Strategies permission.
* A dataset where conversion events will be collected, created before you create the AI model.
* To be able to send in event types (offer displayed or offer clicked), you must set the correct value for each event type in an experience event that is sent into Adobe Experience Platform.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: field group — variants: mixin (previous name of field group)
* Do not confuse: "Decision Management" (the legacy capability this page covers) ≠ "Decisioning" (the new capability, with its own Create AI models page)

**FAQ:**

* **What permission do I need to create an AI model?** You must have the Manage Ranking Strategies permission to create, edit, or delete AI models.
* **What types of AI model can I create?** Auto-optimization, which optimizes offers based on past offer performance, and Personalized optimization, which optimizes and personalizes offers based on audiences and offer performance.
* **How does Journey Optimizer rank offers with an AI model?** It ranks offers based on the conversion rate: Total number of conversion events / Total number of impression events.
* **How are impression and conversion events captured?** These events are automatically captured using the Web SDK or the Mobile SDK that has been provided.
* **Which datasets are displayed in the drop-down list?** Only the datasets created from schemas associated with the Experience Event - Proposition Interactions field group.
* **How many audiences can I select for a Personalized optimization AI model?** You can select up to 50 audiences.

**Related pages:**

* For AI models in the new Decisioning capability: [Create AI models](/help/using/experience-decisioning/ranking/create-ai-models.md)
* To find out which capability you are using: [Learn about Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* For the Manage Ranking Strategies permission: [Permission levels](/help/using/administration/high-low-permissions.md)
* To create the dataset where conversion events are collected: [Create a dataset to collect events](/help/using/offers/data-collection/create-dataset.md)
* For the Auto-optimization type: [Auto-optimization models](/help/using/offers/ranking/auto-optimization-model.md)
* For the Personalized optimization type: [Personalized optimization model](/help/using/offers/ranking/personalized-optimization-model.md)
* To set the correct value for each event type in an experience event: [Configure data collection](/help/using/offers/data-collection/schema-requirement.md)

**Personas:**

* **marketer:** Can create an AI model from the AI models list, reached from the Ranking tab of the Components menu. Can specify a unique name and a description, and select Auto-optimization or Personalized optimization as the type of AI model. Can select the dataset(s) where the conversion and impression events are collected, then save and activate the AI model. Can select the segment(s) to use to train a Personalized optimization AI model. The page states that you can select up to 50 audiences. Where: "Create an AI model".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Create a dataset where conversion events will be collected.

+++

<!-- ai-section-version: 1 | source-hash: a3c646af -->
