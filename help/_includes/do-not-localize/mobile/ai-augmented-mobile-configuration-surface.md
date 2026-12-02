---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create a Mobile message channel configuration in Journey Optimizer, which you must create to be able to send SMS, RCS and MMS messages.

**Intents:**

* Create a channel configuration for the Mobile channel from Administration > Channels > General settings > Channel configurations, with Create channel configuration.
* Choose Marketing or Transactional as the SMS Type of the configuration.
* Set the Mobile configuration, the Sender number and the Opt-out number of the configuration.
* Select an item from the Subdomain list to use the URL shortening function in Mobile messages.
* Use the SMS Execution Field to select the phone number to use in priority when several numbers are available in the database.
* Route this credential's inbound SMS to a pre-created dataset with Use custom dataset for inbound.

**Glossary:**

* **SMS Type** *(product-specific)*: The type selected for the configuration. Marketing is for promotional messages that require user consent. Transactional is for non-commercial messages such as order confirmations, password resets, or delivery updates.
* **Opt-out number** *(product-specific)*: The number to which profiles send their opt-out requests, for example by replying STOP. Journey Optimizer verifies the opt-out consent recorded for this number before a message is sent. If this field is left blank, Journey Optimizer uses the Sender number instead.
* **SMS Execution Field** *(product-specific)*: The field of the Execution dimension section used to select, amongst the profile attributes, the phone number to use in priority if several numbers are available in the database. By default, Journey Optimizer uses the phone number specified in the general settings at the sandbox level. Updating this field overrides the default value for the journeys and campaigns using this configuration.
* **Use custom dataset for inbound** *(product-specific)*: The setting that routes this credential's inbound SMS to a pre-created dataset chosen from the dropdown.
* **Processing** *(product-specific)*: The status a channel configuration displays with in the list once it has been created.
* **Active** *(product-specific)*: The status a channel configuration gets once the checks are successful. The channel configuration is then ready to be used to deliver messages.

**Guardrails:**

* Configuration names must begin with a letter (A-Z). They can only contain alpha-numeric characters, plus the underscore `_`, dot `.` and hyphen `-` characters.
* If the Sender number is an alphanumeric sender ID, such as a brand name, you must specify the inbound phone number in the Opt-out number field. Otherwise, opt-outs are not matched, and profiles who opted out may still receive messages.
* Transactional messages can be sent to profiles who have unsubscribed from marketing communications, but only in specific contexts.

**Prerequisites and permissions:**

* The Mobile message channel has been configured before you create the channel configuration.
* To be able to select a subdomain, make sure you have previously configured at least one SMS/RCS/MMS subdomain.
* For Use custom dataset for inbound, the dataset schema must be XDM ExperienceEvent and include at least these field groups: Adobe CJM ExperienceEvent - Message interaction details, Adobe CJM ExperienceEvent - Message Execution Details, and Adobe CJM ExperienceEvent - Message Profile Details.
* For Use custom dataset for inbound, the schema and dataset must be enabled for Profile.

**Terminology:**

* Canonical name: Mobile message — variants: SMS
* Canonical name: Experience Data Model — Acronym: XDM

**FAQ:**

* **Which SMS Type should I select for promotional messages?** Select Marketing, for promotional messages that require user consent. Transactional is for non-commercial messages such as order confirmations, password resets, or delivery updates.
* **What happens if the Opt-out number field is left blank?** Journey Optimizer uses the Sender number instead.
* **What must I do when the Sender number is an alphanumeric sender ID?** You must specify the inbound phone number in the Opt-out number field. Otherwise, opt-outs are not matched, and profiles who opted out may still receive messages.
* **What do I need before I can select a subdomain?** To be able to select a subdomain, make sure you have previously configured at least one SMS/RCS/MMS subdomain.
* **Can I save the channel configuration before all parameters are configured?** Yes. You can save the channel configuration as draft and resume its configuration later on.
* **When is the channel configuration ready to deliver messages?** Once the checks are successful, the channel configuration gets the Active status and is ready to be used to deliver messages.

**Related pages:**

* To configure an SMS/RCS/MMS subdomain before selecting it: [Configure SMS subdomains](/help/using/mobile/mobile-subdomains.md)
* To override the default execution field in the channel configuration: [Manage the default execution fields](/help/using/configuration/primary-email-addresses.md)
* For the possible failure reasons when the checks are not successful: [Set up channel configurations](/help/using/configuration/channel-surfaces.md)
* For using a custom dataset for inbound keywords: [Learn more about using a custom dataset for inbound keywords](/help/using/mobile/custom-dataset-inbound-keywords.md)

**Personas:**

* **admin:** Can create a channel configuration for the Mobile channel from Administration > Channels > General settings > Channel configurations. Can set the SMS Type, Mobile configuration, Sender number, Opt-out number and SMS Execution Field of the configuration. Can select an item from the Subdomain list to use the URL shortening function in Mobile messages. Can select Use custom dataset for inbound to route this credential's inbound SMS to a pre-created dataset. The page states that if the Sender number is an alphanumeric sender ID, the inbound phone number must be specified in the Opt-out number field. Where: "Create a Mobile message configuration".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** In the left rail, browse to Administration > Channels, select General settings > Channel configurations, then select Create channel configuration.
* **Success check:** Once the checks are successful, the channel configuration gets the Active status and is ready to be used to deliver messages.

+++

<!-- ai-section-version: 1 | source-hash: 9e2e2354 -->
