---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to use the Actions tab of an API triggered campaign to choose the channel and channel configuration and to set optimization, multilingual, and channel-specific settings.

**Intents:**

* Choose the communication channel of an API triggered campaign with Add action in the Actions tab.
* Select the channel configuration that the API triggered campaign message uses.
* Run content experiments, use targeting rules, or combine both in the Message Optimization section.
* Create content in multiple languages with Add languages and the Language settings in the Languages section.
* Apply capping rules (Email, Push, Mobile), override the email channel configuration (Email), track engagement (Email, Mobile), or enable Rapid delivery mode (Push).

**Glossary:**

* **Channel configuration** *(product-specific)*: A configuration defined by a System Administrator that contains the technical parameters for sending the message, such as header parameters, subdomain, and mobile apps.
* **Channel rule sets** *(product-specific)*: Rule sets selected in the Business rules drop-down list that let you set frequency capping by communication type to prevent overloading customers with similar messages.
* **Override email channel configuration** *(product-specific)*: An option to use email values that differ from the selected channel configuration without creating another configuration, by overriding only the fields needed for that action while the rest of the configuration stays unchanged.
* **Action tracking** *(product-specific)*: The section used to track how recipients react to email or mobile deliveries; tracking results are accessible from the campaign report once the campaign has been executed.
* **Rapid delivery mode** *(product-specific)*: A Journey Optimizer add-on that allows very fast push message sending in large volumes through campaigns, used when delay in message delivery is business-critical.

**Guardrails:**

* High Throughput API triggered campaigns currently support the email channel only.
* Available channels vary based on your licensing model and add-ons.
* Direct mail is not available for API-triggered campaigns, and custom channels are available for Marketing API-triggered campaigns only.
* For API-triggered campaigns, contextual attributes are not available in the personalization editor when defining the email action, because the context is generated from the API payload at runtime; they must be entered manually.
* The expression path must match the API payload structure exactly, as no check is performed by Journey Optimizer.

**Terminology:**

* Canonical name: API triggered campaign — variants: API-triggered campaign
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Rapid delivery mode — variants: Rapid delivery

**FAQ:**

* **Which channel do High Throughput API triggered campaigns support?** High Throughput API triggered campaigns currently support the email channel only.
* **Who defines the channel configuration?** A channel configuration is defined by a System Administrator.
* **Can I change some email values without creating another channel configuration?** Yes. Use Override email channel configuration to override only the fields needed for that action while keeping the rest of the configuration unchanged.
* **Why are contextual attributes not available in the personalization editor for an API-triggered campaign?** The context is generated from the API payload at runtime, so contextual attributes must be entered manually when defining the email action.
* **Where can I see engagement tracking results?** Tracking results from the Action tracking section are accessible from the campaign report once the campaign has been executed.
* **When is Rapid delivery mode used?** Rapid delivery is used when delay in message delivery is business-critical, or when you want to send an urgent push alert on mobile phones, for example breaking news to users who have installed your news channel app.

**Examples:**

* Contextual data in an API-triggered email: if the payload contains `context.RM.name` and `context.RM.emailPrefix`, use the same dot notation in your expression.

**Related pages:**

* For the supported channels: [Channels in journeys & campaigns](/help/using/channels/gs-channels.md)
* For the role that defines channel configurations: [System Administrator](/help/using/start/path/administrator.md)
* To set up channel configurations: [Learn how to set up channel configurations](/help/using/configuration/channel-surfaces.md)
* For content experiments and targeting rules: [Optimization in campaigns](/help/using/content-management/gs-message-optimization.md)
* To set up and use multilingual capabilities: [Get started with multilingual content](/help/using/content-management/multilingual-gs.md)
* To work with rule sets for capping rules: [Learn how to work with rule sets](/help/using/conflict-prioritization/rule-sets.md)
* To override the email channel configuration: [Learn how to override email channel configuration](/help/using/email/create-email.md)
* For contextual data syntax and for designing the campaign content next: [Learn more on contextual data syntax](/help/using/campaigns/api-triggered-campaign-content.md)
* For campaign tracking results: [Learn more about campaign reports](/help/using/reports/campaign-global-report-cja.md)
* To enable Rapid delivery mode for Push notifications: [Create a push notification](/help/using/push/create-push.md)

**Personas:**

* **developer:** Can choose the communication channel with the Add action button in the Actions tab and select the channel configuration for the API triggered campaign.Can use the same dot notation as the payload in expressions, for example `context.RM.name` and `context.RM.emailPrefix`. The page states that the expression path must match the API payload structure exactly, as no check is performed by Journey Optimizer. Where: "Guardrails".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Navigate to the Actions tab, select the Add action button and select the communication channel.

+++

<!-- ai-section-version: 1 | source-hash: c47b9eb7 -->
