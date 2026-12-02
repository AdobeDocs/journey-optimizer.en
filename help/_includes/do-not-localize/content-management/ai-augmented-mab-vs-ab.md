---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page compares A/B and Multi-armed bandit experiments in Adobe Journey Optimizer, including their strengths, limitations, and the scenarios in which each approach is most effective.

**Intents:**

* Understand how a traditional A/B experiment allocates traffic between treatments.
* Understand how Multi-armed bandit algorithms allocate traffic between treatments.
* Compare the key strengths and the main limitations of traditional A/B experiments and Multi-armed bandit methods.
* Choose between A/B and Multi-Armed Bandit for a given scenario, using the recommended method the page gives for that scenario.

**Glossary:**

* **Traditional A/B experiment:** A traditional A/B experiment involves splitting traffic equally across treatments and maintaining this allocation until the experiment concludes. Once statistical significance is reached, the winning treatment is identified and subsequently scaled.
* **Multi-armed bandit:** Multi-armed bandit algorithms use adaptive allocation: as evidence accumulates, more traffic is directed toward better-performing treatments. The objective is to maximize cumulative reward during the experiment rather than focus solely on the final result.

**Terminology:**

* Canonical name: A/B experiment — variants: A/B, traditional A/B experiment
* Canonical name: Multi-armed bandit — variants: Multi-Armed Bandit, Multi-armed bandit algorithms, Multi-armed bandit methods

**FAQ:**

* **What are the key strengths of a traditional A/B experiment?** Statistical Rigor, Simplicity, Comprehensive Data Collection and Bias Control.
* **What are the main limitations of a traditional A/B experiment?** Opportunity Cost and Fixed Duration Requirement.
* **What are the key strengths of Multi-armed bandit methods?** Faster Optimization, Adaptivity, Reduced Opportunity Cost and Suitability for Continuous Testing.
* **What are the main limitations of Multi-armed bandit methods?** Weaker Statistical Guarantees, Reduced Transparency, Limited Information on Underperforming Treatments and Implementation Complexity.
* **Which method does the page recommend when you want to maximize conversions during the test?** Multi-Armed Bandit is the recommended method.
* **Which method does the page recommend when stakeholders need clear decision points?** A/B is the recommended method.

**Best practices:**

* Recommended method when you are running exploratory or research-driven tests: A/B.
* Recommended method when you are running always-on campaigns, for example ads or recommendations: Multi-Armed Bandit.
* Recommended method when you want to maximize conversions during the test: Multi-Armed Bandit.
* Recommended method when you want clear, confident insights: A/B.
* Recommended method when you need to adapt quickly, for example to seasonal shifts: Multi-Armed Bandit.
* Recommended method when you have limited traffic and want to optimize Return on Investment quickly: Multi-Armed Bandit.
* Recommended method when you have high traffic and can afford slower learning: A/B.
* Recommended method when stakeholders need clear decision points: A/B.

**Personas:**

* **marketer:** Can choose between A/B and Multi-Armed Bandit with the When to use A/B vs Multi-armed bandit table, which gives the recommended method for each scenario. Can use Multi-Armed Bandit, the method this table recommends to maximize conversions during the test. Can use A/B, the method this table recommends when stakeholders need clear decision points. Where: "When to use A/B vs Multi-armed bandit".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Find your scenario in the When to use A/B vs Multi-armed bandit table and use its recommended method.

+++

<!-- ai-section-version: 1 | source-hash: 8aae7f13 -->
