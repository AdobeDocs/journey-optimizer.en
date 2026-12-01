---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The page explains how to configure a custom messaging provider in Journey Optimizer by creating SMS API credentials with the SMS vendor set to Custom, choosing an authentication type, and setting headers, a Provider Payload, and inbound settings.

**Intents:**

* Create SMS API credentials for a custom provider from Administration > Channels, in the API Credentials menu under SMS settings, with the SMS vendor set to Custom.
* Select an Auth Type and complete the fields of the chosen authentication method, such as API key, MAC authentication, OAuth authentication, or JWT authentication.
* Enable mTLS support, or use mTLS only by selecting No Authentication from the Auth Type drop-down and enabling mTLS support.
* Add HTTP header parameters and a Provider Payload for the request messages sent to the external service.
* Route the inbound SMS of an API credential to a pre-created dataset with Use custom dataset for inbound.
* Edit, delete, or verify existing API credentials, using Verify SMS connection to send a sample message to a designated device.

**Glossary:**

* **Custom provider** *(product-specific)*: A messaging provider you integrate and configure yourself in Journey Optimizer, offering flexibility beyond the default options (Sinch, Twilio, and Infobip).
* **Channel Type** *(product-specific)*: Optional API credential field that indicates which mobile channel the credential represents: SMS, RCS, or MMS.
* **mTLS support** *(product-specific)*: Option that ensures that both the client and server authenticate each other before establishing a secure connection.
* **Provider Payload** *(product-specific)*: The payload you add to validate and customize your request payloads. For RCS messages, this payload is later used during content design.
* **Use custom dataset for inbound** *(product-specific)*: Option that routes the inbound SMS of the API credential to a pre-created dataset you choose from the dropdown.
* **API Secret Key** (MAC authentication): The key provided by your SMS provider that is used to generate the MAC (Message Authentication Code) for secure communication.
* **OAuth Body** (OAuth authentication): The OAuth request body in JSON format, including parameters such as `grant_type`, `client_id`, and `client_secret`.
* **API Token** (JWT authentication): The secret key used to sign the JWT. Journey Optimizer uses it as an HS256 (HMAC-SHA256) shared secret.
* **JWT Payload** (JWT authentication): The JSON payload containing the claims required for JWT, such as the issuer, subject, audience, and expiration.
* **Verify SMS connection** *(product-specific)*: Available from existing API credentials, it tests and verifies SMS API credentials by sending a sample message to a designated device.

**Guardrails:**

* The Content-Type and Charset header fields are set by default and cannot be deleted, though you can edit the default Content-Type value.
* You can add up to 10 custom header parameters.
* mTLS applies only to the SMS provider (message sending) endpoint. The OAuth token endpoint must not use mTLS; ensure mTLS is disabled on the token endpoint before testing.
* When you use mTLS support, configure your SMS send endpoint to trust the Adobe Experience Platform certificate authority chain by downloading the public certificate from the MTLS Public Certificate API and adding it to your server trust store (expected client CN: `ajo-sms.aep-mtls.adobe.com`). Otherwise, Journey Optimizer omits the client certificate and SMS delivery fails.
* When configuring a custom SMS provider with Basic or Bearer authentication, you must include the `authOption` parameter in the JSON payload. In addition, the Provider Payload must reference the template variables `{{fromNumber}}`, `{{toNumber}}`, and `{{message}}`.
* For Use custom dataset for inbound, the dataset schema must be XDM ExperienceEvent and include at least the field groups Adobe CJM ExperienceEvent - Message interaction details, Adobe CJM ExperienceEvent - Message Execution Details, and Adobe CJM ExperienceEvent - Message Profile Details. The schema and dataset must be enabled for Profile.
* When verifying the SMS connection, the message must be structured to align with the provider's payload format.
* For JWT authentication, the API Token must be at least 32 bytes.
* JWT authentication supports only the HS256 signing algorithm. RS256 and PEM private keys are not supported for signing. The PEM format applies only to mTLS client certificates.

**Terminology:**

* Canonical name: Mobile message — variants: SMS
* Canonical name: Custom provider — variants: custom messaging provider, custom SMS provider, custom SMS connector
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Experience Data Model — Acronym: XDM
* Canonical name: Message Authentication Code — Acronym: MAC
* Canonical name: HMAC-SHA256 — Acronym: HS256

**FAQ:**

* **Which providers are the default options, beyond which a custom provider can be configured?** Sinch, Twilio, and Infobip.
* **How do I use mTLS only?** Select No Authentication from the Auth Type drop-down and then enable mTLS support.
* **Can I delete the Content-Type header?** No. The Content-Type and Charset header fields are set by default and cannot be deleted, though you can edit the default Content-Type value.
* **Does Journey Optimizer refresh OAuth tokens?** Yes. Journey Optimizer refreshes OAuth tokens dynamically upon expiry for the custom SMS connector.
* **Which signing algorithm does JWT authentication support?** Only HS256. RS256 and PEM private keys are not supported for signing.
* **How do I test my SMS API credentials?** Select Verify SMS connection from your existing API credentials, fill in the Number and Message fields, and select Verify connection.
* **Which helper functions can the Provider Payload use?** The Provider Payload supports Adobe Journey Optimizer personalization helper functions, including `encode64`.

**Best practices:**

* Always create and maintain separate agent configurations for each sandbox (production, development, etc.) to prevent cross-environment webhook response issues. Do not reuse the same API credentials, webhooks, or provider callback URLs (including RCS agents) across sandboxes.

**Related pages:**

* To create the webhook when configuring a custom provider: Create Webhook (mobile/mobile-webhook.md)
* To create the channel configuration when configuring a custom provider: Create Channel configuration (mobile/mobile-configuration-surface.md)
* To create the journey or campaign that sends the message: Create Journey or Campaign with SMS channel action (mobile/create-mobile-message.md)
* For how the Provider Payload is used for RCS messages: content design (mobile/create-mobile-message.md)
* For using a custom dataset for inbound keywords: Learn more about using a custom dataset for inbound keywords (mobile/custom-dataset-inbound-keywords.md)
* For the helper functions supported in the Provider Payload: personalization helper functions (personalization/functions/string.md)

**Personas:**

* **admin:** Can create SMS API credentials with the SMS vendor set to Custom, from the API Credentials menu under SMS settings. Can select an Auth Type and complete the fields of the chosen authentication method. Can enable mTLS support, or use mTLS only by selecting No Authentication and enabling mTLS support. Can add up to 10 custom header parameters in the Headers section. Can route the inbound SMS of the credential to a pre-created dataset with Use custom dataset for inbound. Can edit, delete, or verify existing API credentials with Verify SMS connection. The page states that the OAuth token endpoint must not use mTLS. Where: "Create your API credential".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** In Administration > Channels, select the API Credentials menu under SMS settings, then select Create new API credentials.
* **Next:** After creating your API credential when configuring a custom provider: Create Webhook (mobile/mobile-webhook.md); After creating the webhook when configuring a custom provider: Create Channel configuration (mobile/mobile-configuration-surface.md)

+++

<!-- ai-section-version: 1 | source-hash: f6fc03aa -->
