---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Configure your Adobe Journey Optimizer environment to send WhatsApp messages by creating WhatsApp API credentials, a WhatsApp webhook and a channel configuration for the WhatsApp channel.

**Intents:**

* Create WhatsApp API credentials with an API Token and a Business Account ID, then choose the WhatsApp Business Account and the Sender name to connect.
* Create a WhatsApp webhook that uses previously created API credentials, with inbound keyword categories, keywords and reply messages.
* Copy the Webhook URL and Verify Token of a webhook and paste them into Meta's webhook configuration for the connected WhatsApp Business Account.
* Create a channel configuration for the WhatsApp channel, with marketing actions, a Sender Phone Number and a WhatsApp Execution Field.
* Troubleshoot an HTTP 500 error during WhatsApp API credential setup.

**Glossary:**

* **Quality Rating:** A phone number setting that is filled automatically and reflects customer feedback on WhatsApp messages sent in the past 24 hours: Green (High quality), Yellow (Medium quality), Red (Low quality).
* **Throughput:** A phone number setting that is filled automatically and indicates the rate at which your phone number can send messages.
* **WhatsApp webhook:** The communication bridge between Meta's WhatsApp Business Platform and Adobe Journey Optimizer, which lets you receive real-time notifications about message events and user interactions. Webhooks capture inbound responses for managing opt-in and opt-out consent, receive delivery reports such as read receipts (where available) and message delivery status, and enable tracking events for analytics and reporting in Adobe Experience Platform datasets.
* **Inbound keyword category:** The category you choose for webhook keywords, such as Opt-in Keywords, Opt-out Keywords, Help Keywords or Default.
* **Default (inbound keyword category):** The fallback category for all inbound WhatsApp messages that do not match other keywords. Use this category to enable tracking events (opens, delivery reports) in Adobe Experience Platform datasets.
* **Reply Message:** The webhook field where you enter the message sent when a configured keyword is received, or select a pre-defined option from the drop-down menu.
* **Feedback events:** WhatsApp events such as Sent, Delivered, Read, Error and button click. They are captured in every sandbox.
* **Inbound events:** WhatsApp replies and opt-in, opt-out or help keywords.
* **AJO Channel Tracking Event Dataset** *(product-specific)*: The system dataset where inbound WhatsApp messages are captured.
* **WhatsApp Execution Field:** The channel configuration field used to select, amongst the profile attributes, the phone number to use in priority if several numbers are available in the database. Updating this field overrides the default value for the journeys and campaigns using this channel configuration.
* **Processing:** The status a WhatsApp channel configuration displays in the list once it has been created.
* **Active:** The status a WhatsApp channel configuration gets once the checks are successful. The channel configuration is then ready to be used to deliver messages.

**Guardrails:**

* Meta allows only one webhook, callback URL and Verify Token per WhatsApp Business Account, shared across sandboxes, API credentials and channel configurations using that WhatsApp Business Account.
* Inbound events are received only in the sandbox whose webhook is registered in Meta, regardless of where the original WhatsApp message was sent.
* Subsequent WhatsApp webhooks in the same sandbox do not generate a new Webhook URL or Verify Token.
* A profile must have at least one message sent from Journey Optimizer before incoming WhatsApp messages are captured in the AJO Channel Tracking Event Dataset.
* Without specified opt-in or opt-out keywords in a WhatsApp webhook, standard consent messages are not enabled.
* WhatsApp channel configuration names must begin with a letter (A-Z) and can only contain alphanumeric characters, plus the underscore `_`, dot `.` and hyphen `-` characters.
* Do not include a '+' sign before the Sender Phone Number of a WhatsApp channel configuration, as this can prevent the opt-out flow from working correctly.

**Prerequisites and permissions:**

* The WhatsApp configuration steps must be performed by an Adobe Journey Optimizer System Administrator.
* Without the `cjm_whatsapp` entitlement provisioned for your organization, the WhatsApp channel cannot be configured.
* A WhatsApp webhook uses WhatsApp API credentials that you previously created, selected from the Select configuration drop-down.
* A WhatsApp channel configuration uses the previously created WhatsApp configuration, selected in the WhatsApp Settings section.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Do not confuse: "Verify Token" ≠ "API Token". The Verify Token is a generated webhook value that you paste into the Verify Token field of Meta's webhook configuration; it is not your API Token.

**FAQ:**

* **Who must perform the WhatsApp configuration steps?** An Adobe Journey Optimizer System Administrator.
* **In which sandbox are WhatsApp inbound events received?** Only in the sandbox whose webhook is registered in Meta, regardless of where the original message was sent. Feedback events are captured in every sandbox.
* **Where do I find the Webhook URL and Verify Token of a WhatsApp webhook?** In the Webhooks menu, locate the webhook you submitted and select Edit. Use both values from the same webhook in the sandbox selected to receive inbound events.
* **Where do I paste the Webhook URL and Verify Token in Meta?** In Meta's webhook configuration for the connected WhatsApp Business Account, paste the Webhook URL into Callback URL and the Verify Token into Verify Token, then complete the verification.
* **Where are inbound WhatsApp messages captured?** In the AJO Channel Tracking Event Dataset system dataset, once the profile has at least one message sent from Journey Optimizer.
* **Which phone number does a WhatsApp channel configuration use by default?** The phone number specified in the general settings at the sandbox level. The WhatsApp Execution Field overrides this default value for the journeys and campaigns using the channel configuration.

**Troubleshooting:**

* **HTTP 500 error when configuring WhatsApp API credentials:** Confirm that your organization has the `cjm_whatsapp` entitlement provisioned. Ensure all mandatory fields are correctly filled, including an API Token that is a valid Meta access token with appropriate permissions. Verify your credentials directly with the Meta API to confirm whether the issue is with the credentials or with Journey Optimizer credential handling. Enable advanced logs in your Journey Optimizer environment to identify internal server or authentication misconfigurations. If the environment and entitlements are confirmed valid but the HTTP 500 error persists, contact your Adobe representative.

**Best practices:**

* We recommend registering the WhatsApp webhook from your production sandbox to receive inbound events there.
* Create a primary WhatsApp API credential and webhook in the production sandbox, and register its Webhook URL and Verify Token in Meta. If Meta currently uses a webhook from another sandbox, replace that registration with the production webhook's values.
* Verify that the primary WhatsApp webhook receives inbound responses and delivery information before adding other sender configurations.
* Create additional WhatsApp API credentials and webhooks for each sender phone number.
* Once the connection is working, keep the Meta registration and the primary WhatsApp webhook unchanged when adding sender configurations. With this setup, Production receives feedback and inbound events, and Stage and Dev receive feedback only.

**Related pages:**

* For the role that must perform the WhatsApp configuration steps: [System Administrator](/help/using/start/path/administrator.md)
* For the system datasets where inbound WhatsApp messages are captured: [Get Started with datasets](/help/using/data/get-started-datasets.md)
* To associate consent policies with the messages using a channel configuration through marketing actions: [Work with consent policies](/help/using/action/consent.md)
* For the WhatsApp Execution Field and the phone number specified at the sandbox level: [general settings](/help/using/configuration/primary-email-addresses.md)
* For the possible failure reasons when the channel configuration checks are not successful: [Set up channel configurations](/help/using/configuration/channel-surfaces.md)

**Personas:**

* **admin:** Can create WhatsApp API credentials with an API Token and a Business Account ID, then choose the WhatsApp Business Account and the Sender name. Can create a WhatsApp webhook that uses previously created API credentials, with inbound keyword categories, keywords and reply messages. Can copy the Webhook URL and Verify Token of a webhook into Meta's webhook configuration. Can create a channel configuration for the WhatsApp channel with marketing actions, a Sender Phone Number and a WhatsApp Execution Field. The page states that Meta allows only one webhook, callback URL and Verify Token per WhatsApp Business Account. Where: "Get started with WhatsApp configuration".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** In the left rail, browse to Administration > Channels, select the API Credentials menu, then select the Create new API credentials button.
* **Success check:** Once the checks are successful, the channel configuration gets the Active status and is ready to be used to deliver messages.

+++

<!-- ai-section-version: 1 | source-hash: d4d71c3a -->
