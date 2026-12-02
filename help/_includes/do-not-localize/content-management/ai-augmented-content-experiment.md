---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create a content experiment in Adobe Journey Optimizer to define and compare multiple treatments of the delivery content or subject, choose an experiment type, and scale the winning treatment.

**Intents:**

* Create a content experiment that varies the delivery content or subject to measure which treatment performs best for the target audience.
* Choose between the A/B experiment, Multi-armed bandit and Bring your own Multi-armed bandit experiment types.
* Configure the Success metric, the treatments and a Holdout group of a content experiment.
* Design the content of each treatment and control its rendering with Simulate content or Simulate content (AEP profiles).
* Roll out the winning treatment of an experiment with auto-scaling or manual scaling.

**Glossary:**

* **Content Experiment** *(product-specific)*: Enables you to define multiple delivery treatments in order to measure which one performs best for your target audience. You can vary the delivery content or subject, and the audience of interest is randomly allocated to each treatment to determine which one works best in terms of the specified metric.
* **A/B experiment** *(product-specific)*: An experiment type where you define the traffic split between treatments at the start of the test. Performance is evaluated based on your chosen primary metric, and the Experimentation Accelerator reports the observed lift between treatments.
* **Multi-armed bandit** *(product-specific)*: An experiment type where the traffic split between treatments is handled automatically. Every 7 days, performance on the primary metric is reviewed and weights are adjusted accordingly. Reporting in the Experimentation Accelerator continues to show Lift, as for A/B tests.
* **Bring your own Multi-armed bandit** *(product-specific)*: An experiment type where you have the flexibility to determine when and how the traffic split between treatments should change by using the Experiment APIs to adjust allocations in real time.
* **Holdout group**: A group you can add to your delivery that will not receive any content from this campaign. Switching on the Holdout toggle bar automatically takes 10% of your population, and you can adjust this percentage if needed.
* **Dimensions field**: When setting up an experiment using the In-app or Web channel and choosing the Inbound Clicks, Unique Inbound Clicks, Page Views or Unique Page Views metrics, the Dimensions field enables you to precisely track and monitor clicks and views on specific pages.
* **Simulate content**: A simulation method to test content variations with sample input data or AI auto-generation.
* **Simulate content (AEP profiles)**: A simulation method, selected from the Simulate content dropdown, to preview with test profiles.
* **Scale the Winner** *(product-specific)*: Enables you to automatically or manually roll out the winning variation of an experiment to your full audience.
* **Auto-scaling**: Lets you set predefined rules, configured when creating your experiment, for when to roll out the winning treatment or a fallback based on the experiment's results.
* **Manual scaling**: Gives you the ability to review experiment results and decide when to roll out the winning treatment on your own schedule.

**Guardrails:**

* In the A/B experiment configuration, when creating a Code-based experiment, creating more than 3-5 treatments may cause performance and interface issues. If you encounter errors when adding treatments, try reducing the number of treatments or add them incrementally until the issue is resolved.
* In the A/B experiment configuration, when creating a Code-based experiment, avoid using reserved keywords such as "holdout" in treatment names, as this may cause decision node mapping errors and prevent the experiment from working correctly.
* When a holdout group is used in an action for content experimentation, the holdout assignment only applies to that specific action. After the action is completed, profiles in the holdout group continue down the journey path and can receive messages from other actions. Ensure that any subsequent messages do not rely on the receipt of a message by a profile that might be in a holdout group. If they do, you may need to remove the holdout assignment.
* In the A/B experiment configuration, with Distribute evenly switched on, you cannot set treatment percentages. With it switched off, you set a percentage for each treatment.
* The auto-scale time must be scheduled before the experiment's end date. If it is set for a time after the end date, a validation warning appears and the campaign or journey is not published.
* Once auto-scaling has occurred, manual scaling is no longer available.
* If you manually scale the winner before the scheduled auto-scale time, the auto-scale is canceled.
* In manual scaling, scaling the treatment may take up to one hour. You receive a notification once the manual scaling process is finished.

**Prerequisites and permissions:**

* Before starting with Content Experiment, make sure that your reporting configuration is set for your custom datasets.

**Applicability:**

* Direct Mail supports the Holdout functionality but does not currently support Treatments.
* The Multi-armed bandit experiment is only available with Inbound Channels, Unitary Journeys, API Triggered Campaigns (both transactional and operational), and Outbound Channels if the schedule is reoccurring.
* The Bring your own Multi-armed bandit experiment is only available with Inbound Channels, Unitary Journeys, API Triggered Campaigns (both transactional and operational), and Outbound Channels if the schedule is reoccurring.
* Scale the Winner is currently supported for Inbound Channels (for example Web, In-app message, Code-based experience) in any journey or campaign.
* Scale the Winner is currently supported for Outbound Channels (for example Email, Push notification, Mobile message) in API-triggered transactional campaigns.

**Terminology:**

* Canonical name: Content Experiment — variants: content experiment
* Canonical name: Scale the Winner — variants: Scale the winner
* Canonical name: Auto-scaling — variants: auto-scale
* Canonical name: Manual scaling — variants: Manual Scaling
* Canonical name: Holdout group — variants: Holdout, holdout group

**FAQ:**

* **Where do I start configuring a content experiment?** When your message is personalized, from the Actions tab, select Create experiment to start configuring your content experiment.
* **How do I set the experiment type for an API-triggered campaign?** If you created an API-triggered campaign, select A/B Experiment, Multi-armed bandit or Bring your own Multi-armed bandit from the Experiment type drop-down.
* **Can profiles in a holdout group receive other messages in a journey?** Yes. The holdout assignment only applies to the specific action that uses it for content experimentation, and after that action is completed, profiles in the holdout group can receive messages from other actions.
* **When can auto-scaling scale the winner?** You select when the winner should be scaled: as soon as winner is found, or after experiment is live for the selected time. If no winner is found by scale time, you choose to continue the experiment until it ends as scheduled or to scale the alternative treatment after a specified time.
* **How do I scale the winner manually?** Open your campaign dashboard or select the Action activity with the channel selected in your journey, review the results in the Content Experiment menu, select Scale treatment, select the treatment you want to scale from the drop-down menu and select Scale.
* **How can I change the treatments configuration?** If needed, from the Action tab, access the Experiment settings menu to change your treatments configuration.

**Examples:**

* In a Content Experiment example, the delivery target is split into two groups, each representing 45% of the targeted population, and a holdout group of 10% who will not receive the delivery. Each person receives one version of an email. One version has a subject line that directly promotes a 10% offer on the new collection, and an image. The other only advertises a special offer without specifying the 10% off, and has no image. Email Opens is chosen as the primary goal metric.

**Related pages:**

* To set your reporting configuration for your custom datasets before starting with Content Experiment: [Configure Journey Optimizer reporting for experimentation](/help/using/reports/reporting-configuration.md)
* To use content experiments to compare decisions with the code-based experience channel: [Decisioning use case](/help/using/experience-decisioning/experience-decisioning-uc.md)
* To create and configure your campaign: [campaign](/help/using/campaigns/create-campaign.md)
* To create and configure your journey: [journey](/help/using/building-journeys/journey-action.md)
* To learn the difference between A/B and Multi-armed bandit experiments: [Learn more on the difference between A/B and Multi-armed bandit experiments](/help/using/content-management/mab-vs-ab.md)
* To preview with test profiles using Simulate content (AEP profiles): [Preview and test your content](/help/using/content-management/preview-test.md)
* To follow the success of your delivery with your report after configuring your experimentation: [Campaign report](/help/using/reports/campaign-global-report-cja-experimentation.md)

**Personas:**

* **marketer:** Can select Create experiment from the Actions tab when the message is personalized, then select the Success metric for the experiment. Can choose between the A/B experiment, Multi-armed bandit and Bring your own Multi-armed bandit experiment types. Can select Add treatment to create as many treatments as needed and change the Title of each treatment. Can add a Holdout group, which automatically takes 10% of the population, and adjust this percentage if needed. Can allocate a precise percentage to each Treatment or switch on the Distribute evenly toggle bar. Can roll out the winning treatment with auto-scaling, or manually with Scale treatment after reviewing the results in the Content Experiment menu. The page states that the auto-scale time must be scheduled before the experiment's end date. Where: "Configure your content experiment".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Create and configure your campaign or journey according to your requirements.
* **Success check:** You will receive a notification once the manual scaling process is finished.
* **Previous:** Begin by creating and configuring your campaign according to your requirements: [campaign](/help/using/campaigns/create-campaign.md); Begin by creating and configuring your journey according to your requirements: [journey](/help/using/building-journeys/journey-action.md)

+++

<!-- ai-section-version: 1 | source-hash: 6c73b426 -->
