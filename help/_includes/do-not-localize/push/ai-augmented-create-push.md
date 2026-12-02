---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create a push notification for mobile devices (iOS and Android) and web browsers in a journey or a campaign, and how to activate Rapid delivery mode to send push messages in large volumes.

**Intents:**

* Add a push notification to a journey: add an Action activity, select Push as the action type, enter a Label, select the Configure action button, and select or create the push configuration from the Actions tab.
* Apply capping rules to the push action of a journey by selecting a rule set in the Business rules drop-down list, and use the Send time optimization option.
* Add a push notification to a campaign: choose the campaign type, select the audience and the Identity namespace, then choose Push notification in the Actions section and select or create a configuration.
* Select Create experiment in a campaign to configure a content experiment and create treatments to measure their performance.
* Choose the Frequency of a push notification campaign from the Action triggers menu: Once, Daily, Weekly or Monthly.
* Preview the push content with test profiles, or with sample input data uploaded from a CSV / JSON file or added manually.
* Activate Rapid delivery mode by toggling on the Rapid delivery option in a push notification campaign.

**Glossary:**

* **Rapid delivery mode** *(product-specific)*: A Journey Optimizer add-on that allows very fast push message sending in large volumes through campaigns. It is used when delay in message delivery is business-critical.
* **Scheduled - Marketing** *(product-specific)*: A campaign type that executes the campaign immediately or on a specified date. Scheduled campaigns are aimed at sending marketing messages and are configured and executed from the user interface.
* **API-triggered - Marketing/Transactional** *(product-specific)*: A campaign type that executes the campaign using an API call. API-triggered campaigns are aimed at sending either marketing or transactional messages.
* **Transactional messages**: Messages sent out following an action performed by an individual, for example a password reset or a cart purchase.
* **Label**: The text entered in the Action activity to identify the action in the journey canvas.
* **Send time optimization** *(product-specific)*: An option that predicts the best time to send the message to maximize engagement based on historical open and click rates.

**Guardrails:**

* Rapid delivery is available for Scheduled campaigns only, and is not available for API-triggered campaigns.
* No personalization is allowed in a push message sent with Rapid delivery mode.
* The target audience of a Rapid delivery campaign must contain less than 30M profiles.
* You can execute up to 5 campaigns simultaneously using the Rapid delivery mode.
* In test mode, messages are not sent via the Rapid delivery mode.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Send-Time Optimization — Acronym: STO — variants: Send time optimization
* Canonical name: Rapid delivery mode — variants: Rapid delivery, Rapid delivery messaging
* Canonical name: push notification — variants: push message, push

**FAQ:**

* **Which devices can receive the push notifications created on this page?** You can create push notifications for mobile devices (iOS and Android) and web browsers.
* **Do journeys that use the legacy native channel activities still work?** The legacy native channel activities (Email, Push, Mobile message, In-app, Web, Code-based experience, and Content Card) are deprecated as of the March 2026 release. Existing journeys using these activities continue to work without any changes, and no migration is required.
* **How do I track push openings and interactions in a campaign?** Make sure that the dedicated options in the tracking section are enabled in the campaign.
* **Can a Rapid delivery push message include personalization?** No. No personalization is allowed in the push message.
* **How many campaigns can use Rapid delivery mode at the same time?** You can execute up to 5 campaigns simultaneously using the Rapid delivery mode.
* **Are messages sent via Rapid delivery mode in test mode?** No. In test mode, messages are not sent via the Rapid delivery mode.

**Examples:**

* Rapid delivery mode: sending an urgent push alert on mobile phones, for example breaking news to users who have installed your news channel app.

**Related pages:**

* To add an Action activity to a journey: [Action activity](/help/using/building-journeys/journey-action.md)
* To select or create the push configuration for mobile: [Configure mobile app push notification channel](/help/using/push/push-configuration.md)
* For the push configuration for web: [Configure web push notification channel](/help/using/push/push-configuration-web.md)
* To apply capping rules with a rule set: [Frequency capping by channel and communication type](/help/using/conflict-prioritization/channel-capping.md)
* To use the Send time optimization option: [Send-Time Optimization](/help/using/building-journeys/send-time-optimization.md)
* To create the push content: [Design a push notification](/help/using/push/design-push.md)
* To preview the content with test profiles or sample input data: [Check & send your push notification](/help/using/push/send-push.md)
* To complete the journey flow with additional actions or events: [Get started with journey activities](/help/using/building-journeys/about-journey-activities.md)
* To create, configure and publish a journey: [Create your first journey](/help/using/building-journeys/journey-gs.md)
* To define the audience of the campaign: [Get started with audiences](/help/using/audience/about-audiences.md)
* To choose the identity namespace: [Configure a unitary event](/help/using/event/about-creating.md)
* To configure a content experiment: [Create a content experiment](/help/using/content-management/content-experiment.md)
* To configure the schedule and complete the configuration of the campaign: [Work with Action campaigns](/help/using/campaigns/create-campaign.md)
* To create, configure and activate a campaign: [Get started with campaigns](/help/using/campaigns/get-started-with-campaigns.md)
* To configure the push channel: [Configure push channel](/help/using/push/push-gs.md)

**Personas:**

* **marketer:** Can add a push notification to a journey with an Action activity, select Push as the action type, enter a Label and select or create the push configuration. Can add a push notification to a campaign by choosing Push notification in the Actions section, then select or create a configuration. Can preview the push content with test profiles, or with sample input data uploaded from a CSV / JSON file or added manually. The page states that Rapid delivery is available for Scheduled campaigns only, and is not available for API-triggered campaigns. Where: "Create the push notification in a journey or campaign".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Open your journey, then add an Action activity and select Push as the action type.
* **Next:** When your push is ready in a campaign, complete the configuration of your campaign to send it: [Work with Action campaigns](/help/using/campaigns/create-campaign.md); To start designing your push content from the Content tab of a campaign: [Design a push notification](/help/using/push/design-push.md)

+++

<!-- ai-section-version: 1 | source-hash: 1ab9c2ae -->
