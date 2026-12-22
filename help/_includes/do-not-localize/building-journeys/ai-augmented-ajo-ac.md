---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This use case explains the steps required to send an email from a journey using the integration with Adobe Campaign v7 and Adobe Campaign v8: a transactional email template created in Campaign, and the event, action and journey created in Journey Optimizer.

**Intents:**

* Create an event type and a transactional email template in Campaign, and publish the template.
* Write the JSON payload that corresponds to the Campaign transactional template.
* In Journey Optimizer, create an event and an action with the Adobe Campaign Classic action type, and paste the JSON payload in the Payload field of the action.
* In Journey Optimizer, create a journey that starts with the event, add the action and map each field to the correct field in Journey Optimizer.
* Validate, test and publish the journey in Journey Optimizer.

**Glossary:**

* **Event type** *(product-specific)*: In Campaign, an event type created in the Event type (eventType) enumeration, under Administration > Platform > Enumerations.
* **Transactional email template** *(product-specific)*: In Campaign, an email template created under Message Center > Transactional message templates and based on an event type.
* **JSON payload**: The JSON that corresponds to the Campaign transactional template and that is pasted in the Payload field of the action created in Journey Optimizer.

**Prerequisites and permissions:**

* To use the Campaign integration, you must have Campaign v7/v8 build 9125 or higher.
* Your Campaign instance must be provisioned for the Campaign integration.
* In Campaign, the Transactional Messaging feature must be configured.

**Terminology:**

* Canonical name: Adobe Campaign Classic (v7/v8) — Acronym: ACC — variants: Campaign v7/v8, Adobe Campaign v7 and Adobe Campaign v8
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP
* Synonyms: "Event type" enumeration = "eventType" enumeration (in Campaign)
* Synonyms: "transactional email template" = "transactional template" = "Campaign template"

**FAQ:**

* **Which Campaign build is required to use the Campaign integration?** You must have Campaign v7/v8 build 9125 or higher.
* **Where is the event type created in Campaign?** In Campaign, under Administration > Platform > Enumerations, in the Event type (eventType) enumeration. Disconnect and reconnect to the Campaign instance for the creation to take effect.
* **What is used for the eventType in the JSON payload?** The internal name of the event type created in Campaign.
* **Which action type is selected for the action in Journey Optimizer?** In the Action type drop-down, select Adobe Campaign Classic.
* **Which payload fields are changed from Constant to Variable in the Journey Optimizer action?** The email address and the two personalization fields under ctx.

**Examples:**

* In the page's example, the event type created in Campaign is "journey-event", and the JSON payload is `{"channel": "email", "eventType": "journey-event", "email": "Email address", "ctx": {"firstName": "First name", "purchaseOrderNumber": "Purchase order number"}}`.
* In the JSON payload, for the channel, you need to type "email".
* In the JSON payload, for the eventType, use the internal name of the event type created in Campaign.
* In the JSON payload, the email address will be a variable, so you can type any label.
* In the JSON payload, the personalization fields under ctx are variables, like the email address.
* In the page's example, the personalization of the Campaign template is applied to the profile's first name, which is in the Adobe Experience Platform data source, and to the order number, which is a field from the Journey Optimizer event.
* In the page's example, the event created in Journey Optimizer includes the "purchaseOrderNumber" field.

**Related pages:**

* For more on the Campaign integration: [Creating a Campaign action](/help/using/action/acc-action.md)
* For more on the Campaign integration: [Using the action in a journey](/help/using/building-journeys/using-adobe-campaign-v7-v8.md)
* For journey validation before testing the journey: [Learn about journey validation](/help/using/building-journeys/publish-journey.md)

**Personas:**

* **admin:** Can log in to the Campaign control instance and create a new event type in the Event type (eventType) enumeration, under Administration > Platform > Enumerations. Can disconnect and reconnect to the instance for the creation to take effect. Can create an action in Journey Optimizer that corresponds to the Campaign template, with Adobe Campaign Classic selected in the Action type drop-down. The page states that this integration requires Campaign v7/v8 build 9125 or higher, a Campaign instance provisioned for it and a configured Transactional Messaging feature. Where: "Send a message with Campaign v7/v8".
* **developer:** Can write the JSON payload for the Campaign transactional template, with "email" for the channel and the event type internal name for the eventType. Can type any label for the email address, because it will be a variable. Can include the "purchaseOrderNumber" field in the Journey Optimizer event. Can paste the JSON in the Payload field of the Journey Optimizer action. Can change Constant to Variable for the email address and the two personalization fields under ctx. Where: "Examples".
* **marketer:** Can create a transactional email template in Campaign, under Message Center > Transactional message templates, based on the event type, then design and publish it. Can create a journey that starts with the event, add the action and map each field to the correct field in Journey Optimizer. Can select Validate in the journey header, resolve any errors in the Alerts panel and validate again before continuing. Can test the journey, then publish it. Where: "Intents".

**Onboarding:**

* **Level:** Intermediate, Experienced
* **First minimal step:** In the Campaign control instance, create a new event type in the Event type (eventType) enumeration, under Administration > Platform > Enumerations.
* **Next:** To learn more about the Campaign integration: creating a Campaign action: [Creating a Campaign action](/help/using/action/acc-action.md); To learn more about the Campaign integration: using the action in a journey: [Using the action in a journey](/help/using/building-journeys/using-adobe-campaign-v7-v8.md)

+++

<!-- ai-section-version: 1 | source-hash: 14191883 -->
