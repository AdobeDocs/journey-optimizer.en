---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Shows how to monitor the health, training status, and performance of your personalized optimization AI models in Journey Optimizer, so you can confirm they are improving your business outcomes and troubleshoot when they are not.

**Intents:**

* Check the training status of your personalized optimization models in the AI model list, to quickly identify models that need further investigation or troubleshooting.
* Open the model status report of a personalized optimization AI model to view the currently deployed model, the last training job, the properties, the model performance and the model traffic allocation over time.
* Find out, in the Model performance section, whether a personalized optimization AI model is actually improving your marketing outcome.
* View the error details of a personalized optimization AI model whose last training job failed.
* Interpret the reported Conversions and Conversion rate values when the optimization metric is continuous, the Lift significance, and the model Gini index.

**Glossary:**

* **AI model inventory** *(product-specific)*: what you open with Decisioning > Strategy setup > AI models; there you can view all your available AI models and their status.
* **Live** *(product-specific)*: describes an AI model that is set to live. Once a model is set to live, it enters an ongoing lifecycle: data is collected and the model is retrained periodically to optimize offers' ranking.
* **Last trained** *(product-specific)*: column of the AI model list that shows when the last training job ran, for each Live AI model of the personalized optimization type.
* **Training result** *(product-specific)*: column of the AI model list that shows whether each model has successfully trained or not, for each Live AI model of the personalized optimization type.
* **Model status report** *(product-specific)*: what you view after you click into a personalized optimization AI model from the list, with the elements Currently deployed model, Last training job, Properties, Model performance, and Model traffic allocation over time.
* **Currently deployed model** *(product-specific)*: section that shows the currently deployed model, when it was deployed, what date range of data it uses, how many decision items (offers) are included and personalized, and the current traffic allocation across submodels.
* **Last training job** *(product-specific)*: section that shows the status of the last training job, when it ran, and any error messages.
* **Properties** *(product-specific)*: section that shows the model's properties, such as the dataset used, the optimization metric, and the audiences used to train the personalized optimization model. Edit properties redirects you to the create AI model screen to modify these elements.
* **Model performance** *(product-specific)*: section that shows the performance of each arm of the model over time, such as the traffic allocation and the conversion rate for each submodel. You can toggle between the last 7 days and the last 30 days. The lift and statistical significance are the key indicators of whether the model is actually improving your marketing outcome.
* **Model traffic allocation over time** *(product-specific)*: section that shows how your model has evolved over time. When a model is first deployed, 100% of traffic is random because no offer data has been collected yet. After the first retrain, traffic usually shifts toward the personalized arms.
* **Lift significance**: the statistical significance of the reported lift versus random exploration. The significance is calculated using a Chi-squared test of proportion differences, which provides an identical result to the significance calculation of a Z-test for two population proportions.
* **Gini index**: an offline measure of the predictive power of a model. It ranges from 0 (no predictive power) to 1 (perfectly predicts the conversion or metric value for every offer for every customer). There is no universal "good" Gini index value, as different decisioning use cases result in different user behavior and therefore different model results. Within the same use case, higher Gini index values indicate a higher quality model.

**Applicability:**

* Applies: personalized optimization models. AI model monitoring is currently supported for personalized optimization models only.
* Does not apply: other ranking model types, which do not yet expose the model status report.

**Terminology:**

* Canonical name: AI model monitoring — variants: AI model status monitoring
* Acronyms: ROC = receiver-operating characteristic; AUC = area under the curve; ROC AUC (or simply AUC for short) = the area under the curve of the ROC curve; Lorenz AUC = the area under the Lorenz curve
* Synonyms: "AI model inventory" = "AI model list"; "decision items" = "offers"; "arm" = "submodel"; "Gini index" = "model Gini index" = "Gini coefficient"
* Do not confuse: "AI model monitoring" ≠ "campaign or journey reporting" — the page states that a single AI model can be used across multiple campaigns or multiple journeys, and that campaign or journey reports do not show which model was used for a given delivery.
* Do not confuse: "Gini index" ≠ "Lift" and "Lift significance" — the page describes lift and lift significance as online measures of model quality.

**FAQ:**

* **Which AI models can I monitor?** AI model monitoring is currently supported for personalized optimization models only. Other ranking model types do not yet expose the model status report.
* **Why did my model's training job fail?** Training jobs often fail when the dataset selected for the model has no or very few feedback (conversion) events. The Last training job section shows the error details.
* **Why did the training job fail although the dataset meets the minimum event counts?** Too few of its events can be matched to decisions that the model ranked. Only the display and success events from those decisions count toward the minimums, so the number of usable events can be lower than the number of events in the dataset.
* **How does AI model monitoring relate to campaign and journey reports?** AI model monitoring differs from campaign or journey reporting. Use the AI model status monitoring to understand and monitor the model itself; use campaign reports and journey reports for delivery-level metrics.
* **How do I interpret the reported Conversions and Conversion rate values when my optimization metric is a continuous metric like revenue or order value?** With a continuous metric, the model attempts to predict the estimated value associated with presentation of a given offer (not the probability of conversion). The reported "Conversions" value is the total revenue (or order value) associated with the recorded offer displays for each model arm. The reported "Conversion rate" is the Conversions value divided by the Displays value and may exceed 100% in the case of continuous metric.
* **How is the Gini index computed?** The Gini index for each model arm is computed differently depending on whether the optimization metric is binary or continuous:
    * Binary optimization metric (for example clicks, orders): computed based on the area under the curve (AUC) of the receiver-operating characteristic (ROC) curve, normally referred to as ROC AUC or simply AUC for short. ROC AUC ranges from 0.5 (random model with zero predictive power) to 1.0 (perfect predictive power). Gini = 2 x (ROC AUC) - 1.
    * Continuous optimization metric (for example revenue, order value): computed based on the area under the Lorenz curve associated to the model's cumulative predicted positives vs. the cumulative true positives in the population. The area under the Lorenz curve ranges from 0.0 (perfect predictive power) to 0.5 (random model with zero predictive power). Gini = 1 - 2 x (Lorenz AUC).
* **Which is a better measure of model quality: Gini index or Lift / Lift significance?** Typically, online measures of model quality, such as lift and lift significance, are considered the "gold standard" method for measuring model quality. Gini indices are reported to provide an additional data point for customer data science teams evaluating decisioning models.

**Troubleshooting:**

* The last training job of a personalized optimization AI model failed (in the page's example, no model is deployed because the last training job failed).
    * Cause documented: a training job usually fails when there are no feedback events in the dataset that you selected for this model.
    * Cause documented: a training job can also fail when the dataset meets the minimum event counts but too few of its events can be matched to decisions that the model ranked.
    * Resolution documented: you need to populate the dataset or select a new dataset with appropriate conversion events. The dataset selected is shown in the model's Properties, where Edit properties lets you select another dataset.
    * Documented context: when no model is deployed, decision requests are served using uniform random traffic allocation.

**Examples:**

* Currently deployed model section: a model trained on five decision items has enough traffic to develop personalized predictions for three of the decision items, and the remaining two decision items are served at random. The model currently allocates 40% of traffic to the personalized neural network, 40% to the contextual bandit and 20% to random exploration.
* Model performance section: over the last 30 days, the personalized submodels deliver more than a 60% uplift in conversion rate, and this uplift is statistically significant, which means that this AI model is driving an impact for your business.

**Related pages:**

* For personalized optimization models, the only model type for which AI model monitoring is currently supported: [Personalized optimization model](/help/using/experience-decisioning/ranking/personalized-optimization-model.md)
* To modify the properties of a model (Edit properties redirects you to the create AI model screen), or to select another dataset after a failed training job: [Create AI models](/help/using/experience-decisioning/ranking/create-ai-models.md)
* For delivery-level metrics: [campaign reports](/help/using/reports/campaign-global-report-cja.md)
* For delivery-level metrics: [journey reports](/help/using/reports/journey-global-report-cja.md)
* Listed under Related documentation: [About AI models](/help/using/experience-decisioning/ranking/ai-models.md)
* Listed under Related documentation: [Create a dataset to collect events](/help/using/experience-decisioning/data-collection/create-dataset.md)

**Personas:**

* **marketer:** Can check the training status of each Live personalized optimization model in the AI model list, using the Last trained and Training result columns. Can open a personalized optimization model to view its status report and toggle Model performance between the last 7 days and the last 30 days. Can check lift and statistical significance in Model performance, the key indicators of whether the model is actually improving your marketing outcome. Can review the error details in the Last training job section and check the selected dataset in Properties when the last training job failed. The page states that monitoring is currently supported for personalized optimization models only. Where: "Monitor your AI models".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Go to Decisioning > Strategy setup > AI models to open the AI model inventory.
* **Success check:** For each Live AI model of the personalized optimization type, the AI model list shows when the last training job ran (Last trained). It also shows whether each model has successfully trained or not (Training result).
* **Previous:** For personalized optimization models, the only model type for which monitoring is currently supported: [Personalized optimization model](/help/using/experience-decisioning/ranking/personalized-optimization-model.md)
* **Next:** To modify the properties of a model, or to select another dataset when the last training job failed: [Create AI models](/help/using/experience-decisioning/ranking/create-ai-models.md)

+++

<!-- ai-section-version: 1 | source-hash: f6a721fa -->
