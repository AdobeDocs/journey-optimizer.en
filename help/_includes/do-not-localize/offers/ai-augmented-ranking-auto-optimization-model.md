---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how the Auto-optimization model of the legacy Decision Management capability ranks offers to maximize offer click-through rate (CTR), what it requires, and how it balances optimization with learning.

**Intents:**

* Decide whether Auto-optimization fits a use case that needs quick and easy setup, overall winning offers and maximum offer clicks within a single channel.
* Check the training dataset requirements and the minimum display and click events needed to train an auto-optimization model.
* Understand how the model treats new offers and existing offers.
* Understand how the supervising multi-armed bandit and the two Thompson sampling bandits rank offers.
* Identify when to use the Personalized optimization model instead of Auto-optimization.

**Glossary:**

* **Auto-optimization model** *(product-specific)*: A reinforcement learning model which maximizes offer click-through rate (CTR) by exploring all offers (or content), then ranking items based on predicted CTR, after eligibility rules and frequency caps are applied. It is an ensemble algorithm which contains multiple multi-armed bandits.
* **Reinforcement learning model**: A model that seeks to maximize an objective by choosing actions with better predicted outcomes.
* **Cold start problem**: The fact that a model that always presented every customer with the items with the best predicted outcome would never learn about the performance of new items introduced over time.
* **Explore-exploit tradeoff**: The balance between optimization and learning that reinforcement learning models must manage.
* **Multi-armed bandit**: The approach Auto-optimization uses to manage the explore-exploit tradeoff. It makes ranking decisions based on the predicted click-through rate of each item, the differences in the predicted click-through rate of each item, and the model's degree of uncertainty about its predictions for each item, along with random variability.
* **Supervising multi-armed bandit** *(product-specific)*: The bandit that, when responding to a ranking request, first chooses whether the request should be biased towards exploration or towards exploitation, using an "epsilon-greedy" approach.
* **Exploration-focused bandit** *(product-specific)*: The Thompson sampling bandit that receives 10% of traffic and is more likely to recommend new offers or offers with limited data.
* **Exploitation-focused bandit** *(product-specific)*: The Thompson sampling bandit that receives 90% of traffic and is more likely to consistently recommend high-performing offers over time.
* **Thompson sampling**: A Bayesian approach to the multi-armed bandit problem. It treats the average reward from each offer as a random variable, samples a point from each posterior reward distribution for every decision, and selects the offer whose sampled reward had the highest value.
* **Priors**: The parameters of the prior probability distribution, which hold the assumptions of the exploration-focused and exploitation-focused bandits. As offers gather more display and click data, the influence of the chosen priors becomes lower.
* **Prior probability**: The initial guess about the probability for producing an output.
* **Posterior probability**: The probability after some evidence has been collected.
* **Bayesian Inference**: The process of updating beliefs as more evidence becomes available.
* **Conjugate prior**: A prior for which the posterior ends up in the same distribution as the prior, for some likelihood functions.
* **Beta distribution**: A conjugate prior to the binomial likelihood (binary rewards). It takes two parameters, α and β, which can be thought of as the count of successes and failures.

**Guardrails:**

* Auto-optimization models cannot be utilized in requests to the Batch Decisioning API.
* Feedback needed to build the model must be sent in as an experience event. It should not be sent in automatically in Journey Optimizer channels.
* Auto-optimization always optimizes for offer clicks.
* Auto-optimization attempts to find overall winning offers and does not find a personalized ranking for each customer.
* To train an auto-optimization model, at least 2 offers in the dataset must have at least 100 display events and 5 click events within the last 14 days.
* Offers with fewer than 100 displays and/or 5 click events within the last 14 days are treated by the model as new offers, and are only eligible to be served by the exploration bandit.
* Offers with more than 100 displays and 5 click events within the last 14 days are treated by the model as existing offers, and are eligible to be served by both exploration and exploitation bandits.
* Until the first time an auto-optimization model is trained, offers within a selection strategy utilizing an auto-optimization model are served at random.

**Prerequisites and permissions:**

* A training dataset containing offer display events, offer click events, and the Experience Event - Proposition Interactions field group.

**Terminology:**

* Canonical name: Clickthrough rate — Acronym: CTR — variants: click-through rate
* Canonical name: Auto-optimization model — variants: Auto-optimization, auto-optimization model
* Canonical name: Thompson sampling — variants: Bayesian bandits, Thompson sampling bandit
* Canonical name: Explore-exploit tradeoff — variants: balance optimization with learning
* Do not confuse: "Decision Management" (the legacy capability covered by this page) ≠ "Decisioning" (the new capability, which has its own Auto-optimization models page)

**FAQ:**

* **What does Auto-optimization optimize for?** Auto-optimization always optimizes for offer clicks. To maximize for an objective other than offer clicks, use the Personalized optimization model.
* **Can auto-optimization models be used with the Batch Decisioning API?** No. Auto-optimization models cannot be utilized in requests to the Batch Decisioning API.
* **How often is the Auto-optimization model retrained?** The Auto-optimization model is retrained every six hours.
* **How are offers served before the model is trained?** Until the first time an auto-optimization model is trained, offers within a selection strategy utilizing an auto-optimization model are served at random.
* **How is traffic split between the two Thompson sampling bandits?** 10% of traffic is allocated towards the exploration-focused bandit and 90% towards the exploitation-focused bandit.
* **Does Auto-optimization find a personalized ranking for each customer?** No. It attempts to find overall winning offers. To find personalized rankings for each customer, use the Personalized optimization model.

**Examples:**

* Choose the best offers to insert on a web page, in an email or in a mobile app screen to maximize offer clicks.
* Auto-optimization is a good choice when offers change over time or frequently: the Auto-optimization model is retrained every six hours.

**Related pages:**

* For auto-optimization models in the new Decisioning capability: [Auto-optimization models](/help/using/experience-decisioning/ranking/auto-optimization-model.md)
* To find out which capability you are using: [Learn about Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* To maximize for an objective other than offer clicks, or to find personalized rankings for each customer: [Personalized optimization](/help/using/offers/ranking/personalized-optimization-model.md)

**Personas:**

* **marketer:** Can choose the best offers to insert on a web page, in an email or in a mobile app screen to maximize offer clicks. The page states that Auto-optimization always optimizes for offer clicks. Where: "Use cases and benefits".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Send the feedback needed to build the model in as an experience event.

+++

<!-- ai-section-version: 1 | source-hash: b352926c -->
