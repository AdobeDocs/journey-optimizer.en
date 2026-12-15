---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** With Adobe Campaign Classic v7 or Campaign v8, a specific custom action lets journeys send emails, push notifications and mobile messages using Adobe Campaign Transactional Messaging capabilities.

**Intents:**

* Request the activation of the connection between the Journey Optimizer and Adobe Campaign environments.
* Build the JSON payload corresponding to each Campaign transactional message, with the channel, eventType, recipient field and ctx properties.
* Create a Campaign action by selecting Adobe Campaign Classic in the Action type field, pasting the JSON payload in the Payload field and setting each field as static or variable.
* Update an existing Campaign v7/v8 custom action, for example when the Real-Time (RT) endpoint changes after initial setup, by editing the URL field and selecting Test to validate the connection to the new endpoint before saving.

**Glossary:**

* **Campaign action activity** *(product-specific)*: the activity available in the journey designer palette for each Campaign action configured.
* **channel**: the payload property that holds the channel defined for your Campaign transactional template, for example `email` or `sms`.
* **eventType**: the payload property that holds the internal name of your Campaign transactional event. This is the Campaign event name and is not the same as the journey entry event.
* **Recipient field**: the payload property that holds the recipient address expected by the channel. For email, use `email`. For SMS, the recipient number is read from `mobilePhoneNumber` (use this exact name, not `mobilePhone` or `phoneNumber`).
* **ctx**: the payload property that holds the personalization variables used in your message. Its properties depend on the Campaign transactional message.
* **Static or variable field**: each payload field is set as static or variable based on whether you want it to be mapped on the journey canvas. Fields like email channel parameters and personalization fields (`ctx`) should typically be set as variables so they can dynamically adapt within the journey.

**Guardrails:**

* There is no throttling of messages. The system caps the number of messages that can be sent to 4,000 per 5 minutes, based on the current Campaign SLA. For this reason, Journey Optimizer should only be used in unitary use cases (individual events, not audiences).
* You must configure one action in Journey Optimizer for each template you wish to use from Adobe Campaign (one action per transactional message).
* There is no validation that the payload or Campaign message is correct.
* You cannot use a Campaign action with an audience qualification event.

**Prerequisites and permissions:**

* The connection between the Journey Optimizer and Adobe Campaign environments is set up by Adobe at provisioning time when requested. If you have not requested it at provisioning time, contact Adobe Journey Optimizer support to request the activation and provide: for Adobe Journey Optimizer, the Organization ID (Adobe OrgID) and the Sandbox Name; for Adobe Campaign, the Campaign Server URL, the Real-Time Server URL and your Adobe Campaign version.
* In Adobe Campaign, you must create and publish a transactional message and its associated event.

**Terminology:**

* Canonical name: Adobe Campaign Classic (v7/v8) — Acronym: ACC — variants: Adobe Campaign Classic v7, Campaign v8, Adobe Campaign v7/v8, Campaign v7/v8
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Real-Time endpoint — Acronym: RT — variants: RT endpoint

**FAQ:**

* **What details must I provide to request the activation of the connection?** For Adobe Journey Optimizer, the Organization ID (Adobe OrgID) and the Sandbox Name; for Adobe Campaign, the Campaign Server URL, the Real-Time Server URL and your Adobe Campaign version.
* **How many Campaign actions do I need to configure?** You must configure one action in Journey Optimizer for each template you wish to use from Adobe Campaign.
* **Can I use a Campaign action with an audience qualification event?** No. You cannot use a Campaign action with an audience qualification event.
* **Which payload field holds the recipient number for SMS?** The recipient number is read from `mobilePhoneNumber`. Use this exact name, not `mobilePhone` or `phoneNumber`.
* **Is eventType the journey entry event?** No. eventType is the internal name of your Campaign transactional event, which is not the same as the journey entry event.
* **What happens to journeys that use a Campaign action after I update it?** Any journeys that use this action automatically use the updated configuration. If you have live journeys using this action, monitor them closely after updating the endpoint to ensure proper message delivery.

**Troubleshooting:**

* HTTP 400 error: an incomplete or incorrect payload, such as a missing or misspelled field, can return an HTTP 400 error.

**Examples:**

* Email payload for a Campaign action: `"channel": "email"`, `"eventType": "welcome"`, `"email"` holding the email address and `"ctx"` holding `"firstName"`.
* SMS payload for a Campaign action: `"channel": "sms"`, `"eventType"` holding the Campaign transactional event internal name, `"mobilePhoneNumber"` holding the recipient phone number and `"ctx"` holding `"firstName"`.

**Best practices:**

* We recommend that you use a dedicated Message Center hosted or Managed Services instance for this integration to avoid impacting any other Campaign operations that you may have going on.

**Related pages:**

* For an end-to-end use case of the integration: [end-to-end use case](/help/using/building-journeys/ajo-ac.md)
* For the activity available in the journey designer palette for each configured action: [Campaign action activity](/help/using/building-journeys/using-adobe-campaign-v7-v8.md)
* To create a new action: [Learn how to create custom actions](/help/using/action/action.md)

**Personas:**

* **developer:** Can build the JSON payload corresponding to each Campaign transactional message, with the channel, eventType, recipient field and ctx properties. Can use `email` as the recipient field for email, and `mobilePhoneNumber` for SMS, not `mobilePhone` or `phoneNumber`. Can set each payload field as either static or variable based on whether it should be mapped on the journey canvas. The page states that an incomplete or incorrect payload, such as a missing or misspelled field, can return an HTTP 400 error. Where: "Prerequisites".
* **admin:** Can contact Adobe Journey Optimizer support to request the activation if the connection was not requested at provisioning time, and must provide the Organization ID (Adobe OrgID) and the Sandbox Name for Adobe Journey Optimizer, and the Campaign Server URL, the Real-Time Server URL and the Adobe Campaign version for Adobe Campaign. The page states that the system caps the number of messages that can be sent over to 4,000 per 5 minutes, based on the current Campaign SLA. Where: "Activation".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** In Adobe Campaign, create and publish a transactional message and its associated event.

+++

<!-- ai-section-version: 1 | source-hash: a51b2c12 -->
