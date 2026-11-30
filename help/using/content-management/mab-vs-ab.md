---
title: Statistical calculations used in the Experimentation report
description: Learn more about A/B testing vs multi-armed bandit
feature: A/B Testing, Experimentation
role: User
level: Experienced
exl-id: 1f7b74d2-77c3-4113-8e6a-1e2a95117748
TQID: 'https://experienceleague.adobe.com/47tFiWTUUsGUMeWhuJVQnakAIrgz1Ax1mO-u8pf27uc'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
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
  - id: b5ce8718-c3af-4fdb-a1a9-fca32f83a87c
    internal-label: Implementation
  - id: bcc5edb5-84c3-4940-9f84-ed88b6c16274
    internal-label: Experimentation
  - id: cdd65e7e-8839-44a2-bc21-0e03623b5dd1
    internal-label: Optimization
  - id: d3cdead0-685a-4489-9250-4bb709942f66
    internal-label: Data collection
  - id: e1e0219c-f879-479f-8427-888ed2a6e9c2
    internal-label: Insights
---
# A/B vs Multi-armed bandit experiments {#mab-vs-ab}

>[!BEGINSHADEBOX]

**On this page:** Compare A/B and multi-armed bandit experiments in Adobe Journey Optimizer, including their strengths, limitations, and the scenarios where each traffic allocation method works best.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_ab_test_mab"
>title="Experiment type"
>abstract="Experiment type determines how traffic is allocated between treatments during your test. Choose the method that best aligns with your goals:</br><b>A/B Experiment</b>: Splits traffic as you define between treatments and measures performance until results are statistically significant. Best for learning which treatment performs better in a controlled comparison.</br><b>Multi-armed Bandit</b>: Shifts traffic toward higher-performing treatments as data is collected, balancing speed and optimization. Useful when you want to maximize conversions during the experiment.</br><b>Bring your own Multi-armed Bandit</b>: Use your own algorithm to decide traffic allocation, giving you flexibility if you have a custom model or strategy."

This page provides a detailed comparison of **A/B** and **Multi-Armed Bandit** experiments, explaining their respective strengths, limitations, and the scenarios in which each approach is most effective. 


## A/B {#ab-test}

A traditional A/B experiment involves splitting traffic equally across treatments and maintaining this allocation until the experiment concludes. Once statistical significance is reached, the winning treatment is identified and subsequently scaled.

### Advantages

The key strengths of a traditional A/B experiment are:

* **Statistical Rigor**

    The fixed design provides well-defined error rates and confidence intervals.

    Hypothesis testing frameworks, e.g. 95% confidence, are easier to apply and interpret.

    Properly powered experiments reduce the likelihood of false positives.

* **Simplicity**

    The methodology is straightforward to design and execute.

    Results can be communicated clearly to non-technical stakeholders.

* **Comprehensive Data Collection**

    Each treatment receives adequate exposure, enabling analysis not only of the winning variant but also of underperforming alternatives.

    This additional information can inform long-term strategic decisions.

* **Bias Control**

    Fixed allocation reduces susceptibility to biases such as the "winner's curse" or regression to the mean.

### Limitations

The main limitations of a traditional A/B experiment are:

* **Opportunity Cost**

    A substantial proportion of traffic is directed toward inferior treatments, potentially reducing conversions or revenue during the test.

    The winning treatment cannot be implemented until the experiment concludes.

* **Fixed Duration Requirement**

    Tests must generally run for their pre-specified horizon, even if external conditions, e.g. seasonality, market shifts, change mid-way.

    Adaptation during the experiment is limited.

## Multi-armed bandit {#mab-experiment}

Multi-armed bandit algorithms use adaptive allocation: as evidence accumulates, more traffic is directed toward better-performing treatments. The objective is to maximize cumulative reward during the experiment rather than focus solely on the final result.

### Advantages

The key strengths of Multi-armed bandit methods are:

* **Faster Optimization**
    
    Promising treatments are prioritized earlier, improving overall performance during the test.

* **Adaptivity**

    Allocations update continuously as data is collected, making Multi-armed bandit suitable for dynamic environments.

* **Reduced Opportunity Cost**
    
    Poor treatments are phased out quickly, minimizing wasted traffic.

* **Suitability for Continuous Testing**

    Effective for ongoing experimentation or contexts where traffic is costly.

### Limitations

The main limitations of Multi-armed bandit methods are:

* **Weaker Statistical Guarantees**

    Traditional hypothesis testing is harder to apply, and stopping rules are less clear.

* **Reduced Transparency**

    Adaptive allocation can be difficult to explain to stakeholders.

* **Limited Information on Underperforming Treatments**

    Weak treatments receive little exposure, limiting diagnostic insight.

* **Implementation Complexity**

    Requires advanced algorithms and infrastructure, with greater potential for misconfiguration.

## When to use A/B vs Multi-armed bandit

|Scenario | Recommended Method |
|-|-|
| You are running exploratory or research-driven tests | A/B  |
| You are running always-on campaigns, e.g. ads, recommendations | Multi-Armed Bandit |
| You want to maximize conversions during the test | Multi-Armed Bandit |
| You want clear, confident insights | A/B |
| You need to adapt quickly, e.g. seasonal shifts | Multi-Armed Bandit |
| You have limited traffic and want to optimize Return on Investment quickly | Multi-Armed Bandit |
| You have high traffic and can afford slower learning | A/B |
| Stakeholders need clear decision points | A/B |

{{$include /help/_includes/do-not-localize/content-management/ai-augmented-mab-vs-ab.md}}
