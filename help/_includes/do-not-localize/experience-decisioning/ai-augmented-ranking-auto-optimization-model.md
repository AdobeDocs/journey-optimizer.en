---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Explains how the Auto-optimization reinforcement learning model explores and ranks offers to maximize click-through rate, how it balances optimization with learning, and when to use it for single-channel optimization.

**Intents:**

* Decide when to use the Auto-optimization model for single-channel optimization.
* Identify the requirements and limits of the Auto-optimization model.
* Understand how the Auto-optimization model explores offers and ranks them to maximize click-through rate.
* Understand how the Auto-optimization model balances optimization with learning with multi-armed bandits.
* Understand how new offers and existing offers are treated by the model.
* Understand how Thompson sampling selects an offer and updates its belief about the average reward.

**Glossary:**

* **Auto-optimization model** *(product-specific)*: the Adobe Journey Optimizer reinforcement learning model which maximizes offer click-through rate (CTR) by exploring all offers (or content), then ranking items based on predicted CTR, after eligibility rules and frequency caps are applied.
* **Reinforcement learning**: models which seek to maximize an objective by choosing actions with better predicted outcomes. Auto-optimization is a reinforcement learning model which learns about the click-through performance of offers based on real-world customer behavior.
* **Explore-exploit tradeoff**: what reinforcement learning models must manage, that is, balance optimization with learning, because a model that always presented every customer with the item(s) with the best predicted outcome would never learn about the performance of new items introduced over time (the so-called "cold start problem"), nor would it learn about changes in the performance of other existing items resulting from changes in the behavior of customers over time.
* **Multi-armed bandit**: the common approach Auto-optimization uses to manage the tradeoff. It makes ranking decisions based on the predicted click-through rate of each item, the differences in the predicted click-through rate of each item, and the model's degree of uncertainty about its predictions for each item, and utilizes this information, along with random variability, to choose the actions to take.
* **Ensemble algorithm**: Auto-optimization is an ensemble algorithm which contains multiple multi-armed bandits in order to ensure all offers are adequately explored while maximizing overall performance.
* **Supervising multi-armed bandit**: when responding to a ranking request, a "supervising" multi-armed bandit first makes a choice of whether this request should be biased towards exploration or biased towards exploitation, using an "epsilon-greedy" approach.
* **Second layer of ranking**: performed by one of two Thompson sampling bandits.
    * **Exploration-focused bandit**: 10% of traffic is allocated towards it; it is more likely to recommend new offers or those with limited data, under the assumption that the model would benefit from learning more about customer behavior in response to these offers.
    * **Exploitation-focused bandit**: 90% of traffic is allocated towards it; it is more likely to consistently recommend high-performing offers over time, under the assumption that new or low-data offers are more likely to underperform until proven otherwise.
* **Priors**: in a technical sense, the assumptions of the two bandits are parameters of the prior probability distribution, also referred to as priors. As offers gather more display and click data, the influence of the chosen priors becomes lower, and the predictions made by the two bandits tend to converge over time.
* **New offers**: offers with fewer than 100 displays and/or 5 click events within the last 14 days are treated by the model as new offers, and are only eligible to be served by the exploration bandit.
* **Existing offers**: offers with more than 100 displays and 5 click events within the last 14 days are treated by the model as existing offers, and are eligible to be served by both exploration and exploitation bandits.
* **Thompson sampling**: a Bayesian approach to the multi-armed bandit problem. The model treats the average reward from each offer as a random variable and uses the data collected so far to update its "belief" about the average reward. For every decision, a point is sampled from each posterior reward distribution and the offer whose sampled reward had the highest value is selected.
* **Posterior probability distribution**: the mathematical representation of the "belief" about the average reward, essentially a range of values for the average reward, along with the plausibility (or probability) that the reward has that value for each offer.
* **Bayesian Inference**: the process of updating beliefs as more evidence becomes available. As more samples are collected, the confidence increases, and a more accurate estimate of the possible reward is obtained (corresponding to narrower reward distributions).
* **Prior probability and posterior probability**: distributions are calculated and updated using Bayes Theorem: `Posterior = Likelihood * Prior`. The prior probability is the initial guess about the probability for producing an output; the probability after some evidence has been collected is known as the posterior probability.
* **Binary rewards**: Auto-optimization is designed to consider binary rewards (click/no-click). In this case, the likelihood represents the number of successes from N trials and is modeled by a binomial distribution.
* **Conjugate prior**: for some likelihood functions, if you choose a certain prior, the posterior ends up being in the same distribution as the prior. Such a prior is called a conjugate prior, and it makes the calculation of the posterior distribution very simple.
* **Beta distribution**: a conjugate prior to the binomial likelihood (binary rewards), and so a convenient and sensible choice for the prior and posterior probability distributions. It takes two parameters, α and β, which can be thought of as the count of successes and failures. An initial value must be chosen for these parameters: the exploration-biased and the exploitation-biased Thompson sampling bandits utilize different initial α, β priors in their beta distributions.
* **Weighting factors**: in a general Thompson sampling approach, the posterior is calculated by simply adding the number of successes and failures to the existing parameters α, β. Auto-optimization utilizes different weighting factors for new successes and failures to modify the impact of new data vs. prior data in both the exploration-biased and exploitation-biased bandits.

**Guardrails:**

* Auto-optimization models cannot be utilized in requests to the Batch Decisioning API.
* Auto-optimization always optimizes for offer clicks.
* Auto-optimization attempts to find overall winning offers and does not find a personalized ranking for each customer.
* Until the first time an auto-optimization model is trained, offers within a selection strategy utilizing an auto-optimization model will be served at random.

**Prerequisites and permissions:**

* Auto-optimization requires a training dataset containing offer display events, offer click events, and the Experience Event - Proposition Interactions field group.
* To train an auto-optimization model, the dataset must meet the following minimum requirements: at least 2 offers in the dataset must have at least 100 display events and 5 click events within the last 14 days.

**Terminology:**

* Canonical name: Auto-optimization model — variants: Auto-optimization, Auto-optimization models
* Canonical name: click-through rate — Acronym: CTR — variant: offer click-through rate
* Synonyms: "Thompson sampling" = "Bayesian bandits"; "posterior probability distribution" = "posterior reward distribution"; "exploration bandit" = "exploration-focused bandit" = "exploration-biased Thompson sampling bandit"; "exploitation bandit" = "exploitation-focused bandit" = "exploitation-biased Thompson sampling bandit"

**FAQ:**

* **When is the Auto-optimization model a good choice?** Auto-optimization can be used any time you want quick and easy setup, want to find overall winning offers, and want to maximize offer clicks within a single channel. It is a good choice when offers change over time or frequently: the Auto-optimization model is retrained every six hours.
* **What does the Auto-optimization model require?** Auto-optimization requires a training dataset containing offer display events, offer click events, and the Experience Event - Proposition Interactions field group. To train an auto-optimization model, the dataset must meet the following minimum requirements: at least 2 offers in the dataset must have at least 100 display events and 5 click events within the last 14 days.
* **What are the limits of the Auto-optimization model?** Auto-optimization models cannot be utilized in requests to the Batch Decisioning API. Auto-optimization always optimizes for offer clicks, and it attempts to find overall winning offers and does not find a personalized ranking for each customer.
* **What happens before an auto-optimization model is trained for the first time?** Until the first time an auto-optimization model is trained, offers within a selection strategy utilizing an auto-optimization model will be served at random.
* **How does the Auto-optimization model balance optimization with learning?** Auto-optimization uses a multi-armed bandit approach and is an ensemble algorithm which contains multiple multi-armed bandits. A "supervising" multi-armed bandit first makes a choice of whether a ranking request should be biased towards exploration or biased towards exploitation; the second layer of ranking is performed by one of two Thompson sampling bandits, with 10% of traffic allocated towards the exploration-focused bandit and 90% of traffic allocated towards the exploitation-focused bandit.
* **What are the benefits of combining multiple bandits and allocating some dedicated traffic for exploration?** The page states that this approach provides several benefits: the model learns most quickly about the newest offers with the least data; the model continues to learn about all offers and responds to changes in customer behavior over time; the model does not overfit by aggressively favoring offers with higher apparent CTR but few observations, or aggressively disfavoring offers with lower apparent CTR but few observations; the model is robust to handling traffic allocation decisions across hundreds of offers with sparse click data and with very different amounts of historical data.

**Examples:**

* Use cases of the Auto-optimization model:
    * Choose the best offers to insert on a web page to maximize offer clicks.
    * Choose the best offers to insert in an email to maximize offer clicks.
    * Choose the best offers to insert in a mobile app screen to maximize offer clicks.
* Thompson sampling illustration with 3 different offers (Offer 1, Offer 2 and Offer 3):
    * Initially there is no evidence from the data, and all offers are assumed to have a uniform posterior reward distribution; a sample is drawn from the posterior reward distribution of each offer.
    * The sample selected from the distribution of Offer 2 has the highest value: this is an example of exploration. After showing Offer 2, any potential reward (for example conversion/no-conversion) is collected and the posterior distribution of Offer 2 is updated using Bayes Theorem. The posterior distributions are updated each time an offer is shown and the reward is collected.
    * In a later step, Offer 3 is selected despite Offer 1 having the highest average reward (its posterior reward distribution is furthest to the right): the process of sampling from each distribution has led to choosing an apparently suboptimal Offer 3, which gives the opportunity to learn more about the true reward distribution of Offer 3.
    * Eventually, if one offer (for example Offer 1) is a clear winner, its posterior reward distribution is separated from the others, the sampled reward from Offer 1 is likely to be the highest, and it is chosen with a higher probability: this is exploitation.

**Related pages:**

* To maximize for an objective other than offer clicks, or to find personalized rankings for each customer: [Personalized optimization](/help/using/experience-decisioning/ranking/personalized-optimization-model.md)

**Personas:**

* **marketer:** Can use Auto-optimization to maximize offer clicks within a single channel, for example on web pages, in emails or in mobile app screens. The page states that training requires at least 2 offers with at least 100 display events and 5 click events within the last 14 days. The page states that Auto-optimization always optimizes for offer clicks and does not find a personalized ranking for each customer. The page states that Auto-optimization models cannot be utilized in requests to the Batch Decisioning API. Where: "Use cases and benefits".

**Onboarding:**

* **Level:** Experienced
* **Next:** To maximize for an objective other than offer clicks, or to find personalized rankings for each customer: [Personalized optimization](/help/using/experience-decisioning/ranking/personalized-optimization-model.md)

+++

<!-- ai-section-version: 1 | source-hash: ec88fbc9 -->
