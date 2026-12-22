---
solution: Journey Optimizer
product: journey optimizer
title: Coworker for channels
description: Discover the CX Enterprise Coworker skills available for inspecting channel configurations and creating custom channels in Adobe Journey Optimizer, with sample prompts.
feature: Channel Configuration
topic: Artificial Intelligence
role: Admin
level: Beginner
mini-toc-levels: 1
exl-id: 24bdb491-699d-40be-aa4a-3cc91fbd4750
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
subfeature_v2:
  - id: dcce7166-436e-4b78-aa5f-c7012ff3a9e3
    internal-label: Custom Channels
---

# Coworker for channels {#channels-coworker-skills}

>[!BEGINSHADEBOX]

**On this page:** See what Coworker can do for your channels, with prompts to try for each skill.

>[!ENDSHADEBOX]

Ask Coworker about your channel configurations, and check their sender domains, IP pools, and other settings before you use them in a journey or campaign. To connect a new messaging provider, Coworker guides you through creating and testing a custom channel. New to Coworker? Start with [Use Coworker in Journey Optimizer](../start/coworker.md).

| Skill | What it does |
| --- | --- |
| [Channel Operation](#channel-operation) | Lists and inspects your channel configurations and their credentials, without changing them. |
| [Channel Builder](#channel-builder) | Creates, tests, and manages custom outbound channels. |

## Channel Operation {#channel-operation}

Look up your Journey Optimizer channel configurations (presets) and credentials for standard channels such as email, mobile message, push, direct mail, in-app, and web. Channel Operation also covers the related credentials and resources: push credentials and app IDs, email subdomains, SMS credentials, WhatsApp credentials, file routings, LINE channel settings, and the Live Activity registry.

| You want to | Ask Coworker |
| --- | --- |
| List your channel configurations | *What channel presets are available in my sandbox?* |
| Find the configurations of a channel | *Show me all my email channel configurations.* |
| Check whether a channel is set up | *Do I have any WhatsApp configurations set up?* |
| Inspect a configuration | *What sender address and reply-to are configured for my marketing email configuration?* |
| Review supporting resources | *Which IP pools are used by my email channel configurations?* |
| Audit your channel setup | *Which channel configurations are missing or incomplete?* |

>[!BEGINSHADEBOX]

**Good to know:**

* Channel Operation is read-only. It does not create, update, or delete channel configurations.
* Channel Operation is intended for standard channel configurations (presets). To manage custom outbound channels, use [Channel Builder](#channel-builder).
* You can filter channel configurations by name, status (draft, active, archived, deactivated), or channel type.
* Channel Operation is available to all customers who have access to Coworker. The same read-only channel configuration tools are also available through the [Journey Optimizer MCP server](../integrations/ajo-mcp.md).
* For the manual steps, see [Monitor channel configurations](../configuration/channel-surfaces.md#monitor-channel-surfaces), [Configure email settings](../email/email-settings.md), and [Get started with channels configuration](../configuration/get-started-configuration.md).

>[!ENDSHADEBOX]

## Channel Builder {#channel-builder}

Chat with Coworker to create, test, update, list, fetch, and delete custom outbound channels, through a guided manual setup, from a curl command, or from an API document link (an OpenAPI/Swagger spec or an API reference page). Coworker guides you through the required setup steps: channel configuration, authentication, throttling, and payload definition. To learn more about custom channels, see [Get started with custom channels](../custom-channel/get-started-custom-channel.md).

| You want to | Ask Coworker |
| --- | --- |
| Create a channel for your provider | *Help me create a new custom channel for my SMS provider.* |
| Start from a curl command | *Create a custom channel from this curl command.* |
| Start from an API reference | *Create a custom channel from this API reference: [link].* |
| Set up authentication | *What authentication does my custom channel need?* |
| Define the payload | *Define the payload for my custom channel.* |
| Test the channel | *Test my new custom channel.* |
| List your custom channels | *List my custom channels.* |
| Change the throttling | *Update the throttling settings of my [channel name] custom channel.* |

>[!BEGINSHADEBOX]

**Good to know:**

* Channel Builder is intended for custom outbound channels only. To inspect standard channel configurations such as email, mobile message, push, or web, use [Channel Operation](#channel-operation).
* Channel Builder is designed for the administrator persona.
* When you test the connection, Coworker asks which payload scenario to run before it executes the test.
* For the manual steps, see [Create a custom channel](../custom-channel/create-custom-channel.md), [Access and manage custom channels](../custom-channel/create-custom-channel.md#access-channel-builder), [Configure OAuth 2.0 authentication](../custom-channel/custom-channel-oauth2.md), and [Test your custom channel experience](../custom-channel/test-custom-channel.md).

>[!ENDSHADEBOX]

{{$include /help/_includes/do-not-localize/channels/ai-augmented-channels-coworker-skills.md}}
