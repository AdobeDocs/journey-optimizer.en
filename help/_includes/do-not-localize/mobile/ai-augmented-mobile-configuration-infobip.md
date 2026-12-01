---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to configure Infobip as your provider in Adobe Journey Optimizer by setting up SMS API credentials, and how to enable RCS messaging with Infobip through the Custom SMS Provider feature.

**Intents:**

* Create SMS API credentials with Infobip as the SMS vendor from the API Credentials menu (Administration > Channels).
* Enable Fuzzy Opt-out to detect messages resembling opt-out keywords, and customize the confirmation reply in the Fuzzy Auto Reply field.
* Select Use custom dataset for inbound to route the inbound SMS of a credential to a pre-created dataset chosen from the dropdown.
* Edit or delete existing Infobip API credentials from the API Credentials menu.
* Test and verify SMS API credentials with Verify SMS connection, by sending a sample message to a designated device with the Number and Message fields.
* Enable RCS messaging with Infobip by registering your business for RCS via Infobip, creating an SMS webhook and creating an API credential with Custom as the SMS vendor.

**Glossary:**

* **Fuzzy Opt-out** *(product-specific)*: Identifies SMS messages that indicate a user wants to unsubscribe, even if the message does not exactly match a defined opt-out keyword. It can detect common opt-out phrases and certain offensive terms.
* **Fuzzy Auto Reply:** The field where you customize the confirmation reply when Fuzzy Opt-out is enabled.
* **Validity Period:** The message validity period, entered in hours. In the event that messages cannot be delivered within this timeframe, the system will make additional attempts to resend them. The default validity period is set to 48 hours.
* **Principal Entity ID:** Your assigned DLT principal entity ID.
* **Content Template ID:** Your registered DLT content template ID.
* **Callback Data:** The additional client data that will be sent on the Notify URL.
* **Inbound Number:** Your unique inbound number. It allows you to use the same API credentials across different sandboxes, each with its own inbound number.

**Guardrails:**

* The dataset selected with Use custom dataset for inbound must have the XDM ExperienceEvent schema and include at least the field groups Adobe CJM ExperienceEvent - Message interaction details, Adobe CJM ExperienceEvent - Message Execution Details and Adobe CJM ExperienceEvent - Message Profile Details.
* The schema and dataset selected with Use custom dataset for inbound must be enabled for Profile.
* When you verify the SMS connection, the message must be structured to align with the provider's payload format.
* To enable RCS messaging with Infobip, new API credentials must be configured via a Custom SMS Provider. Existing Infobip SMS credentials are not compatible, as RCS requires a distinct payload format.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Mobile message — variants: SMS

**FAQ:**

* **Where do I find the API base URL and API key for Infobip?** Access your web interface homepage or the API key management page. For regional or alternate domain endpoints, for example `api-ny2.infobip.com`, specify the complete base URL and verify your authorization token with Infobip support.
* **What is the default validity period of Infobip messages?** The default validity period is set to 48 hours.
* **Can I use the same Infobip API credentials in different sandboxes?** Yes. The Inbound Number field allows you to use the same API credentials across different sandboxes, each with its own inbound number.
* **Can I use my existing Infobip SMS credentials to send RCS messages?** No. Existing Infobip SMS credentials are not compatible, as RCS requires a distinct payload format. New API credentials must be configured via a Custom SMS Provider.
* **How do I test my Infobip SMS API credentials?** Select Verify SMS connection from your existing API credentials, fill in the Number and Message fields and select Verify connection to send a sample message to a designated device.

**Related pages:**

* To create the webhook: [Create Webhook](/help/using/mobile/mobile-webhook.md)
* To create a channel configuration for SMS and MMS messages or for RCS messages: [Create Channel configuration](/help/using/mobile/mobile-configuration-surface.md)
* To create a journey or a campaign with the Mobile message channel: [Create Journey or Campaign with SMS channel action](/help/using/mobile/create-mobile-message.md)
* To use a custom dataset for inbound SMS: [Learn more about using a custom dataset for inbound keywords](/help/using/mobile/custom-dataset-inbound-keywords.md)
* To configure the SMS webhook and API credential for RCS messaging with Infobip: [Custom SMS Provider](/help/using/mobile/mobile-configuration-custom.md)

**Personas:**

* **admin:** Can create SMS API credentials with Infobip as the SMS vendor from the API Credentials menu in Administration > Channels. Can set the Name, API base URL and API key, Principal Entity ID, Content Template ID, Validity Period, Callback Data and Inbound Number fields. Can enable Fuzzy Opt-out, select Use custom dataset for inbound, and edit or delete existing API credentials. Can test SMS API credentials with Verify SMS connection by sending a sample message to a designated device. The page states that existing Infobip SMS credentials are not compatible with RCS, as RCS requires a distinct payload format. Where: "Configure API credentials for SMS".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** In the left rail, browse to Administration > Channels, select the API Credentials menu and select Create new API credentials.
* **Next:** After creating the Infobip API credential, as the next step of the Infobip setup: [Create Webhook](/help/using/mobile/mobile-webhook.md); After creating the webhook, to create a channel configuration for SMS and MMS messages: [Create Channel configuration](/help/using/mobile/mobile-configuration-surface.md)

+++

<!-- ai-section-version: 1 | source-hash: 09e32f53 -->
