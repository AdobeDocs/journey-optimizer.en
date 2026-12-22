---
title: Statistical calculations used in the Experimentation report
description: Learn more about statistical calculations used when running experiment reports
feature: A/B Testing, Experimentation
role: User
level: Experienced
exl-id: 67ba8861-be6f-42ae-b9b8-96168d0dd15c
TQID: 'https://experienceleague.adobe.com/fvhdR1yMUsQ9H6N2V1-q-nEWXhuKkzcfRgeEKH-vsbk'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: fe338112-e2ce-4876-8989-fc4d497613f1
    internal-label: Email
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
  - id: 31bc9329-ef7e-5c6b-a292-c7386a476887
    internal-label: Experimentation
subfeature_v2:
  - id: f29a52db-c90c-4345-902e-b586d1406d8d
    internal-label: Content experiment
  - id: d612add9-edf9-5172-b87c-40cd25017ce7
    internal-label: A/B Testing
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: bcc5edb5-84c3-4940-9f84-ed88b6c16274
    internal-label: Experimentation
---
# Understand statistical calculations in Experimentation report {#experiment-report-calculations}

>[!BEGINSHADEBOX]

**On this page:** Explore the detailed statistical calculations used in the Experimentation report for campaigns in Adobe Journey Optimizer, including conversion rate, lift, anytime valid confidence sequences, and how the best performing arm is determined.

>[!ENDSHADEBOX]

This page documents the detailed statistical calculations used in the Experimentation report for Campaigns in Adobe Journey Optimizer. 

Note that this page is intended for technical users.

## Conversion Rate

The conversion rate or **mean**, μ<sub>ν</sub> for each treatment `ν` in an Experiment is defined as a ratio of the sum of the metric to the number of profiles assigned to that metric, N<sub>ν</sub>:

![Formula for the conversion rate as the mean of the metric across profiles](assets/statistical_1.png){width="125" align="center"}

Here, Y<sub>iν</sub> is the value of the objective metric for each profile `i`, that has been assigned to a given variant *ν*. When the objective metric is a "unique" metric, i.e., it is a count of the number of profiles doing a particular action, this is displayed as a conversion rate, and formatted as a percentage. When the metric is a "count" or "total value" metric (e.g. email opens, revenue respectively), the mean estimate for the metric is displayed as a "Count per Profile", or "Value per Profile". 

Wherever needed, the sample standard deviation is used with the expression:

![Formula for the sample standard deviation of the metric for a treatment](assets/statistical_2.png){width="225" align="center"}

## Lift {#lift}

The lift between a variant  *ν*, and the control variant  *ν<sub>0</sub>* is the relative "delta" in conversion rates, defined as the calculation below where the individual conversion rates are as defined above. This is displayed as a percentage. 

![Formula for the lift of a variant relative to the control variant](assets/statistical_3.png){width="125" align="center"}

</br>

## Anytime valid confidence intervals for individual treatments

The Journey Experimentation panel displays "anytime valid" confidence intervals (confidence sequences) for individual treatments in an experiment. 

The confidence sequence for an individual variant `ν` is central to the statistical methodology used by Adobe. You can find its definition on [this page](https://doi.org/10.48550/arXiv.2103.06476) (reproduced from [Waudby-Smith et al.]). 

If you are interested in estimating a target parameter `ψ` such as the conversion rate of a variant in an Experiment, the dichotomy between a sequence of 'fixed-time' Confidence Intervals (CIs), and a time-uniform Confidence Sequence (CS) can be summarized as follows: 

![Formula contrasting a fixed-time confidence interval and a confidence sequence](assets/statistical_4.png){width="500" align="center"}

For a regular Confidence Interval, the probabilistic guarantee that the target parameter lies within the range of values Ċ<sub>n</sub> is valid only at a single fixed value of `n` (where `n` is the number of samples). Conversely for a Confidence Sequence, we are guaranteed that at all times/ all values of the sample size `t`, the "true" value of the parameter of interest lies within the bounds.

This has a few deep implications which are very important for online testing:

* The CS can be optionally updated whenever new data becomes available.
* Experiments can be continuously monitored, adaptively stopped, or continued.
* The type-I error is controlled at all stopping times, including data-dependent times.

Adobe uses Asymptotic Confidence Sequences, which for an individual variant with mean estimate `μ` has the form:

![Formula for the asymptotic confidence sequence of an individual variant](assets/statistical_5.png){width="300" align="center"}

Where:

* `N` is the number of units for that variant.
* `σ` is a sample estimate of the standard deviation (defined above).
* `α` is the desired level of type-I error (or miscoverage probability). This is always set to 0.05. 
* ρ<sup>2</sup> is a constant that tunes the sample size at which the CS is tightest. Adobe has chosen a universal value of ρ<sup>2</sup> = 10<sup>-2.8</sup>, which is appropriate for the types of conversion rates seen in online experiments.

## Confidence {#confidence}

The confidence used by Adobe is an "anytime valid" confidence, which is obtained by inverting the confidence sequence for the average treatment effect. 

To be precise, in a two sample *t* test for the difference in means between two variants, there is a 1:1 mapping between the *p*-value for this test, and the confidence interval for the difference in means. By analogy, an anytime valid *p*-value can be obtained by inverting the (anytime valid) confidence sequence for the average treatment effect estimator:

![Formula for the average treatment effect, the expected difference between variants](assets/statistical_6.png){width="200" align="center"}

Here, *E* is an expectation. The estimator used is an inverse propensity weighted (IPW) estimator. Consider N = N<sub>0</sub> +N<sub>1</sub> units, the variant assignments for each unit `i` labeled by A<sub>i</sub>=0,1 if the unit is assigned to variant `ν`=0,1. If the users are assigned with fixed probability (propensity) π<sub>0</sub>, (1-π<sub>0</sub>), and their outcome metric is Y<sub>i</sub>, then the IPW estimator for the average treatment effect is:

![Formula for the inverse propensity weighted estimator of the treatment effect](assets/statistical_12.png){width="400" align="center"}

Noting that *f* is the influence function, Waudby-Smith et al. showed that the Confidence Sequence for this estimator is:

![Formula for the confidence sequence of the treatment effect estimator](assets/statistical_7.png){width="500" align="center"}

Replacing the assignment probability by its empirical estimates: π<sub>0</sub> = N<sub>0</sub>/N, the variance term can be expressed in terms of individual sample mean estimates μ<sub>0,1</sub> and standard deviation estimates, σ<sub>0,1</sub> as:

![Formula for the variance term in terms of sample means and standard deviations](assets/statistical_8.png){width="500" align="center"}

Next, recall that for a regular hypothesis test with test statistic z =  (μ<sub>A</sub>-μ<sub>0</sub>/σ<sub>p</sub>) there is a correspondence between `p`-values and confidence intervals:

![Formula linking the p-value of a hypothesis test to its confidence interval](assets/statistical_9.png){width="500" align="center"}

where `Φ` is the cumulative distribution of the standard normal. For anytime valid `p`-values, given the confidence sequence for the average treatment effect defined above, we can invert this relationship:

![Formula linking the confidence sequence to the anytime valid p-value](assets/statistical_10.png){width="600" align="center"}

Finally, the **anytime valid confidence** is: 

![Formula for the anytime valid confidence, equal to 1 minus the p-value](assets/statistical_11.png){width="200" align="center"}

## Declaring an experiment to be conclusive

For an Experiment with two arms, the Journey Optimizer Experimentation panel displays a message stating that an Experiment is **conclusive** when the anytime valid confidence exceeds 95% (i.e., the anytime valid `p`-value is below 5%). 

When more than two variants are present, the Bonferonni correction is applied to control the family wise error rate. For an experiment with `K` treatments, and a single baseline (control) treatment, there are `K-1` independent hypothesis tests. The Bonferonni correction means that we reject the null hypothesis that the control and a given variant have equal means, if the anytime valid `p`-value (defined above) is below a threshold of `α/(K-1)`.

## Best performing arm

When an experiment is declared conclusive, the best performing arm is displayed. This is the arm with the best performance (highest mean or conversion rate), among the Set that includes the control, and all arms that have a `p`-value that is below the Bonferonni threshold.

{{$include /help/_includes/do-not-localize/content-management/ai-augmented-experiment-report-calculations.md}}
