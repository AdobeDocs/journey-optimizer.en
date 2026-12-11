---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** In the Actions tab of an API triggered campaign, you choose the channel and channel configuration and set optimization, multilingual and channel-specific options.

**Intents:**

* Choose the communication channel of an API triggered campaign with the Add action button of the Actions tab.
* Select the channel configuration that the message is sent with.
* Run content experiments, targeting rules, or combinations of both in the Message Optimization section.
* Create content in multiple languages in the Languages section.
* Apply capping rules, override email channel configuration values, track engagement, or enable Rapid delivery mode, depending on the selected channel.

**Glossary:**

* **Actions tab** *(product-specific)*: the tab of an API triggered campaign where you select a channel configuration for the message and configure additional settings such as tracking, content experiment, or multilingual content.
* **Channel configuration** *(product-specific)*: a configuration defined by a System Administrator that contains all the technical parameters for sending the message, such as header parameters, subdomain and mobile apps.
* **Message Optimization** *(product-specific)*: the section used to run content experiments, leverage targeting rules, or use advanced combinations of both experimentation and targeting.
* **Languages** *(product-specific)*: the section used to create content in multiple languages within the campaign, with the Add languages button and the Language settings you select.
* **Business rules** *(product-specific)*: the drop-down list where you select a rule set to apply capping rules to the campaign. Channel rule sets allow you to set frequency capping by communication type to prevent overloading customers with similar messages.
* **Override email channel configuration** *(product-specific)*: an option to use email values that differ from the selected channel configuration without creating another configuration. You override only the fields needed for that action and the rest of the configuration stays unchanged.
* **Action tracking** *(product-specific)*: the section used to track how recipients react to email or mobile deliveries. Tracking results are accessible from the campaign report once the campaign has been executed.
* **Rapid delivery mode** *(product-specific)*: a Journey Optimizer add-on that allows very fast push message sending in large volumes through campaigns.

**Guardrails:**

* Contextual attributes are not available in the personalization editor when defining the email action of an API-triggered campaign, because the context is generated from the API payload at runtime. They must be entered manually.
* The expression path must match the API payload structure exactly, as no check is performed by Journey Optimizer.

**Applicability:**

* Direct mail: not available for API-triggered campaigns.
* Custom channels: available for Marketing API-triggered campaigns only.
* High Throughput API triggered campaigns: currently support the email channel only.
* Available channels vary based on your licensing model and add-ons.
* Apply capping rules: Email, Push, Mobile.
* Override email channel configuration: Email.
* Track engagement: Email, Mobile.
* Enable Rapid delivery mode: Push.

**Terminology:**

* Canonical name: API triggered campaign — variants: API-triggered campaign.
* Do not confuse: "Marketing API-triggered campaigns" ≠ "High Throughput API triggered campaigns". Custom channels are available for the first only; the second currently supports the email channel only.
* Do not confuse: "Business rules" (the drop-down list) ≠ "rule set" (what you select in it to apply capping rules).

**FAQ:**

* **Can I send direct mail with an API-triggered campaign?** No. Direct mail is not available for API-triggered campaigns.
* **Which channel do High Throughput API triggered campaigns support?** They currently support the email channel only.
* **Who defines the channel configuration?** A System Administrator defines it. It contains the technical parameters for sending the message.
* **Why are contextual attributes missing from the personalization editor?** For API-triggered campaigns, the context is generated from the API payload at runtime, so contextual attributes must be entered manually.
* **Where can I see tracking results?** Tracking results are accessible from the campaign report once the campaign has been executed.
* **Can I change email values without creating another configuration?** Yes. Use the Override email channel configuration option and override only the fields needed for that action.

**Examples:**

* Contextual data in an API-triggered campaign: if the payload contains `context.RM.name` and `context.RM.emailPrefix`, use the same dot notation in your expression.
* Rapid delivery mode: used when delay in message delivery is business-critical, for example an urgent push alert such as breaking news sent to users who have installed your news channel app.

**Related pages:**

* For the table of supported channels: [Channels in journeys & campaigns](/help/using/channels/gs-channels.md)
* For other guardrails and limitations of API triggered campaigns: [API triggered campaign guardrails](/help/using/campaigns/api-triggered-campaigns.md)
* For the role that defines channel configurations: [System Administrator](/help/using/start/path/administrator.md)
* To set up channel configurations: [Learn how to set up channel configurations](/help/using/configuration/channel-surfaces.md)
* For the optimization options and their steps: [Optimization in campaigns](/help/using/content-management/gs-message-optimization.md)
* To set up and use multilingual capabilities: [Get started with multilingual content](/help/using/content-management/multilingual-gs.md)
* To work with rule sets for capping rules: [Learn how to work with rule sets](/help/using/conflict-prioritization/rule-sets.md)
* To override email channel configuration values: [Learn how to override email channel configuration](/help/using/email/create-email.md)
* For contextual data syntax and for designing the campaign content next: [Learn more on contextual data syntax](/help/using/campaigns/api-triggered-campaign-content.md)
* For campaign reports with tracking results: [Learn more about campaign reports](/help/using/reports/campaign-global-report-cja.md)

**Personas:**

* **developer:** Can enter contextual attributes manually when defining the email action, using the same dot notation as the API payload, for example `context.RM.name`. The page states that the expression path must match the API payload structure exactly, as no check is performed by Journey Optimizer. Where: "Guardrails".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Navigate to the Actions tab, select the Add action button and select the communication channel.
* **Success check:** Tracking results are accessible from the campaign report once the campaign has been executed.

+++

<!-- ai-section-version: 1 | source-hash: 8a500236 -->
