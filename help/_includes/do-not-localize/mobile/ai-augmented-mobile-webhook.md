---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create SMS webhooks in Journey Optimizer for Sinch, Sinch Conversational, Infobip and custom providers, to capture inbound responses for managing opt-in and opt-out consent and to receive delivery reports including read receipts where available.

**Intents:**

* Create a single webhook that handles both inbound and feedback events for Sinch or Sinch Conversational.
* Create two separate webhooks, one for inbound events and one for feedback events, for Infobip or a custom provider.
* Set up inbound keywords in the Opt-In, Opt-Out, Double Opt-In, Help and Custom keyword categories of the Inbound Keyword Category drop-down, with a Reply Message for the Opt-In, Opt-Out, Double Opt-In and Help categories.
* Create a custom payload that matches the JSON coming from a custom provider, for the custom provider inbound webhook and the custom provider feedback webhook, then select View payload editor, paste the JSON payload into the editor and save it.
* Copy the Webhook URL of a created webhook and use it to enable the Feedback and Inbound events to come into Journey Optimizer.
* Edit or delete existing webhooks from the Webhooks menu.

**Glossary:**

* **Inbound (webhook type)** *(product-specific)*: The webhook purpose to use to capture consent responses, such as opt-ins or opt-outs, and collect user preferences.
* **Feedback (webhook type)** *(product-specific)*: The webhook purpose to use to track delivery and engagement events, including deliveries, outbound errors and read receipts (if applicable), to support reporting and analysis.
* **Inbound keywords** *(product-specific)*: Keywords entered in the Enter a Keyword field of a webhook. Multiple keywords can be added and removed. Keywords are not case sensitive.
* **Opt-In keyword** *(product-specific)*: A keyword that opts in users with their consent. When a user's message matches a configured Opt-In keyword, their phone number is opted in to receive SMS messages.
* **Opt-Out keyword** *(product-specific)*: A keyword that opts out users and removes consent to send Mobile messages. When a user's message matches a configured Opt-Out keyword, their phone number is opted out from receiving SMS messages.
* **Double Opt-In keyword** *(product-specific)*: A keyword for the double opt-in requirement. When a user's message matches a configured Double Opt-In keyword, the user is not fully opted in at this stage: this two-step consent workflow requires users to confirm their opt-in with a second keyword. The Reply Message sent when a double opt-in keyword is matched instructs the user to enter an Opt-In keyword to complete the opt-in process.
* **Help keyword** *(product-specific)*: A keyword that provides a standard response when help is requested. When a user's message matches a configured Help keyword, the user receives the Help reply message.
* **Custom keyword** *(product-specific)*: A single custom keyword. When a user's message matches this keyword, the keyword is written to a dataset for reporting and audience building. You can build an Audience (streaming or batch) that references this keyword for use in your journeys and campaigns.
* **Reply Message** *(product-specific)*: The message automatically sent when a user's inbound message matches a keyword of the Opt-In, Opt-Out, Double Opt-In or Help keyword category.
* **Fuzzy Logic** *(product-specific)*: A setting of the Opt-Out keyword category that detects similar keywords to configured Opt-Out keywords. If a user's response is close but not exact, the message entered in the Fuzzy Auto Response field is sent. Typically, this message indicates the opt-out did not occur and specifies the exact keyword needed to unsubscribe.
* **Default Reply Message** *(product-specific)*: The message automatically sent when a user's response does not match any configured keyword.
* **Webhook URL** *(product-specific)*: The URL copied from a created webhook, used to enable the Feedback and Inbound events to come into Journey Optimizer.

**Guardrails:**

* The only webhook format supported is JSON. Form-data for webhooks is not supported.
* A profile must have at least one message sent from Journey Optimizer before incoming messages are captured.
* For Sinch and Sinch Conversational, a webhook receives no events until its Webhook URL is registered with your SMS provider. Customers who purchased SMS directly through Journey Optimizer must file a Support ticket instead.
* For Twilio, webhooks are not available. Inbound and feedback data collection is not supported.
* For a Custom provider, payload configuration is required for both webhooks to function properly. For Sinch, Sinch Conversational and Infobip, no payload configuration is required.
* The custom provider inbound webhook requires the following fields to receive values from your provider's webhook: InboundMessage (the inbound message or keyword received from the user), ProfileNumber (the phone number of the user who sent the message), RequestID (a unique identifier provided by your SMS provider to identify a specific transaction), OriginTimestamp (the timestamp when the message was received, in UTC format) and InboundNumber (the phone number used for this webhook configuration).
* The custom provider feedback webhook requires the following fields to receive values from your provider's webhook: Client Reference (a unique identifier returned in the payload for logging purposes), Code (the failure code provided by your SMS provider) and Status (the failure status provided by your SMS provider).
* In the custom provider feedback payload, token names must be a single word. Names that contain dots, such as `{{message_delivery_report.message_id}}`, are not recognized, and the feedback event is not produced.

**Prerequisites and permissions:**

* Once your API credentials have been successfully created, you can configure webhooks. In the webhook settings, the API credentials are chosen from the drop-down of previously configured API credentials.

**Terminology:**

* Canonical name: Mobile message — variants: SMS
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Custom provider — variants: Custom, custom provider, Custom SMS providers

**FAQ:**

* **How many webhooks do I create for each provider?** For Sinch and Sinch Conversational, create one webhook that handles both inbound and feedback events. For Infobip and for a Custom provider, create two separate webhooks, one for inbound events and one for feedback events.
* **Can I use SMS webhooks with Twilio?** No. For Twilio, webhooks are not available, and inbound and feedback data collection is not supported.
* **When does a new webhook take effect?** If your webhook uses API credentials attached to an existing channel configuration, the webhook takes effect immediately. Otherwise, create a new channel configuration.
* **Do existing customers have to migrate from API credentials to webhooks?** Existing customers can migrate from information stored in API Credentials to Webhooks, and there is no timeline for customers to migrate. Existing customers that do want to migrate to SMS Webhooks need to perform the migration steps as documented in the migration guide.
* **What if I purchased SMS directly through Journey Optimizer and use Sinch?** File a Support ticket with Adobe support. The Adobe account team will configure the webhook URL for you.
* **What happens when a user's response does not match any configured keyword?** The Default Reply Message is automatically sent.

**Examples:**

* Default Opt-In keywords: Subscribe, Yes, Unstop, Continue, Resume, and Begin. Default Opt-Out keywords: Stop, Quit, Cancel, End, Unsubscribe, No. Default Help keywords: Help, Info, Information. Default keywords can be removed.
* Custom provider feedback payload example: `{"clientReference": "{{client_reference}}", "statuses": [{"code": "{{failureCode}}", "status": "{{feedbackStatus}}"}]}`

**Related pages:**

* For the previously configured Sinch API credentials: [previously configured API credentials](/help/using/mobile/mobile-configuration-sinch.md)
* For the previously configured Infobip API credentials: [previously configured API credentials](/help/using/mobile/mobile-configuration-infobip.md)
* For the previously configured custom provider API credentials: [previously configured API credentials](/help/using/mobile/mobile-configuration-custom.md)
* To create a new channel configuration: [Learn more on channel configuration](/help/using/mobile/mobile-configuration-surface.md)
* For the Journey Optimizer system datasets: [Get Started with datasets](/help/using/data/get-started-datasets.md)

**Personas:**

* **admin:** Can define a webhook purpose, Inbound to capture consent responses and collect user preferences, or Feedback to track delivery and engagement events. Can create one webhook for Sinch or Sinch Conversational, and two separate webhooks, one inbound and one feedback, for Infobip or a custom provider. Can edit or delete existing webhooks from the Webhooks menu. The page states that for Twilio, webhooks are not available. Where: "Overview".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** In the left rail, navigate to Administration > Channels, select the SMS Webhooks menu under SMS settings, and select the Create Webhook button.
* **Previous:** Configuring the Sinch API credentials chosen from the drop-down in the webhook settings: [previously configured API credentials](/help/using/mobile/mobile-configuration-sinch.md); Configuring the Infobip API credentials chosen from the drop-down in the webhook settings: [previously configured API credentials](/help/using/mobile/mobile-configuration-infobip.md)

+++

<!-- ai-section-version: 1 | source-hash: fe96f1ae -->
