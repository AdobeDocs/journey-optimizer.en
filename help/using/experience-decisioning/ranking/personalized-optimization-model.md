---
solution: Journey Optimizer
product: Journey Optimizer
title: Personalized optimization model
description: Understand how the personalized optimization AI model learns from customer and offer data to rank personalized offers and maximize your chosen KPI.
feature: Ranking, Decisioning
role: User
level: Experienced
exl-id: 1c7bcffe-5a25-444f-8a95-057b7a07f252
version: Journey Orchestration
TQID: 'https://experienceleague.adobe.com/ytq-DaCojPLwO0ReHyA6oYnAzepr02rthWrZwU-lehY'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: a4cb03e1-327e-499d-9de8-e0c0db8a63a2
    internal-label: Decision capabilities
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
  - id: 69102627-e6ba-56f5-ae85-9cc5357f529e
    internal-label: Offers
subfeature_v2:
  - id: a7a194a0-75e2-4913-8a83-14714fbf68e6
    internal-label: Decisioning API
  - id: eb547372-2a95-4d13-b0fd-f720c9895880
    internal-label: Edge Decisioning
  - id: 687cafea-8a14-5656-a74f-20be1c58b419
    internal-label: Ranking
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: cdd65e7e-8839-44a2-bc21-0e03623b5dd1
    internal-label: Optimization
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
  - id: eb30f47f-d87a-400f-8f78-63ce7979ff56
    internal-label: Machine learning
---
# Personalized optimization model {#personalized-optimization-model}

>[!BEGINSHADEBOX]

**On this page:** Understand how the personalized optimization model uses machine learning to learn from customer, offer, and contextual data, including its use cases, ensemble model components, dataset requirements, assumptions, and cold-start behavior, so you can decide when to use it to serve personalized offers and maximize your KPIs.

>[!ENDSHADEBOX]

By leveraging the state-of-the-art technologies in supervised machine learning and deep learning, Personalized optimization allows a business user (marketer) to define business goals and utilize their customer data to train business-oriented models to serve personalized offers and maximize KPIs.

Unlike non-personalized ranking which optimizes based on the global performance of each offer, Personalized optimization learns the relationship between an individual customer's attributes and the offers most likely to drive the chosen KPI for that customer. The result is an offer selection tailored to each profile rather than a single best offer served to everyone.

## Use cases and benefits {#use-cases}

Personalized optimization is well suited to decisioning scenarios where different customers respond differently to the available offers and where the catalog of offers is meaningfully differentiated and doesn't change often. Common use cases include:

* **Next-best-offer selection**: choosing which of several competing offers or promotions to present to each customer in real time.
* **Content personalization**: choosing which piece of content (e.g. banner, creative) or message for each customer across web, mobile, email, and other channels.
* **Audience-aware personalization**: incorporating audience membership, profile attributes, and contextual signals so that recommendations reflect who the customer is and the context of the interaction.
* **Revenue and value optimization**: optimizing toward continuous outcomes such as revenue or customer lifetime value, in addition to binary outcomes such as clicks and conversions.

Key benefits:

* Maximizes the business KPI you select by serving the offer each customer is most likely to respond to, rather than a single globally optimal offer.
* Continuously adapts as new interaction data arrives, balancing exploration of under-tested offers with exploitation of proven performers.
* Supports both binary and continuous optimization metrics, with ranking scores that can be used directly in AI Model Formula builder expressions.
* Reduces the manual effort of A/B testing and rules authoring by learning offer-to-customer fit automatically.

## Dataset requirements {#dataset}

To train a personalized optimization model, the dataset must have at least two offers with at least 250 display events (for example, impressions) and one success event (for example, click or conversion) each within the last 30 days.

Only the display and success events from decisions that this model ranked count toward these minimums. Before training, the events are deduplicated by proposition ID and offer ID, then matched with the ranking event of the same interaction. As a result, the number of usable events can be lower than the number of events in the dataset.

Offers with fewer than 250 display events and/or no success events within the last 30 days will remain eligible for inclusion in the exploration traffic and new offer booster traffic. They will also be eligible for inclusion in the personalization traffic but will be treated as equivalent to the worst scoring predicted offer in decisioning, until they meet the required minimum display/success events and the model gets re-trained.

Until the first time a personalized optimization model is trained, offers within a selection strategy utilizing a personalized optimization model will be served at random.

## How it works {#how}

The model learns complex feature interactions between offers, users' information and contextual information to recommend personalized offers to end users. Features are inputs into the model.

There are 4 types of features:

| Feature types | How to add features to models |
|--------------|----------------------------|
| Decisioning objects (placementID, activityID, decisionScopeID)| Part of the decision management feedback Experience Events sent to AEP|
| Audiences| 0-50 audiences can be added as features when creating or editing the Ranking AI model|
| Profile features (Limited Availability)| 0-50 profile attributes from your profile dataset schema can be added as features when creating or editing the Ranking AI model. These features can be of numeric, string, Enum, and binary datatype. Datetime, array, and key-value pair datatypes are not available. If applicable, DULE policies apply to selected profile features automatically.|
| Context features (Limited Availability)| Real-time context signals sent with the decision API request. Automatic context features (like channel ID) are always included. Pre-selected recommended context features (like device type, country code) can be removed, and 0-20 additional context features can be added when creating or editing the Ranking AI model. These features can be of numeric, string, Enum, and binary datatype. Datetime, array, and key-value pair datatypes are not available. Only available for inbound channels.|

>[!AVAILABILITY]
>
>Profile features and context features are currently available as a Limited Availability release. Contact your Adobe representative to gain access.

>[!IMPORTANT]
>
>You are responsible for ensuring that data used to train Personalized optimization models — including profile, audience, and context features — is appropriate for your use case and complies with applicable laws and regulations. Sensitive or protected information, and attributes or audience memberships that proxy for it, may introduce or amplify bias in model outcomes.

The model has two phases:

* In the **offline model training** phase, a model is trained by learning and memorizing feature interactions in historical data. 
* In the **online inference** phase, candidate offers are ranked based on real-time scores generated by the model. Unlike traditional collaborative filtering techniques, with which it is hard to include features for users and offers, personalized optimization is a deep learning based recommendation method, and is able to include and learn complex and nonlinear feature interaction patterns. 

The model supports optimization of continuous variables (such as revenue and customer lifetime value) in addition to binary variables (such as clicks and conversions). Predicted values for a binary metric such as clicks will always be between 0 and 1. Predicted values for a continuous metric such as order value will always be a number greater than or equal to zero. Ranking scores are normalized to ensure consistent behavior across both metric types when used in formulas or comparisons.

### Pass context at decision time {#pass-context}

If your model uses context features, the decision request must carry the values for those features. Send them with the Web SDK or Mobile SDK, as configured in your datastream. At decision time, the model uses the context values together with the profile's attributes and audience memberships to score the eligible offers in real time. [Learn how to set up context data](../context-data.md)

## Illustrative example {#illustrative-example}

### Binary response (conversion) {#binary-response}

Consider a simplified dataset of historical interactions between users and offers. Each row records an offer that was shown, two customer signals — loyalty tier (high = 1) and whether the customer opened a recent email (yes = 1) — and whether the customer converted (yes = 1).

For Offer A, conversion is more likely when both signals agree (both high or both low). For Offer B, conversion is more likely when the email was opened, regardless of loyalty tier. Based on the learned pattern, the model can predict the better offer for each customer based on their signals.

![Binary conversion responses for Offer A and Offer B based on customer signals](../assets/perso-ranking-binary-response.png)

*Figure 1: In the highlighted mismatch row, Offer A was shown when the signals disagreed and did not convert. Based on the learned pattern, Offer B would be the better recommendation for that customer next time.*

This is the essence of the approach: learning and memorizing historical feature interactions and applying them to generate personalized predictions for each customer.

### Continuous response (revenue) {#continuous-response}

The same idea extends to continuous outcomes. Instead of predicting whether a customer converts, the model predicts a continuous value (expected revenue) for each offer and customer segment, and ranks offers by that predicted value.

![Predicted revenue for two offers across four customer segments](../assets/perso-ranking-continuous-response.png)

*Figure 2: Predicted revenue for two offers across four customer segments. For high-loyalty customers who opened the email, Offer A is expected to drive the most revenue; for low-loyalty customers who opened the email, Offer B is the stronger choice. The model selects the offer with the highest predicted value for each segment rather than applying one rule to all customers.*

## Ensemble model components {#ensemble}

Personalized optimization is delivered as an ensemble model — several complementary model arms run together, and a supervisory layer decides how much live traffic each arm receives. This design lets the system pursue two goals at once: learning which offers perform best (exploration) and serving the offers already known to perform well (exploitation).

**Balancing exploration and exploitation**

Every decisioning system faces a tradeoff between exploring under-tested offers to gather information and exploiting proven offers to maximize immediate return. Reserving too little traffic for exploration leaves high-potential offers undiscovered; reserving too much sacrifices lift on offers that are already performing. The ensemble manages this balance automatically by holding a minimum exploration floor while shifting the remaining traffic toward the better-performing personalized arms over time.

The ensemble is composed of four traffic arms:

### Uniform random (exploration arm) {#uniform-random}

The uniform random arm assigns offers to customers at random from among the eligible offers. Because it does not favor any offer, it produces unbiased data about how customers respond across the full catalog — the raw material the personalized arms learn from. It is the only arm active before the first model is trained, and afterward it continues to hold a minimum exploration floor so the system keeps learning.

* At initialization: 100% of traffic.
* After the first successful training run: a minimum of 10% of traffic, up to a maximum of 85% (depending on the number of observed impression and conversion events per offer).

### Neural network (personalized arm) {#neural-network}

The neural network is a personalized arm that predicts the best offer for a given customer based on their attributes and audience memberships. It learns complex, nonlinear interactions among offers, customer features, and context, and is well suited to capturing subtle patterns across many features.

* At initialization: 0% of traffic.
* After the first successful training run: a minimum of 5% of traffic, up to a maximum of 80%.

### Contextual bandit (personalized arm) {#contextual-bandit}

The contextual bandit is a second personalized arm that also predicts the best offer for each customer based on their attributes, audience memberships, and context, using a bandit approach that continually balances learning and performance as it serves. Running it alongside the neural network lets the ensemble draw on the strengths of two distinct personalized methods.

* At initialization: 0% of traffic.
* After the first successful training run: a minimum of 5% of traffic, up to a maximum of 80%.

### New offer booster (non-personalized arm) {#new-offer-booster}

The new offer booster is an overall-winner Thompson Sampling bandit (non-personalized) that makes optimistic assumptions about the performance of new offers — those with few recorded impression events within the model lookback period. This gives promising new offers the early exposure they need to prove themselves, addressing a known cold-start shortcoming in which the model otherwise struggled to direct enough traffic to new or high-performing but restrictively eligible offers.

* As true impression and conversion data is collected, each offer's estimated performance quickly approaches its true underlying performance, and the impact of the optimistic assumptions falls to near zero.
* When no offers are relatively new — for example, when all offers have a similar number of impressions, or all have more than 1,000 impressions — the optimistic effect is near zero and this arm behaves, in effect, as a non-personalized overall-winner model.
* At initialization: 0% of traffic.
* After the first successful training run: 5% of traffic.

### How traffic is allocated across the arms {#traffic-allocation}

At initialization, no model has trained yet, so 100% of traffic goes to the uniform random baseline — the only arm with a learned distribution to sample from. After the first successful training run, each arm receives a minimum traffic floor (5%), and the supervisory bandit allocates the remaining traffic based on observed performance. As the model trains across successive rounds, traffic converges toward the highest-performing arms with a maximum possible allocation of 80% traffic.

![Traffic allocation across the four ensemble arms over successive training rounds](../assets/perso-ranking-traffic-allocation.png)

*Figure 3: A possible traffic allocation trajectory across the four ensemble arms at initialization and across successive training rounds. At initialization, all traffic flows to the random baseline. After each training run, the supervisory Thompson Sampling bandit shifts allocation toward better-performing arms, while maintaining minimum traffic per arm. Actual allocation will vary based on observed arm performance.*

## Key model assumptions and limitations {#key}

In order to maximize the advantage of using personalized optimization, there are some key assumptions and limitations to be aware of.

* **Offers are different enough so that users will have different preferences among the offers in consideration**. If offers are too similar, a resulting model will have less impact as the responses are seemingly random.
For example, if a bank has two credit cards offers with the only difference being color, then it may not matter which card is recommended, but if each card has different terms, this provides rationale for why certain customers would choose one and provide enough difference between offers to build a more impactful model.
* **User traffic composition is stable**. If user traffic composition changes dramatically during model training and predicting, model performance could degrade. For example, suppose in model training phase, only data for users in audience A is available, but the trained model is used to generate predictions for users in audience B, then model performance could be impacted.
* **Offers performances do not change dramatically over a short period of time** as this model updates weekly and changes to performance are conveyed as the model updates. For example, a product was very popular before, but a public report identifies the product to be harmful to our health, and this product becomes unpopular extremely fast. In this scenario, the model could continue to predict this product until the model updates with changes in user behavior.

## Cold-start Problem {#cold-start}

Cold-start problems occur when there isn't enough data to make recommendations. For personalized optimization, there are five types of cold-start cases.

* **After creating a new AI model with no historical data**, offers will be randomly served for a period of time to collect the required data, which will then be used to train the first model.
* **After the first AI model is released**, a portion of total traffic is allocated for uniform random exploration while the remainder is used for model recommendations. The traffic distribution across the exploration and exploitation bandit components is tuned automatically based on factors such as the number of offers and their performance thresholds.
* **After new offers are added to the offer collection** selected in the strategy associated with the AI ranking model, those offers then become eligible candidates for exploration by both the uniform random and new offer booster model arms (within 60 minutes). During the next scheduled re-training run, the offer's estimated performance will be updated in the new offer booster model arm, and the offer will become eligible for inclusion in the personalized model arms if it met the impression and click threshold.
* **After new profiles are added to the existing audience set** associated with the selection strategy associated with the AI ranking model, they inherit personalization attributes from the audience set itself. Hence, they will start receiving personalized offers based on those attributes from the get-go, without any cold-start problem.
* **After new audience sets, profile features, and/or context features are added to the existing model**, the data associated with them starts to get collected and is used from the next scheduled re-training run.

## Re-training {#re-training}

Models will be re-trained to learn latest feature interactions and mitigate model performance degradation weekly. To monitor training status and model performance, see [AI model monitoring](ai-model-observability.md).

{{$include /help/_includes/do-not-localize/experience-decisioning/ai-augmented-ranking-personalized-optimization-model.md}}
