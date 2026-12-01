---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to integrate Twilio with Adobe Journey Optimizer by creating API credentials, so that you can deliver Mobile messages to your profiles as part of your journeys and campaigns, and how to configure RCS with Twilio through the Custom SMS Provider feature.

**Intents:**

* Create SMS API credentials with Twilio as the SMS vendor from Administration > Channels > SMS Settings > API Credentials, with the Create new API credentials button.
* Enter the Name, Account SID, Auth Token, Message SID and Inbound Number of a Twilio API credential.
* Route the inbound SMS of a Twilio API credential to a pre-created dataset with Use custom dataset for inbound.
* Delete API credentials with the bin icon in the API Credentials menu, or modify existing API credentials with the Edit option.
* Test and verify SMS API credentials with Verify SMS connection, by filling in the Number and Message fields and selecting Verify connection.
* Configure RCS with Twilio by registering for RCS Messaging in Twilio, creating an SMS Webhook, and creating an API credential using Custom as SMS vendor.

**Glossary:**

* **Message SID:** The unique identifier assigned to every message created by Twilio's API.
* **Inbound Number:** Your unique inbound number, added to a Twilio API credential. It allows you to use the same API credentials across different sandboxes, each with its own inbound number.
* **Use custom dataset for inbound:** A setting of an API credential that routes the inbound SMS of that credential to a pre-created dataset you choose from the dropdown. *(product-specific)*
* **Verify SMS connection:** Tests and verifies existing SMS API credentials by sending a sample message to a designated device. *(product-specific)*
* **RCS messaging:** Supported in Adobe Journey Optimizer through Twilio using the Custom SMS Provider feature. It enables the delivery of rich, interactive messages via verified business profiles, incorporating elements such as carousels, buttons, and multimedia content.

**Guardrails:**

* With Use custom dataset for inbound, the dataset schema must be XDM ExperienceEvent and include at least these field groups: Adobe CJM ExperienceEvent - Message interaction details, Adobe CJM ExperienceEvent - Message Execution Details, and Adobe CJM ExperienceEvent - Message Profile Details.
* With Use custom dataset for inbound, the schema and dataset must be enabled for Profile.
* With Verify SMS connection, the message must be structured to align with the provider's payload format.
* To enable RCS messaging with Twilio, new API credentials must be configured via a Custom SMS Provider. Existing Twilio SMS credentials are not compatible, as RCS requires a distinct payload format.
* For RCS with Twilio, the SMS Webhook must be properly linked to your Twilio setup for two-way communication.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Mobile message — variants: SMS
* Canonical name: Experience Data Model — Acronym: XDM

**FAQ:**

* **Where do I find the Account SID and Auth Token for a Twilio API credential?** In the Account Info pane of your Twilio Console Dashboard page.
* **Can I use the same Twilio API credentials in different sandboxes?** Yes. Adding your unique inbound number in Inbound Number allows you to use the same API credentials across different sandboxes, each with its own inbound number.
* **How do I test my SMS API credentials?** Select Verify SMS connection from your existing API credentials, fill in the Number and Message fields, and select Verify connection. A sample message is sent to a designated device.
* **Can I use my existing Twilio SMS credentials for RCS?** No. Existing Twilio SMS credentials are not compatible, as RCS requires a distinct payload format. Define new API credentials specifically for RCS using "Custom" as the SMS vendor.
* **Which endpoint settings does the RCS API credential use?** Use the appropriate RCS endpoint authentication method, base URL, and headers.
* **What do I create after the API credential?** A channel configuration: for SMS and MMS messages after the Twilio API credential, and for your RCS messages after the RCS API credential.

**Related pages:**

* To create the webhook as part of the Twilio configuration steps: Create Webhook (mobile/mobile-webhook.md)
* To create the channel configuration after creating and configuring your API credential: Create Channel configuration (mobile/mobile-configuration-surface.md)
* To create a journey or a campaign after the configuration steps: Create Journey or Campaign with SMS channel action (mobile/create-mobile-message.md)
* To use a custom dataset for inbound keywords: Learn more about using a custom dataset for inbound keywords (mobile/custom-dataset-inbound-keywords.md)
* For the feature used to support RCS messaging through Twilio: Custom SMS Provider (mobile/mobile-configuration-custom.md)
* To configure the SMS Webhook that receives incoming RCS message responses or delivery updates: Configure an SMS Webhook (mobile/mobile-configuration-custom.md)
* To define new API credentials for RCS using Custom as the SMS vendor: define new API credentials (mobile/mobile-configuration-custom.md)

**Personas:**

* **admin:** Can create SMS API credentials with Twilio as the SMS vendor from Administration > Channels > SMS Settings, in the API Credentials menu. Can enter the Name, Account SID, Auth Token, Message SID and Inbound Number of the API credential. Can select Use custom dataset for inbound to route the inbound SMS of this credential to a pre-created dataset. Can delete API credentials with the bin icon, or modify them with the Edit option. Can test and verify SMS API credentials with Verify SMS connection by filling in the Number and Message fields. The page states that the schema and dataset must be enabled for Profile. Where: "Configure API credential for SMS/RCS/MMS".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** In the left rail, browse to Administration > Channels > SMS Settings and select the API Credentials menu.
* **Next:** After you create the API credential, as the next step to configure Twilio as your SMS provider: Create Webhook (mobile/mobile-webhook.md); After creating and configuring your API credential, to create a channel configuration for SMS and MMS messages: Create Channel configuration (mobile/mobile-configuration-surface.md)

+++

<!-- ai-section-version: 1 | source-hash: 118a94e3 -->
