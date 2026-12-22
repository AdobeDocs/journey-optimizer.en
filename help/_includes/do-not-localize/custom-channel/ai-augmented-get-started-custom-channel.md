---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Custom channels let you use any outbound HTTP endpoint as a full Journey Optimizer channel in campaigns and journeys; this page explains what they are, how they compare to custom actions, and the main stages for setting up and using one.

**Intents:**

* Understand which problem custom channels solve: using messaging platforms that are not natively integrated in Journey Optimizer for orchestration and campaign creation while still delivering with your own vendor.
* Decide whether a use case calls for custom channels or for custom actions.
* Identify use cases that custom channels are ideal for, such as unsupported messaging platforms, custom delivery providers, legacy channels and industry-specific channels.
* Follow the main stages for setting up and using a custom channel: Configure (Admin), Create (Marketer), Send, and Monitor (Admin/Marketer).

**Glossary:**

* **Custom channels** *(product-specific)*: The Journey Optimizer capability that lets you bring any outbound channel into Journey Optimizer so you can use it in campaigns and journeys, just like any native channel. Custom channels enable you to use any outbound HTTP endpoint as a full Journey Optimizer channel.
* **Channel Builder** *(product-specific)*: The UI in which administrators create and configure custom channels without engineering involvement, defining the endpoint, authentication, throttling policy, and message payload structure.
* **Channel configuration**: Created by an administrator and linked to the custom channel. A marketer selects a channel configuration when adding the custom channel to a journey or campaign.
* **Custom actions**: Used to retrieve data from or push information to an external system, such as a call center, logging platform, or offline database, as a step within a journey.

**Guardrails:**

* Custom channels support POST as the only HTTP method.
* Custom channels are not supported when copying objects between sandboxes: custom channel configurations and the messages that use them cannot be added to a package or copied to another sandbox.

**Applicability:**

* Applies: journeys, orchestrated campaigns, and Marketing (action and API-triggered) campaigns.
* Does not apply: transactional campaign types.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Custom channels — variants: custom channel

**FAQ:**

* **When should I use custom channels instead of custom actions?** Use custom channels when you need to send messages to end users through a platform not natively supported in Journey Optimizer, such as WeChat, Kakao Talk, or a custom messaging gateway. Use custom actions when you need to retrieve data from or push information to an external system as a step within a journey; custom actions are available in journeys only and support GET, PUT, and POST methods.
* **What do custom channels support?** Full personalization through the personalization editor, similar to native outbound channels; a visual/form payload editor, preview and proof; content experimentation and targeting; OOTB reporting and monitoring; multiple API credentials and channel configurations; and RBAC/ABAC.
* **What does using an outbound HTTP endpoint as a custom channel unlock?** Full channel capabilities (optimization with content experimentation, targeting, and business rules; OOTB reporting and monitoring; consent and governance enforcement; and expression fragments), unified orchestration of all your messaging channels in a single place regardless of the underlying delivery provider, and a no-code setup in which admins configure the channel through the Channel Builder UI with no custom code or engineering effort required.
* **Who delivers a message sent through a custom channel?** When a profile qualifies, Journey Optimizer sends the personalized payload to the configured endpoint. The external system processes the call and delivers the message.
* **What does a marketer do with a custom channel?** A marketer adds the custom channel to a journey or campaign, selects a channel configuration, and authors the message payload using the Journey Optimizer personalization editor.
* **Who can monitor a custom channel?** Administrators and marketers can monitor the performance and reliability of a custom channel through the Journey Optimizer reporting and monitoring dashboards.

**Examples:**

* Unsupported messaging platforms: channels like WeChat, Kakao Talk, Messenger, Telegram, or regional messaging services that do not have a native Journey Optimizer channel.
* Custom delivery providers: organizations that have invested in an external provider they want to keep using for message delivery, but prefer to use Journey Optimizer for orchestration, personalization, and campaign management.
* Legacy channels: proprietary or legacy messaging gateways that expose an HTTP endpoint.
* Industry-specific channels: secure messaging for healthcare, banking alert systems, or government notification services.

**Best practices:**

* Recommendation: as a general recommendation, use custom channels for channel use cases where you are sending messages to end users. For other connector-like use cases that are needed in journeys, such as retrieving data or triggering external systems, you can continue to use custom actions.

**Related pages:**

* To learn about custom actions used in journeys: [custom actions](/help/using/action/action.md)
* For the Configure stage, in which an administrator creates a custom channel in the Channel Builder: [Configure a custom channel](/help/using/custom-channel/configure-custom-channel.md)
* For the Create stage, in which a marketer adds the custom channel to a journey or campaign: [Create a custom channel experience](/help/using/custom-channel/create-custom-experience.md)
* For the Monitor stage: [Monitor a custom channel](/help/using/custom-channel/monitor-custom-channel.md)
* For copying objects between sandboxes, which custom channels do not support: [copying objects between sandboxes](/help/using/configuration/copy-objects-to-sandbox.md)
* For the full list of channels by journey and campaign type: [Channels in journeys & campaigns](/help/using/channels/gs-channels.md)

**Personas:**

* **marketer:** Can add a custom channel to a journey or campaign, select a channel configuration, and author the message payload using the Journey Optimizer personalization editor. Can monitor the performance and reliability of a custom channel through the Journey Optimizer reporting and monitoring dashboards. The page states that custom channels are not available in transactional campaign types. Where: "How it works".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Add the custom channel to a journey or campaign, then select a channel configuration.
* **Previous:** In the Configure stage, an administrator creates a custom channel in the Channel Builder and links a channel configuration to it: [Configure a custom channel](/help/using/custom-channel/configure-custom-channel.md)
* **Next:** In the Create stage, a marketer adds the custom channel to a journey or campaign and authors the message payload: [Create a custom channel experience](/help/using/custom-channel/create-custom-experience.md); In the Monitor stage, administrators and marketers monitor the performance and reliability of the custom channel: [Monitor a custom channel](/help/using/custom-channel/monitor-custom-channel.md)

+++

<!-- ai-section-version: 1 | source-hash: db57c399 -->
