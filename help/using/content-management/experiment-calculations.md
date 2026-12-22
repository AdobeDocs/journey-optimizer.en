---
solution: Journey Optimizer
product: journey optimizer
title: Statistical Calculations used by Adobe Journey Optimizer Experimentation
description: Learn more about statistical calculations used when running experiments
feature: Experimentation
topic: Content Management
role: User
level: Experienced
keywords: content, experiment, statistical, calculation
exl-id: 60a1a488-a119-475b-8f80-3c6f43c80ec9
TQID: 'https://experienceleague.adobe.com/FK4Ze6jAsBbzBDRxCSLVnbfeoErPniPPUAfSLYVECOI'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
  - id: 31bc9329-ef7e-5c6b-a292-c7386a476887
    internal-label: Experimentation
subfeature_v2:
  - id: fb9a80eb-bebc-492f-a0e9-584595621ebb
    internal-label: Publish
  - id: f29a52db-c90c-4345-902e-b586d1406d8d
    internal-label: Content experiment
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
# Understand statistical calculations {#experiment-calculations}

>[!BEGINSHADEBOX]

**On this page:** Understand the statistical methodology behind experiments in Adobe Journey Optimizer, including anytime valid confidence sequences and confidence that let you continuously monitor results and determine when an experiment is conclusive.

>[!ENDSHADEBOX]

This article describes the statistical calculations used when you run Experiments in Adobe Journey Optimizer. 

Experimentation uses [advanced statistical methods](../content-management/assets/confidence_sequence_technical_details.pdf) to calculate **Confidence sequences** and **Confidence**, which allow you to run your experiments for as long as needed, and to monitor your results continuously.

This article describes how Experimentation works, and provides an intuitive introduction to Adobe's **Any Time Valid Confidence Sequences**. 

For expert users, the technical details and references are detailed on [this page](../content-management/assets/confidence_sequence_technical_details.pdf).

## Statistical testing and controlling errors {#statistical-testing}

When you run an experiment you are trying to determine if there is a difference between two populations and the likelihood that difference is due to chance. 

Generally there are two hypotheses:

* the **Null Hypothesis** meaning that there is no effect to the treatment.
* the **Alternative Hypothesis** meaning there is an effect to the treatment. 

In statistical significance, the goal is to try assessing the strength of the evidence to reject the null hypothesis. One important point to note is that statistical significance is used to judge how likely the treatments are to be different, not how likely they are to be successful. This is why statistical significance is used in combination with **Lift**. 

Effective experimentation requires taking into account different types of errors that could cause incorrect inferences.

![Table of error types in hypothesis testing, by decision and reality](assets/technote_1.png)

The table above illustrates the different types of errors:

* **False Positives (Type-I errors)**: are an incorrect rejection of the null hypothesis, when in fact it is true. In the context of online Experiments, this means that we falsely conclude that the outcome metric is different between each treatment, though it was the same.
<br>Before we run the experiment, we typically pick a threshold `\alpha`. After the experiment has run, the `p-value` is computed, and we reject the `null if p < \alpha`. Choosing an `\alpha` is based on the consequences of getting the wrong answer for example in a clinical trial where someone's life could be affected you might decide to have an `\alpha = 0.005`. A commonly used threshold in online experimentation is `\alpha = 0.05`, which means that in the long run, we expect 5 out of every 100 experiments to be false positives.

* **False Negatives (Type-II Errors)**: means that we fail to reject the null hypothesis though it is false. For Experimentations, this means that we do not reject the null hypothesis, when in fact it is different. To control this type of error, we generally need to have enough users in our experiment to guarantee a certain Power, defined as `1 - \beta` (i.e. one minus the probability of a type-II error).

Most statistical inferencing techniques will require you to fix your sample size ahead of time, based on the effect size you wish to determine, as well as your error tolerance (`\alpha` and `\beta`) ahead of time. However Adobe Journey Optimizer's methodology is designed to allow you to continuously look at your results, for any sample size.

## Adobe's statistical methodology: any time valid confidence sequences

A **Confidence Sequence** is a sequential analog of a **Confidence Interval**, e.g. if you repeat your experiments one hundred times, and calculate an estimate of the mean metric and its associated 95%-Confidence Sequence for every new user that enters the experiment. A 95% Confidence Sequence will include the true value of the metric in 95 out of the 100 experiments that you ran. A 95% Confidence Interval could only be calculated once per experiment in order to give the same 95% coverage guarantee; not with every single new user. Confidence Sequences therefore allow you to continuously monitor experiments, without increasing False Positive error rates.

The difference between confidence sequences and confidence intervals for a single experiment is shown in the animation below:

![Chart comparing confidence interval and confidence sequence as visitors increase](assets/technote_2.gif)

**Confidence sequences** shift the focus of Experimentations to estimation rather than hypothesis testing i.e., focusing on accurate estimation of the difference in means between treatments, rather than whether or not to reject a null hypothesis based on a threshold of statistical significance.

However, in a similar manner to the relationship between `p-values`, or **Confidence**, and **Confidence Intervals**, there is also a relationship between **Confidence Sequences** and any time valid `p-values`, or any time valid Confidence. Given the familiarity of quantities like the Confidence, Adobe provides both the **Confidence Sequences** and any time valid Confidence in its reports.

The theoretical foundations of **Confidence Sequences** come from the study of sequences of random variables known as martingales. Some main results are included for expert readers below, but the takeaways of practitioners are clear:

>[!NOTE]
>
>Confidence sequences can be interpreted as safe sequential analogs of confidence intervals. With confidence intervals you can only interpret the experiment once you have reached the predetermined sample size. However, with confidence sequences you can look at and interpret data in your Experiments any time you want, and safely stop, or continue experiments. The corresponding Any Time Valid Confidence, or `p-value`, is also safe to interpret at any time.

It is important to note that since confidence sequences are "any time valid", they will be more conservative than a fixed horizon methodology used at the same sample size. The confidence sequence's bounds are generally wider than a confidence interval calculation, while the any time valid confidence will be smaller than a fixed horizon confidence calculation. The benefit of this conservatism is that you can safely interpret your results at all times.

## Declaring an experiment to be conclusive

![Experiment results table marked Conclusive in the Experimentation report](assets/experimentation_report_2.png)

Every time you view the experimentation report, Adobe analyzes the data that has accumulated in the experiment up to this point and will declare an experiment to be "Conclusive" when the anytime valid confidence crosses a threshold of 95% for at least one of the treatments.

At this point, the treatment which is performing the best (based on the conversion rate, or profile-normalized metric value) will be highlighted at the top of the report screen, and indicated with a star in the tabular report. Only treatments that have a confidence greater than 95%, along with the baseline are considered in this determination.

When there are more than two treatments, the Bonferroni correction link is used to correct for multiple comparison problems, and controls the family-wise error rate. In this scenario, it is also possible that there are multiple treatments whose confidence is greater than 95%, and whose confidence intervals overlap. In this case, Adobe Journey Optimizer will declare the one with the highest conversion rate (or profile-normalized metric value) to be the best performer.

{{$include /help/_includes/do-not-localize/content-management/ai-augmented-experiment-calculations.md}}
