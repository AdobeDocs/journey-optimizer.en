---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Coworker offers two skills for channels in Adobe Journey Optimizer: Channel Operation to view and inspect existing channel configurations, and Channel Builder to create, test and manage custom outbound channels by chatting with Coworker.

**Intents:**

* List and search channel configurations by name, status or channel type with Channel Operation.
* Inspect the full details of a channel configuration, such as sender and reply-to addresses, subdomains, IP pools and unsubscribe settings.
* Review the resources referenced by channel configurations, such as push credentials, email subdomains, IP pools, SMS credentials and WhatsApp credentials.
* Create a custom channel with Channel Builder through a guided manual setup, from a curl command, or from an API document link.
* Configure the authentication, throttling and payload of a custom channel, then test it before using it in a campaign or journey.
* List, fetch, update or delete existing custom channels.

**Glossary:**

* **Coworker** *(product-specific)*: brings natural-language tools into Adobe Journey Optimizer to help you inspect and set up channels.
* **Channel Operation** *(product-specific)*: a Coworker skill to view, list, search and inspect Journey Optimizer channel configurations (presets) and credentials for standard channels such as email, mobile message, push, direct mail, in-app and web. It also covers push credentials and app IDs, email subdomains, SMS credentials, WhatsApp credentials, file routings, LINE channel settings and the Live Activity registry.
* **Channel Builder** *(product-specific)*: a Coworker skill that helps administrators manage custom outbound channels in Journey Optimizer by chatting with Coworker. It guides you through the required setup steps: channel configuration, authentication, throttling and payload definition.
* **API document link** *(product-specific)*: an OpenAPI/Swagger spec or an API reference page, used by Channel Builder as a starting point to create a custom channel.

**Guardrails:**

* Channel Operation is read-only. It does not create, update or delete channel configurations.
* Channel Operation is intended for standard channel configurations (presets). To manage custom outbound channels, use Channel Builder.
* Channel Builder is intended for custom outbound channels only. To inspect standard channel configurations such as email, mobile message, push or web, use Channel Operation.

**Prerequisites and permissions:**

* Channel Operation: access to Coworker. Channel Operation is available to all customers who have access to Coworker.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer.
* Channel configuration = channel preset (the page writes "channel configurations (presets)" and uses "channel presets" in a sample prompt).
* Custom channel = custom outbound channel.
* Mobile message: channel name; variant: SMS (the page keeps SMS for SMS credentials and an SMS provider).
* Channel configuration status labels used for filtering: draft, active, archived, deactivated.
* Do not confuse: "Channel Operation" ≠ "Channel Builder": two separate Coworker skills.

**FAQ:**

* **Can Channel Operation change a channel configuration?** No. Channel Operation is read-only: it does not create, update or delete channel configurations.
* **Are the Channel Operation tools available elsewhere?** The same read-only channel configuration tools are also available through the Journey Optimizer MCP server.
* **Who can use Channel Operation?** It is available to all customers who have access to Coworker.
* **How can I start creating a custom channel with Channel Builder?** Through a guided manual setup, from a curl command, or from an API document link (an OpenAPI/Swagger spec or an API reference page).
* **What happens when I test the connection of a custom channel?** Coworker asks which payload scenario to run before it executes the test.
* **Who is Channel Builder designed for?** Channel Builder is designed for the administrator persona.

**Examples:**

* Channel Operation, list and search: "What channel presets are available in my sandbox?", "Show me all my email channel configurations.", "Do I have any WhatsApp configurations set up?"
* Channel Operation, inspect: "What sender address and reply-to are configured for my marketing email configuration?"
* Channel Operation, supporting resources: "Which IP pools are used by my email channel configurations?"
* Channel Operation, audit: "How many channel configurations do I have across all channels?", "Which channel configurations are missing or incomplete?"
* Channel Builder, create: "Help me create a new custom channel for my SMS provider.", "Create a custom channel from this curl command.", "Create a custom channel from this API reference: [link]."
* Channel Builder, authentication and payload: "What authentication does my custom channel need?", "Define the payload for my custom channel."
* Channel Builder, test and manage: "Test my new custom channel.", "List my custom channels.", "Update the throttling settings of my [channel name] custom channel."

**Related pages:**

* For an overview of Coworker skills across Journeys, Loyalty, Content Management, Decisioning and Channels in Journey Optimizer: [Coworker skills for Journey Optimizer](/help/using/start/ai-features.md)
* For the same read-only channel configuration tools through the Journey Optimizer MCP server: [Journey Optimizer MCP server](/help/using/integrations/ajo-mcp.md)
* To learn more about custom channels: [Get started with custom channels](/help/using/custom-channel/get-started-custom-channel.md)
* For more details on the manual steps to create a custom channel: [Create a custom channel](/help/using/custom-channel/create-custom-channel.md)
* For more details on custom channel authentication: [Configure OAuth 2.0 authentication](/help/using/custom-channel/custom-channel-oauth2.md)
* For more details on testing a custom channel: [Test your custom channel experience](/help/using/custom-channel/test-custom-channel.md)

**Personas:**

* **admin:** Can create, test, update, list, fetch and delete custom outbound channels with Channel Builder, including channel configuration, authentication, throttling and payload definition. The page states that Channel Builder is intended for custom outbound channels only. Where: "Channel Builder".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Provide a curl command or an API document link to Coworker, and let it guide you through the custom channel setup.
* **Next:** For more details on the manual steps to create a custom channel: [Create a custom channel](/help/using/custom-channel/create-custom-channel.md); For more details on testing a custom channel before using it in a campaign or journey: [Test your custom channel experience](/help/using/custom-channel/test-custom-channel.md)

+++

<!-- ai-section-version: 1 | source-hash: c323faa7 -->
