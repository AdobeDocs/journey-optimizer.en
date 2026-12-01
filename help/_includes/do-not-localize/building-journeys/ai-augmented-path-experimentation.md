---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to set up path experimentation in a journey with the Optimize activity and the Experiment method, using an A/B experiment or a Multi-armed bandit, and how to scale the winning treatment automatically or manually.

**Intents:**

* Set up path experimentation in a journey with the Optimize activity from the Orchestration section and the Experiment method of the Method drop-down list, with an optional label that can be useful to identify the activity in reporting and test mode logs.
* Select Create experiment, then select the Success metric and the Experiment type (A/B experiment or Multi-armed bandit) of the path experiment.
* Add a Holdout group to a path experiment, and allocate a precise percentage to each Treatment or switch on the Distribute evenly toggle bar.
* Define the elements of each branch resulting from the Experiment, and optionally define a fallback action with Add an alternative path in case of a timeout or an error.
* Scale the winning treatment of a path experiment with auto-scaling, or manually from the Path experiment view of the Optimize activity with Scale treatment.
* Select Validate in the journey header and resolve any errors before testing the journey, then publish the journey when testing is complete and validation is current and passed.

**Glossary:**

* **Path experimentation** *(product-specific)*: Allows you to test different paths based on a random split to determine which performs best based on predefined success metrics.
* **A/B experiment** *(product-specific)*: An Experiment type in which you define the traffic split between treatments at the start of the test. Performance is evaluated based on your chosen primary metric, and reporting shows the observed lift between treatments.
* **Multi-armed bandit** *(product-specific)*: An Experiment type in which the traffic split between treatments is handled automatically. Every 7 days, performance on the primary metric is reviewed and weights are adjusted accordingly. Reporting continues to show lift, as for A/B tests.
* **Holdout group** *(product-specific)*: A group that you can choose to add to a path experiment. The Holdout group does not enter any path from the experiment.
* **Path assignment** *(product-specific)*: Path assignment is persistent for a profile across multiple entrances into the same journey version. For example, a profile that enters a journey on day 1 and is assigned to path A, then re-enters the journey on day 2, is again assigned to path A. This ensures a consistent experience for the user and is required for statistically valid reporting and analysis.
* **Scale the Winner** *(product-specific)*: Enables you to automatically or manually roll out the winning variation of an experiment to your full audience. It ensures that, once a winner is determined, you can amplify its reach and effectiveness without constantly monitoring the experiment. You can choose between two modes: Auto-scaling and Manual scaling.
* **Auto-scaling** *(product-specific)*: The Scale the Winner mode that lets you set predefined rules for when to roll out the winning treatment or a fallback, based on the experiment's results. You configure auto-scaling settings when creating your experiment, by choosing the timing and conditions for scaling the winning treatment or a fallback option if no winner emerges.
* **Manual scaling** *(product-specific)*: The Scale the Winner mode that gives you the ability to review experiment results and decide when to roll out the winning treatment on your own schedule, maintaining full control over timing and decisions.

**Guardrails:**

* For path experiments, the Scale the Winner feature is available only in unitary journeys (event-triggered and Audience qualifications). It is not available for Read audience journeys.
* The auto-scale time must be scheduled before the experiment's end date. If the auto-scale time is set for a time after the end date, a validation warning will appear, and the journey will not be published.
* Once auto-scaling has occurred, manual scaling is no longer available.
* If you manually scale the winner before the scheduled auto-scale time, the auto-scale is canceled.
* Path assignments are only persistent within a given journey version. Once you publish a new journey version, the randomization changes and a profile can end up getting assigned to a different path.
* Switching on the toggle bar of the Holdout group automatically takes 10% of your population (default). You can adjust this percentage if needed.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Clickthrough rate — Acronym: CTR — variants: click-through rate
* Canonical name: Path experimentation — variants: experimentation
* Canonical name: A/B experiment — variants: A/B test
* Canonical name: Auto-scaling — variants: auto-scale
* Canonical name: Wait activity — variants: Wait node

**FAQ:**

* **How are users assigned to paths once the journey is live?** Once the journey is live, users are randomly assigned to go down different paths. Journey Optimizer tracks which path performs best and provides actionable insights.
* **Is a profile assigned to the same path when it re-enters the journey?** Yes, path assignment is persistent for a profile across multiple entrances into the same journey version. Once you publish a new journey version, the randomization changes and a profile can end up getting assigned to a different path.
* **What happens when a journey has multiple path experimentation activities?** Each activity applies an independent random assignment.
* **When is the winner scaled with auto-scaling?** You select when the winner should be scaled: as soon as winner is found, or after experiment is live for the selected time. Once all parameters are met, your winning or alternative treatment is sent to your audience.
* **What happens with auto-scaling if no winner is found by scale time?** The fallback behavior you choose applies: continue the experiment until it ends as scheduled, or scale the alternative treatment after a specified time.
* **How long can scaling the treatment take with manual scaling?** Scaling the treatment may take up to one hour. You will receive a notification once the manual scaling process is finished.

**Examples:**

* Three-path comparison (path experimentation): in this example, you compare one path with one email, a second path with a Wait node of two days and an email, and a third path with an email and then a mobile message. In the steps of this example, Treatment A is an Action activity with the Email channel selected on the first branch; Treatment B is a Wait activity of two days followed by an Action activity with the Email channel selected; Treatment C is an Action activity with the Email channel selected on the third branch, followed by an Action activity with the Mobile message channel selected.
* Channel effectiveness (use case of the Optimize activity with the Experiment method): test whether sending the first message by email versus mobile message drives higher conversions, with the conversion rate as the success metric (for example: purchases, sign-ups).
* Message frequency (use case of the Optimize activity with the Experiment method): run an experiment to check if sending one email versus three emails over a week results in more purchases, with purchases or the unsubscribe rate as the success metric.
* Wait time between communications (use case of the Optimize activity with the Experiment method): compare a 24-hour wait versus a 72-hour wait before a follow-up to determine which timing maximizes engagement, with the click-through rate or revenue as the success metric.

**Related pages:**

* For the available metrics and how to configure the list: [Configure and track your journey metrics](/help/using/building-journeys/success-metrics.md)
* For the difference between A/B and Multi-armed bandit experiments: [Learn more about the difference between A/B and Multi-armed bandit experiments](/help/using/content-management/mab-vs-ab.md)
* To add an email to a branch of the experiment: [Email](/help/using/email/create-email.md)
* To add a Wait activity to a branch of the experiment: [Wait](/help/using/building-journeys/wait-activity.md)
* To add a mobile message to a branch of the experiment: [Mobile message](/help/using/mobile/create-mobile-message.md)
* To define a fallback action in case of a timeout or an error: [Design your journey](/help/using/building-journeys/using-the-journey-designer.md)
* To test the journey: [testing the journey](/help/using/building-journeys/choose-validation-method.md)
* For journey validation: [Learn about journey validation](/help/using/building-journeys/publish-journey.md)
* To follow the success of the journey with the Journey Path Experiment report: [Experimentation journey report](/help/using/reports/journey-global-report-cja-experimentation.md)

**Personas:**

* **marketer:** Can set up path experimentation in a journey with the Optimize activity and the Experiment method, using an A/B experiment or a Multi-armed bandit. Can select a Success metric, add a Holdout group, allocate a precise percentage to each Treatment or switch on the Distribute evenly toggle bar. Can define the elements of each branch, and roll out the winning treatment with auto-scaling or manually with Scale treatment from the Optimize activity. The page states that Scale the Winner for path experiments is available only in unitary journeys (event-triggered and Audience qualifications), not Read audience journeys. Where: "Use path experimentation".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** From the Orchestration section, drag and drop the Optimize activity into the journey canvas.
* **Success check:** Once the journey is live, users are randomly assigned to go down different paths, and Journey Optimizer tracks which path performs best.
* **Next:** To test the journey after you select Validate in the journey header and resolve any errors: [testing the journey](/help/using/building-journeys/choose-validation-method.md); To publish your journey when testing is complete and validation is current and passed: [publish](/help/using/building-journeys/publish-journey.md)

+++

<!-- ai-section-version: 1 | source-hash: 41f68d71 -->
