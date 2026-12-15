---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Experimentation in Adobe Journey Optimizer uses advanced statistical methods to calculate Confidence sequences and Confidence, which allow you to run your experiments for as long as needed and to monitor your results continuously, and to know when an experiment is conclusive.

**Intents:**

* Understand the Null Hypothesis and the Alternative Hypothesis tested when you run an experiment.
* Understand the False Positives (Type-I errors) and False Negatives (Type-II Errors) that effective experimentation takes into account.
* Understand how Adobe Journey Optimizer's methodology is designed to allow you to continuously look at your results, for any sample size.
* Interpret Confidence Sequences and any time valid Confidence in the experimentation reports.
* Know when Adobe declares an experiment to be "Conclusive" and how the best performing treatment is determined.

**Glossary:**

* **Null Hypothesis:** The hypothesis that there is no effect to the treatment.
* **Alternative Hypothesis:** The hypothesis that there is an effect to the treatment.
* **Statistical significance:** Used to assess the strength of the evidence to reject the null hypothesis. It is used to judge how likely the treatments are to be different, not how likely they are to be successful, which is why it is used in combination with Lift.
* **False Positives (Type-I errors):** An incorrect rejection of the null hypothesis, when in fact it is true. In online experiments, this means falsely concluding that the outcome metric is different between each treatment, though it was the same.
* **Threshold `\alpha`:** A threshold typically picked before the experiment is run. After the experiment has run, the `p-value` is computed, and the null hypothesis is rejected if `p < \alpha`. Choosing `\alpha` is based on the consequences of getting the wrong answer.
* **False Negatives (Type-II Errors):** Failing to reject the null hypothesis though it is false. To control this type of error, there generally need to be enough users in the experiment to guarantee a certain Power.
* **Power:** Defined as `1 - \beta`, that is one minus the probability of a type-II error.
* **Confidence Sequence:** A sequential analog of a Confidence Interval. If you repeat your experiment one hundred times and calculate an estimate of the mean metric and its associated 95% Confidence Sequence for every new user that enters the experiment, a 95% Confidence Sequence includes the true value of the metric in 95 out of the 100 experiments. Confidence Sequences allow you to continuously monitor experiments, without increasing False Positive error rates, and shift the focus to accurate estimation of the difference in means between treatments rather than whether or not to reject a null hypothesis. Their theoretical foundations come from the study of sequences of random variables known as martingales.
* **Any time valid Confidence:** It relates to Confidence Sequences in a similar manner to the relationship between `p-values`, or Confidence, and Confidence Intervals. Adobe provides both the Confidence Sequences and any time valid Confidence in its reports, and the any time valid Confidence is safe to interpret at any time.
* **Bonferroni correction:** Used when there are more than two treatments to correct for multiple comparison problems; it controls the family-wise error rate.

**Guardrails:**

* Adobe declares an experiment to be "Conclusive" when the anytime valid confidence crosses a threshold of 95% for at least one of the treatments.
* Only treatments that have a confidence greater than 95%, along with the baseline, are considered when determining the best performing treatment.
* Because confidence sequences are "any time valid", they are more conservative than a fixed horizon methodology used at the same sample size: the confidence sequence's bounds are generally wider than a confidence interval calculation, and the any time valid confidence is smaller than a fixed horizon confidence calculation.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO
* Canonical name: Any time valid confidence sequences — variants: Any Time Valid Confidence Sequences, anytime valid confidence sequences
* Canonical name: Any time valid Confidence — variants: Any Time Valid Confidence, anytime valid confidence
* Canonical name: False Positives — variants: Type-I errors
* Canonical name: False Negatives — variants: Type-II Errors, type-II error
* Do not confuse: "Confidence Sequence" ≠ "Confidence Interval". A 95% Confidence Interval could only be calculated once per experiment to give the same 95% coverage guarantee, and with confidence intervals you can only interpret the experiment once you have reached the predetermined sample size. With confidence sequences, you can look at and interpret data in your experiments any time you want.

**FAQ:**

* **Do I need to fix my sample size ahead of time?** Most statistical inferencing techniques require it, but Adobe Journey Optimizer's methodology is designed to allow you to continuously look at your results, for any sample size.
* **Can I stop or continue an experiment at any time?** With confidence sequences, you can look at and interpret data in your experiments any time you want, and safely stop, or continue experiments.
* **When is an experiment declared "Conclusive"?** Every time you view the experimentation report, Adobe analyzes the data accumulated in the experiment up to this point and declares it "Conclusive" when the anytime valid confidence crosses a threshold of 95% for at least one of the treatments.
* **How is the best performing treatment shown in the report?** When the experiment is declared "Conclusive", the treatment performing the best, based on the conversion rate or profile-normalized metric value, is highlighted at the top of the report screen and indicated with a star in the tabular report.
* **What happens when several treatments have a confidence greater than 95% and their confidence intervals overlap?** When there are more than two treatments, multiple treatments can have a confidence greater than 95% with overlapping confidence intervals. In this case, Adobe Journey Optimizer declares the one with the highest conversion rate (or profile-normalized metric value) to be the best performer.
* **Does statistical significance tell me how likely a treatment is to be successful?** No. Statistical significance is used to judge how likely the treatments are to be different, not how likely they are to be successful, which is why it is used in combination with Lift.

**Examples:**

* Choosing the threshold `\alpha`: in a clinical trial where someone's life could be affected, you might decide to have an `\alpha = 0.005`.
* A commonly used threshold in online experimentation is `\alpha = 0.05`, which means that in the long run, 5 out of every 100 experiments are expected to be false positives.

**Personas:**

* **marketer:** Can look at and interpret data in experiments any time, and safely stop, or continue experiments, with confidence sequences. When the experiment is declared Conclusive, can see the treatment which is performing the best highlighted at the top of the report screen. Can see that treatment indicated with a star in the tabular report. The page states that Adobe declares an experiment to be "Conclusive" when the anytime valid confidence crosses a threshold of 95% for at least one of the treatments. Where: "Declaring an experiment to be conclusive".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** View the experimentation report.
* **Success check:** Adobe declares the experiment to be "Conclusive", and the treatment which is performing the best is highlighted at the top of the report screen.

+++

<!-- ai-section-version: 1 | source-hash: 8174d38f -->
