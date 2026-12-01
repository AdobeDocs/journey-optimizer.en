---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The Actions tab of a campaign lets you select a communication channel and a channel configuration, then configure additional settings such as tracking, content experiment, multilingual content and channel-specific settings.

**Intents:**

* Select the communication channel of a campaign with Add action in the Actions tab.
* Select a channel configuration for the campaign message.
* Run content experiments, leverage targeting rules, or combine experimentation and targeting in the Optimization section.
* Create content in multiple languages with Add languages in the Languages section.
* Apply the channel-specific settings available for the selected communication channel, such as capping rules, action tracking or priority scores.
* Add several inbound actions to a single campaign, or use channel optimization when multiple outbound channels (Email, Push, Mobile) are selected.

**Glossary:**

* **Channel configuration** *(product-specific)*: A configuration defined by a System Administrator that contains the technical parameters for sending the message, such as header parameters, subdomain and mobile apps.
* **Channel optimization** *(product-specific)*: When multiple outbound channels (Email, Push, Mobile) are selected, a way to automatically select the best channel for each customer at send time.
* **Multiple inbound actions** *(product-specific)*: Several inbound actions inside a single campaign, used to deliver multiple Code-based experiences, In-app messages, Content Cards or Web actions to different locations at the same time, each action containing a specific content.
* **Channel rule sets** *(product-specific)*: Rule sets selected in the Business rules drop-down list that allow you to set frequency capping by communication type to prevent overloading customers with similar messages.
* **Rapid delivery mode** *(product-specific)*: A Journey Optimizer add-on that allows very fast push message sending in large volumes through campaigns.
* **Priority score** *(product-specific)*: For Web, In-app and Code-based, a numeric value assigned to a campaign that allows you to prioritize an inbound campaign when there is an imposed constraint such as a frequency cap. The higher the number, the higher the priority.

**Guardrails:**

* You can add up to 10 inbound actions in a campaign.
* The priority score is a numeric value from 0 to 100.
* Available channels vary based on your licensing model and add-ons.
* The Include suppression list in email delivery capability is available in Limited Availability.
* When the Include suppression list in email delivery option is used, the Adobe global suppression list, consent, and opt-out choices are still honored.
* Tracking results of the Action tracking section are accessible from the campaign report once the campaign has been executed.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Rapid delivery mode — variants: Rapid delivery
* Canonical name: In-app message — variants: In-app
* Canonical name: Code-based experience — variants: Code-based
* Canonical name: Content Card — variants: Content cards, content card

**FAQ:**

* **How many inbound actions can a single campaign contain?** You can add up to 10 inbound actions in a campaign.
* **Which inbound channels can be combined as multiple inbound actions?** Code-based experience, In-app message, Content Card and Web action.
* **How do I choose the best outbound channel for each customer?** If you select multiple outbound channels (Email, Push, Mobile), you can use channel optimization to automatically select the best channel for each customer at send time.
* **Who defines the channel configuration?** A channel configuration is defined by a System Administrator.
* **Can I change email values for one campaign without creating another configuration?** Yes. Use Override email channel configuration when a campaign needs email values that differ from the selected channel configuration. You can override only the fields needed for that action while keeping the rest of the configuration unchanged.
* **When is Rapid delivery mode used?** Rapid delivery is used when delay in message delivery is business-critical, or when you want to send an urgent push alert on mobile phones.

**Best practices:**

* Delivering an email to the addresses on your suppression list (for a compliance requirement) is not a recommended email practice, as it can damage your deliverability.

**Related pages:**

* For the supported channels: [Channels in journeys & campaigns](/help/using/channels/gs-channels.md)
* To add more inbound actions to a campaign: [Learn how to add multiple inbound actions](/help/using/delivery/multiple-inbound-actions.md)
* To use channel optimization with multiple outbound channels: [Channel optimization](/help/using/building-journeys/channel-optimization.md)
* For the role that defines channel configurations: [System Administrator](/help/using/start/path/administrator.md)
* To set up channel configurations: [Learn how to set up channel configurations](/help/using/configuration/channel-surfaces.md)
* For the Optimization options and steps: [Get started with content optimization](/help/using/content-management/gs-message-optimization.md)
* To set up and use multilingual capabilities: [Get started with Multilingual content](/help/using/content-management/multilingual-gs.md)
* To apply capping rules: [Learn how to work with rule sets](/help/using/conflict-prioritization/rule-sets.md)
* To override the email channel configuration: [Learn how to override email channel configuration](/help/using/email/create-email.md)
* To include suppressed addresses: [Learn how to include suppressed addresses in an email delivery](/help/using/reports/suppression-list.md)
* For tracking results: [Learn more about campaign reports](/help/using/reports/campaign-global-report-cja.md)
* To enable Rapid delivery mode for Push notifications: [Configure a push notification](/help/using/push/create-push.md)
* To assign priority scores: [Learn how to assign priority scores to journeys & campaigns](/help/using/conflict-prioritization/priority-scores.md)
* For additional delivery rules of content cards: [Learn how to create content cards](/help/using/content-card/create-content-card.md)
* For in-app triggers: [Learn how to create an In-app message](/help/using/in-app/create-in-app.md)
* To design the campaign content once the campaign action is ready: [Edit the Action campaign content](/help/using/campaigns/campaign-content.md)

**Personas:**

* **marketer:** Can select the communication channel with Add action in the Actions tab, then select a channel configuration for the message. Can use the Optimization section to run content experiments, leverage targeting rules, or use advanced combinations of both. Can create content in multiple languages with Add languages in the Languages section. Can add more inbound actions after selecting an inbound channel, for a total of up to 10 actions in a single campaign. Can use channel optimization to automatically select the best channel for each customer at send time if multiple outbound channels (Email, Push, Mobile) are selected. The page states that available channels vary based on your licensing model and add-ons. Where: "Configure the campaign action".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Navigate to the Actions tab, select the Add action button and select the communication channel.

+++

<!-- ai-section-version: 1 | source-hash: 03c7ca44 -->
