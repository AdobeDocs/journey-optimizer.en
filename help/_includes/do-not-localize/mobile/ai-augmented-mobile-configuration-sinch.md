---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to configure Sinch as your provider in Journey Optimizer by setting up separate API credentials for SMS, MMS, and RCS messages.

**Intents:**

* Create Sinch API credentials for SMS from Administration > Channels > SMS Settings > API Credentials, with the SMS vendor set to Sinch.
* Create Sinch API credentials for MMS, with the SMS vendor set to Sinch MMS, a Project ID, an App ID and an API Token.
* Create Sinch API credentials for RCS, with the SMS vendor set to Sinch RCS, a Project ID, an App ID, an API Token, a Service Plan ID and an SMS API Token.
* Route the inbound SMS of an SMS API credential to a pre-created dataset with Use custom dataset for inbound.
* Test and verify SMS API credentials by sending a sample message to a designated device with Verify SMS connection.
* Edit existing API credentials with Edit, or delete them with the bin icon in the API Credentials menu.

**Glossary:**

* **Service ID and API Token:** The Sinch credentials of an SMS API credential, found under the SMS tab of the APIs page. *(product-specific)*
* **Inbound Number:** The field of an SMS API credential where you add your unique inbound number or short code. It allows you to use the same API credentials across different sandboxes, each with its own inbound number or short code. *(product-specific)*
* **Override URL:** The field of an SMS API credential where you enter your custom URL to replace the default endpoints for SMS delivery reports, feedback data, inbound messages or event notifications. Sinch sends all relevant updates to this URL instead of the predefined ones. *(product-specific)*
* **Project ID and App ID (Sinch MMS):** Values gathered from the Conversation API Overview page of your Sinch project on your Sinch Dashboard. *(product-specific)*
* **API Token (Sinch MMS):** A Base64 API Token generated from the Access keys of your Sinch Project. *(product-specific)*
* **Use custom dataset for inbound:** For SMS API credentials, routes the inbound SMS of the credential to a pre-created dataset chosen from the dropdown. For RCS API credentials, an optional setting that stores inbound RCS messages in a custom dataset. *(product-specific)*
* **API rate limit (requests per second):** For RCS API credentials, caps the maximum number of API calls per second. Use your provider's recommended value to avoid throttling, or leave it at 0 for unlimited requests. *(product-specific)*
* **Verify SMS connection:** Available from existing SMS API credentials, tests and verifies the SMS API credentials by sending a sample message to a designated device, using the Number and Message fields and Verify connection. *(product-specific)*

**Guardrails:**

* MMS setup is only for outbound delivery of the MMS message. Tracking and responding to inbound messages are handled by the SMS configuration.
* Native RCS authoring requires Sinch RCS. Twilio, Infobip, and other providers must use a custom provider integration.
* The message sent with Verify SMS connection must be structured to align with the provider's payload format.

**Prerequisites and permissions:**

* Along with MMS setup, you also need to create Sinch API credentials specifically for tracking inbound messages and managing consent requests.
* For Use custom dataset for inbound in SMS API credentials, the dataset schema must be XDM ExperienceEvent and include at least these field groups: Adobe CJM ExperienceEvent - Message interaction details, Adobe CJM ExperienceEvent - Message Execution Details, and Adobe CJM ExperienceEvent - Message Profile Details. The schema and dataset must be enabled for Profile.

**Terminology:**

* Canonical name: Rich Communication Services — Acronym: RCS — variants: RCS messages, RCS messaging
* Canonical name: Multimedia messaging — Acronym: MMS — variants: MMS message
* Do not confuse: "Sinch" (SMS vendor of the SMS API credentials) ≠ "Sinch MMS" (SMS vendor of the MMS API credentials) ≠ "Sinch RCS" (SMS vendor of the RCS API credentials).

**FAQ:**

* **Does the Sinch MMS configuration handle inbound messages?** No. Tracking and responding to inbound messages are handled by the SMS configuration; MMS setup is only for outbound delivery of the MMS message.
* **Can I use the same Sinch SMS API credentials across different sandboxes?** Yes. The Inbound Number field of the SMS API credentials allows you to use the same API credentials across different sandboxes, each with its own inbound number or short code.
* **What happens when a profile's device does not support RCS?** Messages automatically fall back to SMS when the profile's device does not support RCS or is temporarily unreachable via RCS.
* **Can I author RCS messages natively with Twilio or Infobip?** No. Native RCS authoring requires Sinch RCS; Twilio, Infobip, and other providers must use a custom provider integration.
* **How do I test my SMS API credentials?** Select Verify SMS connection from your existing API credentials, fill in the Number and Message fields and select Verify connection. The message must be structured to align with the provider's payload format.
* **Which value do I set for the API rate limit of RCS API credentials?** Use your provider's recommended value to avoid throttling, or leave it at 0 for unlimited requests.

**Related pages:**

* To create the webhook after creating the API credential: [Create Webhook](/help/using/mobile/mobile-webhook.md)
* To create the channel configuration after creating the API credential: [Create Channel configuration](/help/using/mobile/mobile-configuration-surface.md)
* To create the journey or campaign that sends the message: [Create Journey or Campaign with SMS channel action](/help/using/mobile/create-mobile-message.md)
* To use a custom dataset for inbound messages: [Learn more about using a custom dataset for inbound keywords](/help/using/mobile/custom-dataset-inbound-keywords.md)
* To send RCS through Twilio, Infobip, or other providers: [custom provider integration](/help/using/mobile/mobile-configuration-custom.md)

**Personas:**

* **admin:** Can create Sinch API credentials for SMS, MMS and RCS from Administration > Channels > SMS Settings > API Credentials. Can add a unique inbound number or short code in Inbound Number to use the same API credentials across different sandboxes. Can select Use custom dataset for inbound to route the inbound SMS of an SMS API credential to a pre-created dataset. Can set the API rate limit (requests per second) of RCS API credentials, or leave it at 0 for unlimited requests. Can select Verify SMS connection to test and verify SMS API credentials by sending a sample message to a designated device. Can edit existing API credentials with Edit, or delete them with the bin icon in the API Credentials menu. The page states that MMS setup is only for outbound delivery, and tracking and responding to inbound messages are handled by the SMS configuration. Where: "Configure API credentials for SMS".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** In the left rail, browse to Administration > Channels > SMS Settings, select the API Credentials menu and select the Create new API credentials button.
* **Next:** After creating and configuring your API credential, create your webhook: [Create Webhook](/help/using/mobile/mobile-webhook.md); After creating and configuring your API credential, create a channel configuration: [Create Channel configuration](/help/using/mobile/mobile-configuration-surface.md)

+++

<!-- ai-section-version: 1 | source-hash: c8ba3fe6 -->
