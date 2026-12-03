---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page describes the Coworker skills Channel Operation, to view and inspect your Journey Optimizer channel configurations, and Channel Builder, to create and test a new custom channel, with sample prompts.

**Intents:**

* List and search channel configurations with Channel Operation, filtering them by name, status (draft, active, archived, deactivated), or channel type.
* Retrieve the full details of a channel configuration with Channel Operation, including sender and reply-to addresses, subdomains, IP pools, and unsubscribe settings, before using the channel configuration in a journey or campaign.
* List and inspect the resources referenced by channel configurations with Channel Operation, such as push credentials, email subdomains, IP pools, SMS credentials, and WhatsApp credentials.
* Get an overview of your channel configurations across all channels with Channel Operation.
* Create a custom channel with Channel Builder, including its authentication method, sending rate limits (throttling), and the payload that the channel sends to the provider.
* Test a new custom channel with Channel Builder before using it in a campaign or journey, and list, fetch, update, or delete existing custom channels.

**Glossary:**

* **Coworker** *(product-specific)*: Brings natural-language tools into Adobe Journey Optimizer to help you inspect and set up channels.
* **Channel Operation** *(product-specific)*: A Coworker skill that lets you view, list, search, and inspect your Journey Optimizer channel configurations (presets) and credentials for standard channels such as email, mobile message, push, direct mail, in-app, and web. It also covers related credentials and resources: push credentials and app IDs, email subdomains, SMS credentials, WhatsApp credentials, file routings, LINE channel settings, and the Live Activity registry.
* **Channel Builder** *(product-specific)*: A Coworker skill that helps administrators manage custom outbound channels in Journey Optimizer by chatting with Coworker. It guides you through the required setup steps: channel configuration, authentication, throttling, and payload definition.

**Guardrails:**

* Channel Operation is read-only. It does not create, update, or delete channel configurations.
* Channel Operation is intended for standard channel configurations (presets). To manage custom outbound channels, use Channel Builder.
* Channel Builder is intended for custom outbound channels only. To inspect standard channel configurations such as email, mobile message, push, or web, use Channel Operation.

**Prerequisites and permissions:**

* Channel Operation is available to all customers who have access to Coworker.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: channel configuration — variants: preset, channel preset

**FAQ:**

* **Can Channel Operation create or update channel configurations?** No. Channel Operation is read-only and does not create, update, or delete channel configurations.
* **Which skill manages custom outbound channels?** Channel Builder. Channel Operation is intended for standard channel configurations (presets).
* **Who can use Channel Operation?** Channel Operation is available to all customers who have access to Coworker.
* **Are the Channel Operation tools available through the Journey Optimizer MCP server?** Yes. The same read-only channel configuration tools are also available through the Journey Optimizer MCP server.
* **How can I create a custom channel with Channel Builder?** Through a guided manual setup, from a curl command, or from an API document link (an OpenAPI/Swagger spec or an API reference page).
* **What does Coworker do when I test the connection of a custom channel?** Coworker asks which payload scenario to run before it executes the test.

**Examples:**

* Channel Operation sample prompt to list channel configurations: "Show me all my email channel configurations."
* Channel Operation sample prompt to inspect a channel configuration: "What sender address and reply-to are configured for my marketing email configuration?"
* Channel Operation sample prompt to review supporting resources: "Which IP pools are used by my email channel configurations?"
* Channel Builder sample prompt to create a custom channel: "Create a custom channel from this curl command."
* Channel Builder sample prompt to manage an existing custom channel: "Update the throttling settings of my [channel name] custom channel."

**Related pages:**

* For an overview of Coworker skills across Journeys, Loyalty, Content Management, Decisioning, and Channels in Journey Optimizer: [Coworker skills for Journey Optimizer](/help/using/start/ai-features.md#cx-coworker-skills)
* For the same read-only channel configuration tools as Channel Operation: [Journey Optimizer MCP server](/help/using/integrations/ajo-mcp.md)
* To learn more about custom channels: [Get started with custom channels](/help/using/custom-channel/get-started-custom-channel.md)
* For more details on the manual steps to create a custom channel: [Create a custom channel](/help/using/custom-channel/create-custom-channel.md)
* For more details on custom channel authentication: [Configure OAuth 2.0 authentication](/help/using/custom-channel/custom-channel-oauth2.md)
* For more details on testing a custom channel: [Test your custom channel experience](/help/using/custom-channel/test-custom-channel.md)

**Personas:**

* **admin:** Can list and search channel configurations with Channel Operation, filtering them by name, status, or channel type. Can retrieve the full details of a channel configuration with Channel Operation, including sender and reply-to addresses, subdomains, IP pools, and unsubscribe settings. Can create a custom channel with Channel Builder, including its authentication method, sending rate limits (throttling), and payload. Can test a new custom channel with Channel Builder, and list, fetch, update, or delete existing custom channels. Where: "Intents".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Use Channel Operation to look up your existing channel configurations and their settings.

+++

<!-- ai-section-version: 1 | source-hash: aad4c6b0 -->
