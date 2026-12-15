---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create and configure a feedback webhook that sends real-time status updates for messages sent through transactional API triggered campaigns to your systems, and describes the payload it sends.

**Intents:**

* Manage webhook configurations from the Administration / Channels / Feedback webhook settings menu.
* Create a feedback webhook by entering a Webhook Name, selecting the Channels (Email and/or Mobile) and providing the HTTPS endpoint in Webhook URL, in the Basic Configuration section.
* Select No Authentication or JWT Authentication in the Authentication section, and configure additional custom headers to be sent with each webhook request in the Header Parameters section.
* Edit a webhook at any time by opening it from the inventory and selecting the Edit button.
* Read the payload that Journey Optimizer sends to the configured endpoint after a message execution.
* Enable a feedback webhook when configuring a transactional API triggered campaign audience.

**Glossary:**

* **Feedback webhook** *(product-specific)*: A configuration that lets you receive real-time status updates for messages sent through transactional API triggered campaigns, delivering outcomes directly to your systems for monitoring, logging, and automated processing.
* **No Authentication**: Authentication method of a feedback webhook with which no authentication headers are added.
* **JWT Authentication**: Authentication method of a feedback webhook to select when your endpoint requires JWT authentication; you provide the required details.
* **`messageExecution.campaignType`**: Payload field that gives the type of campaign: `Scheduled` or `ApiTriggered`.
* **`messageDeliveryFeedback.encoding`**: Payload field that gives the SMS encoding reported by the provider, such as `GSM` or `UNICODE`.
* **`messageDeliveryFeedback.numberOfMessageParts`**: Payload field that gives the number of SMS parts (segments) the message was split into, sent as a string.
* **`messageDeliveryFeedback.deliveryTimestamp`**: Payload field that gives the provider-reported event time in ISO-8601 format.
* **`requestId`**: Unique identifier included in every incoming request and sent back to the webhook.

**Guardrails:**

* Only one webhook configuration per Organization + sandbox combination is allowed (hard limit).
* The `encoding`, `numberOfMessageParts`, and `deliveryTimestamp` fields are currently populated only for the Sinch SMS provider.
* Payload fields without a value are sent as `null`.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: API triggered campaigns — variants: API-triggered campaigns

**FAQ:**

* **How many feedback webhook configurations can I create?** Only one webhook configuration per Organization + sandbox combination is allowed.
* **Which events can a feedback webhook capture?** Sent, Delivered, Bounce, and Errors.
* **Can I edit a feedback webhook after it is created?** Yes. You can edit a webhook at any time: open it from the inventory, then select the Edit button.
* **When are the `encoding`, `numberOfMessageParts`, and `deliveryTimestamp` fields populated?** They are currently populated only for the Sinch SMS provider. Fields without a value are sent as `null`.
* **How do I use a feedback webhook once it is created?** You can enable it when configuring a transactional API triggered campaign audience.
* **Where are the message feedback event fields, such as `messageExclusion`, defined?** In the Adobe Journey Optimizer Schema Reference.

**Examples:**

* Email sample payload (feedback webhook): `channel` is `email`, `eventType` is `message.feedback`, `messageExecution.campaignType` is `ApiTriggered`, `feedbackStatus.value` is `bounce`, and `messageFailure` has `category` `sync`, `type` `Ignored`, `code` `25` and `reason` `Admin Failure`; `encoding`, `numberOfMessageParts` and `deliveryTimestamp` are `null`.
* SMS sample payload (feedback webhook, SMS message sent through Sinch): `channel` is `sms`, `feedbackStatus.value` is `delivered`, `encoding` is `GSM`, `numberOfMessageParts` is `"2"`, and `deliveryTimestamp` is `2026-10-06T18:22:41.512Z`.

**Related pages:**

* To enable a feedback webhook when configuring a transactional API triggered campaign audience: [Enable webhooks](/help/using/campaigns/api-triggered-campaign-audience.md)

**Personas:**

* **admin:** Can create a feedback webhook in the Feedback webhook settings menu, with a Webhook Name, Channels (Email and/or Mobile) and an HTTPS Webhook URL. Can select No Authentication or JWT Authentication in the Authentication section. Can configure additional custom headers to be sent with each webhook request in the Header Parameters section. Can edit a webhook at any time by opening it from the inventory and selecting the Edit button. The page states that only one webhook configuration per Organization + sandbox combination is allowed. Where: "Create a feedback webhook".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Navigate to Administration / Channels / Feedback webhook settings and select Create Feedback Webhook.
* **Next:** Once a feedback webhook has been created, enable it when configuring a transactional API triggered campaign audience: [Enable webhooks](/help/using/campaigns/api-triggered-campaign-audience.md)

+++

<!-- ai-section-version: 1 | source-hash: c968107f -->
