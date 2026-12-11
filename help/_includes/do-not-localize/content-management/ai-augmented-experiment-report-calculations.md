---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page documents the statistical calculations used in the Experimentation report for campaigns in Adobe Journey Optimizer: conversion rate, lift, anytime valid confidence sequences, confidence, conclusiveness and the best performing arm.

**Intents:**

* Understand how the conversion rate (mean) of each treatment in an Experiment is calculated and displayed.
* Understand how the lift between a variant and the control variant is calculated.
* Understand the difference between fixed-time confidence intervals and the confidence sequences displayed for individual treatments.
* Understand how the anytime valid confidence is obtained from the confidence sequence for the average treatment effect.
* Understand when an experiment is declared conclusive, with two arms or with more than two variants.
* Understand how the best performing arm is determined.

**Glossary:**

* **Conversion rate (mean)**: for each treatment `ν` in an Experiment, the ratio of the sum of the metric to the number of profiles `N_ν`.
* **Count per Profile / Value per Profile** *(product-specific)*: how the mean estimate is displayed when the objective metric is a "count" or "total value" metric (for example email opens or revenue, respectively).
* **"Unique" metric**: an objective metric that is a count of the number of profiles doing a particular action; its mean is displayed as a conversion rate, formatted as a percentage.
* **Lift**: the relative "delta" in conversion rates between a variant `ν` and the control variant `ν0`, displayed as a percentage.
* **Confidence Interval (CI)**: a range of values for which the probabilistic guarantee that the target parameter lies within it is valid only at a single fixed value of `n`, the number of samples.
* **Confidence Sequence (CS)**: a time-uniform sequence for which the "true" value of the parameter of interest lies within the bounds at all times, for all values of the sample size `t`.
* **Asymptotic Confidence Sequences**: the confidence sequences Adobe uses for an individual variant with mean estimate `μ`.
* **Inverse propensity weighted (IPW) estimator**: the estimator used for the average treatment effect.
* **Anytime valid confidence** *(product-specific)*: the confidence used by Adobe, obtained by inverting the confidence sequence for the average treatment effect.
* **Bonferonni correction**: the correction applied when more than two variants are present, to control the family wise error rate.
* **Conclusive** *(product-specific)*: what the Journey Optimizer Experimentation panel states in a message about an Experiment when the conditions under Guardrails are met.
* **Best performing arm** *(product-specific)*: the arm displayed when an experiment is declared conclusive: the arm with the best performance (highest mean or conversion rate), among the Set that includes the control and all arms that have a `p`-value below the Bonferonni threshold.

**Guardrails:**

* `α`, the desired level of type-I error (or miscoverage probability), is always set to 0.05.
* Adobe has chosen a universal value of `ρ^2 = 10^-2.8`, a constant that tunes the sample size at which the CS is tightest.
* For an Experiment with two arms, the experiment is stated as conclusive when the anytime valid confidence exceeds 95% (the anytime valid `p`-value is below 5%).
* For an experiment with `K` treatments and a single baseline (control) treatment, there are `K-1` independent hypothesis tests; the null hypothesis that the control and a given variant have equal means is rejected if the anytime valid `p`-value is below a threshold of `α/(K-1)`.

**Terminology:**

* Canonical name: Confidence Sequence — Acronym: CS — variants: "anytime valid" confidence intervals.
* Canonical name: Confidence Interval — Acronym: CI — variants: "fixed-time" Confidence Intervals.
* Canonical name: inverse propensity weighted estimator — Acronym: IPW.
* Synonyms: "conversion rate" = "mean" (`μ_ν`; displayed as a conversion rate when the objective metric is a "unique" metric).
* Do not confuse: "anytime valid confidence" ≠ "anytime valid `p`-value": the conclusive thresholds for each are given under Guardrails.
* Do not confuse: "Confidence Interval" ≠ "Confidence Sequence": the guarantee of a CI holds only at a single fixed sample size; the guarantee of a CS holds at all sample sizes.

**FAQ:**

* **How is the mean estimate displayed for a "count" or "total value" metric?** The mean estimate for the metric is displayed as a "Count per Profile" or "Value per Profile" (for example email opens or revenue, respectively).
* **Why do confidence sequences matter for online testing?** The CS can be optionally updated whenever new data becomes available, experiments can be continuously monitored, adaptively stopped or continued, and the type-I error is controlled at all stopping times, including data-dependent times.
* **What is the type-I error level used?** `α`, the desired level of type-I error (or miscoverage probability), is always set to 0.05.
* **When is an experiment with more than two variants declared conclusive?** The Bonferonni correction is applied: the null hypothesis is rejected for a variant if its anytime valid `p`-value is below `α/(K-1)`.
* **Which arm is shown as the best performing arm?** The arm with the highest mean or conversion rate, among the control and all arms with a `p`-value below the Bonferonni threshold.

**Personas:**

* **marketer:** Can read the message of the Journey Optimizer Experimentation panel stating that an Experiment with two arms is conclusive. The page states that this message is displayed when the anytime valid confidence exceeds 95%. Where: "Declaring an experiment to be conclusive".

**Onboarding:**

* **Level:** Experienced
* **Success check:** For an Experiment with two arms, the Journey Optimizer Experimentation panel displays a message stating that the Experiment is conclusive.

+++

<!-- ai-section-version: 1 | source-hash: 8257e5f0 -->
