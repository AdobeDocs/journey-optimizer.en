---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how content experiments in Adobe Journey Optimizer use randomized trials to test message variations, how results are calculated, and how to interpret Experiment reports.

**Intents:**

* Understand how content experiments use randomized trials to optimize content for the actions in your Campaigns.
* Understand how users are randomly assigned to treatments, how assignment records are logged, and how response events are associated with treatments for direct and indirect metrics.
* Interpret Experiment reports using normalized metrics, confidence intervals, Lift over Baseline, Confidence and statistical significance.
* Apply the tips for running Experiments, from isolating the variables you test to forming new hypotheses.
* After running an Experiment, deploy winning ideas, run follow-up tests, or do deeper dive analyses on how treatments behaved for different audiences or with different metrics.

**Glossary:**

* **Content experiment** *(product-specific)*: A set of randomized trials that allows you to optimize content for the actions in your Campaigns: some randomly selected users are exposed to a given variation of a message and another randomly selected set of users to another treatment. After sending the message, you can measure the outcome metrics you are interested in, for example opens of emails or clicks.
* **Random assignment**: Content experimentation in Adobe Journey Optimizer uses a pseudo-random hash of the visitor identity to assign users in your target audience to one of the treatments that you have defined. The MurmurHash3 32-bit algorithm hashes the user identity string into one of 10,000 buckets. When a visitor enters a campaign multiple times, the visitor deterministically receives the same treatment.
* **Assignment record** *(product-specific)*: A record logged to the appropriate system dataset at the time of assignment (when the message is sent in outbound channels, or when the user enters the campaign in inbound channels). It records which treatment the user was assigned to, along with experiment and campaign identifiers.
* **Direct metrics**: Objective metrics where the user directly reacts to the treatment, for example opening an email or clicking on a link. For direct objective metrics where Adobe Journey Optimizer tracks your messages, the response events of end users are automatically tagged with the campaign and treatment identifiers.
* **Indirect or "bottom of funnel" metrics**: Objective metrics that happen after the user has been exposed to the treatment, such as purchases. For these objectives, the response events of end users are not tagged with campaign and treatment identifiers.
* **Normalized metric**: A metric that accounts for any differences in the number of profiles exposed to each treatment. For non-unique metrics, for example Opens, it is shown as a Count per Profile. For continuous metrics like Price Total, it is shown as a Total per Profile.
* **Confidence interval**: A range of conversion rates that are compatible with the observed data. Wider confidence intervals imply more uncertainty; as more profiles get added to the experiment, the intervals become smaller, representing a more precise estimate. If the confidence intervals for two treatments are barely overlapping, the two treatments have different conversion rates; if there is a lot of overlap, it is more likely that the two treatments have the same conversion rate.
* **Lift over Baseline** *(product-specific)*: Shown in the Experiment report summary, a measure of the percentage improvement in conversion rate of a given treatment over the baseline: the difference in performance between a given treatment and the baseline, divided by the performance of the baseline, expressed as a percentage.
* **Confidence**: The probability (expressed as a percentage) that a smaller difference in conversion rates between a given treatment and the baseline would have been observed if in reality there is no difference in the true underlying conversion rates. In terms of p-values, the confidence displayed is 1 - p-value. A higher confidence indicates less evidence for the assumption that baseline and non-baseline treatments have equal performance. Adobe uses "Anytime Valid" Confidence and "Anytime Valid" p-values that are consistent with the Confidence Sequences.
* **Statistical significance**: A result is deemed statistically significant if it was very unlikely to have been observed given a null hypothesis that a given treatment and the baseline have identical true underlying conversion rates/performance.
* **Conclusive**: Adobe declares an Experiment to be conclusive when the Confidence is above 95%.

**Guardrails:**

* As part of configuring every campaign with a content experiment, you must choose an identity namespace from which the userId is selected for the randomization algorithm. This is independent of the execution addresses.
* For indirect or "bottom of funnel" objectives, Adobe associates the treatment with the bottom of funnel conversion event if the user identity is the same at assignment and conversion event time, and the conversion happens within seven days of the treatment assignment.
* For Action campaigns, creating a new version can create a separate copy of the experiment. Treatment assignments, including test and control group membership, may be re-segmented across versions, so results may not be continuous.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO
* Canonical name: Content experiment — variants: Content Experiment, content experimentation
* Canonical name: 95% Anytime Valid Confidence Intervals — variants: Confidence Sequences
* Canonical name: Indirect metrics — variants: "bottom of funnel" metrics

**FAQ:**

* **How does Adobe Journey Optimizer assign users to treatments?** It uses a pseudo-random hash of the visitor identity. A visitor who enters a campaign multiple times deterministically receives the same treatment.
* **When is a bottom of funnel conversion event associated with a treatment?** When the user identity is the same at assignment and conversion event time, and the conversion happens within seven days of the treatment assignment.
* **Can the results be viewed at any time during the experiment?** Yes. Adobe uses 95% Anytime Valid Confidence Intervals, or Confidence Sequences, which means the results can be safely viewed at any time during the experiment.
* **When does Adobe declare an Experiment to be conclusive?** When the Confidence is above 95%.
* **What can you do when the results of your experiments are inconclusive?** Results may be inconclusive either because there were not enough profiles included to detect any difference in treatments, or because the treatments you defined were not sufficiently different. If the hypothesis you were testing is still relevant, running a follow-up test on a larger or different audience, or modifying your treatments so that there are clearer differences, may be the best follow up action.
* **How can you deploy a winning idea?** With an unambiguous result, you can push the best performing treatment to all your customers, or create new campaigns where the structure of the best performing treatment is replicated. In a dynamic environment, what works well at one time may not work well later on.

**Examples:**

* Test ideas for Content Experiments in Adobe Journey Optimizer: Subject line (what could be the impact of a change in the tone or in the degree of personalization of a subject line) and Message content (whether changing the visual layout of an email results in more clicks on the email).
* Random assignment in a content experiment with 50% of traffic assigned to each treatment: users falling in buckets 1 to 5,000 receive the first treatment, while users in buckets 5,001 to 10,000 receive the second treatment. Since pseudo-random hashing is used, the visitor splits you observe may not be exactly 50-50; nevertheless, the split is statistically equivalent to your target split percentage.
* Normalized metric: with the experiment objective set to Unique Opens, a treatment shown to 10,000 Profiles with 200 Unique Opens recorded represents a Conversion Rate of 2%.
* Uncertainty: if Treatment A has a Conversion Rate of 3% while Treatment B has an observed Conversion Rate of 2%, the uncertainty in these observed conversion rates must first be quantified to know whether Treatment A is a better performer than Treatment B.

**Best practices:**

* Isolate the variables you are trying to test: formulate a hypothesis and restrict it to as few changes as possible to determine what made an impact to your delivery. For example, a good hypothesis can be whether personalization in email subject lines drives better open rates; also adding a change in the message content or in images can result in a confusing conclusion.
* Ensure you are using the right metric: determine the metric you would like to target, and whether the changes you are making can have some direct impact on this metric. For example, changing content of the message body is unlikely to affect email open rates.
* Run your test on the right audience size, or for long enough: if you run your tests for longer, you can detect smaller differences in the goal metric between treatments; if the baseline value of your goal metric is small, you need larger sample sizes. The number of users that must be included in your experiment depends on the effect size you wish to detect, the variance or spread of your goal metric, and your tolerance for false positive and false negative errors. In classical Experiments, you can use a sample size calculator to determine how long you must run your test.
* Understand statistical uncertainty: the observed conversion rates are consistent with a range of underlying true conversion rates, meaning that you must wait until those estimates are precise enough before attempting to draw a conclusion.
* When doing deeper dive analyses on how treatments behaved for different audiences or with different metrics, note that more analyses mean a higher chance of detecting a spurious effect, or false positive.
* Form new hypotheses, and test continuously: follow up experiments by formulating new hypotheses, and by running new tests with different changes, on different audiences, and by examining the impact on the different metrics.
* When you compare the performance of two treatments, you should always compare the normalized metrics.
* You should primarily focus on the Confidence interval for the performance of each treatment.
* A full description of results should consider all available evidence (for example sample sizes, conversion rates and confidence intervals), and not just the declaration of conclusive or not. Even when a result is not yet conclusive, there can still be compelling evidence for one treatment being different from another.

**Related pages:**

* For an end-to-end use case that uses content experiments to compare decisions with the code-based experience channel: [Decisioning use case](/help/using/experience-decisioning/experience-decisioning-uc.md)
* For execution addresses: [execution addresses](/help/using/configuration/primary-email-addresses.md)
* For how modifying an Action campaign creates a new version: [modifying an Action campaign creates a new version](/help/using/campaigns/manage-campaigns.md)
* For tracking: [Track your messages](/help/using/email/message-tracking.md)
* To understand statistical calculations and the statistical methods used in experimentation analysis: [Experiment calculations](/help/using/content-management/experiment-calculations.md)
* To design and configure A/B tests to optimize your message performance: [Create content experiments](/help/using/content-management/content-experiment.md)
* To compare different experimentation approaches and when to use each method: [Multi-armed bandit vs A/B testing](/help/using/content-management/mab-vs-ab.md)
* To speed up experimentation with AI-powered optimization: [Experiment accelerator](/help/using/content-management/experiment-accelerator-gs.md)
* To interpret experiment results and statistical significance: [Experiment report calculations](/help/using/content-management/experiment-report-calculations.md)

**Personas:**

* **marketer:** Can use content experiments to optimize content for the actions in Campaigns, testing ideas such as a subject line or message content. Can interpret the Experiment reports and the various statistical quantities that are presented. Can deploy winning ideas, run follow-up tests or do deeper dive analyses after running an Experiment. The page states that Adobe declares an Experiment to be conclusive when the Confidence is above 95%. Where: "Interpret the results of your Experiments".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Formulate a hypothesis that you intend to test, and restrict this hypothesis to as few changes as possible.
* **Success check:** Adobe declares the Experiment to be conclusive when the Confidence is above 95%.

+++

<!-- ai-section-version: 1 | source-hash: 6c6251fb -->
