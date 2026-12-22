---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Create an AI model in Decisioning > Orchestration ranking, then reference it in a ranking formula assigned to a rule set, so journeys are ranked dynamically based on trained model scores when the cap is applied.

**Intents:**

* Create an AI model for journey ranking from the AI models tab of Orchestration ranking.
* Select the optimization metric, the datasets and the audiences used by the AI model.
* Reference the AI model in a ranking formula with the Select AI model button.
* Use AI model score as the ranking method in a Criterion section of a ranking formula.
* Select the ranking formula as the ranking method of a rule set and apply the rule set to journeys.

**Glossary:**

* **AI model** *(product-specific)*: a model used in ranking formulas to dynamically rank journeys based on trained model scores, instead of using priority.
* **Ranking object** *(product-specific)*: the entity that the ranking formula will apply to. By default, the ranking object is set to Journey.
* **Optimization metric** *(product-specific)*: the metric that the AI model is optimized on, selected from the metrics of your default Customer Journey Analytics data view.
* **Conversion rate**: the basis of the ranking, calculated as Total number of conversion events / Total number of impression events.
* **Impression events**: items that are displayed.
* **Conversion events**: items that result in clicks or conversions.
* **AI model score** *(product-specific)*: a ranking method selected in a Criterion section of a ranking formula.
* **Rule set** *(product-specific)*: defines caps on journey entry or concurrency.

**Guardrails:**

* Only the datasets created from schemas associated with the Experience Event - Proposition Interactions field group are displayed in the dataset drop-down list.
* You can select up to 5 datasets.
* You can select up to 50 audiences.
* Only one rule set can be applied to a journey at a time.
* The AI model requires a unique name; the description is optional ("if needed").

**Prerequisites and permissions:**

* The feature is in Limited Availability. Contact your Adobe representative to gain access.
* AI models are only available to organizations that have purchased the Decisioning add-on offering.

**Terminology:**

* Canonical name: AI model.
* Canonical name: Customer Journey Analytics — Acronym: CJA.
* Do not confuse: "priority" ≠ "AI model". The priority assigned to each journey determines which journeys are selected; instead of priority, AI models in ranking formulas rank journeys dynamically based on trained model scores.
* Do not confuse: "ranking formula" ≠ "rule set". The ranking formula references the AI model; the rule set uses the formula as its ranking method, holds the journey capping rules and is applied to journeys.

**FAQ:**

* **Who can use AI models to rank journeys?** Organizations that have purchased the Decisioning add-on offering, once they have access to this Limited Availability feature.
* **On what does Journey Optimizer rank?** On the conversion rate, calculated from the impression events and conversion events captured using the Web SDK or the Mobile SDK.
* **Why does a dataset not display in the drop-down list?** Only datasets created from schemas associated with the Experience Event - Proposition Interactions field group are displayed.
* **When is the AI model available in a ranking formula?** After you save and activate it, the AI model is available for selection when you create a ranking formula.
* **Can a journey use several rule sets?** No. Only one rule set can be applied to a journey at a time.
* **When are journeys ranked with the AI model?** All journeys that use the rule set are ranked with the formula referencing the selected AI model when the cap is applied.

**Examples:**

* Ranking formula with an AI model: in a Criterion section, if the journey has a "Promo" tag, the ranking score is the AI model score.

**Related pages:**

* To define caps on journey entry or concurrency: [rule sets](/help/using/conflict-prioritization/rule-sets.md)
* To create the dataset where conversion and impression events are collected: [Create a dataset](/help/using/experience-decisioning/data-collection/create-dataset.md)
* To create a ranking formula, assign it to a rule set and apply the rule set to a journey: [Create a ranking formula](/help/using/conflict-prioritization/journey-ranking-formulas.md)

**Personas:**

* **marketer:** Can create an AI model from the AI models tab of Orchestration ranking, then select its optimization metric, datasets and audiences before saving and activating it. Can reference the AI model in a ranking formula with the Select AI model button and select AI model score as the ranking method in a Criterion section. The page states that you can select up to 5 datasets and up to 50 audiences. Where: "Create an AI model".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Create a dataset where conversion events will be collected.
* **Success check:** The AI model is available for selection when you create a ranking formula.
* **Previous:** To create the dataset where conversion events will be collected: [Create a dataset](/help/using/experience-decisioning/data-collection/create-dataset.md)
* **Next:** To create a ranking formula that references the AI model: [Create a ranking formula](/help/using/conflict-prioritization/journey-ranking-formulas.md)

+++

<!-- ai-section-version: 1 | source-hash: f213ea72 -->
