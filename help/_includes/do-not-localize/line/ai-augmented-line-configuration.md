---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Set up a LINE channel configuration, from the interface or the API, so Adobe Journey Optimizer can authenticate with the LINE Messaging API and send messages to your customers.

**Intents:**

* Create a LINE channel configuration from the Channels > General settings > Channel configurations menu with Create channel configuration.
* Assign custom or core data usage labels to the LINE channel configuration with Manage access.
* Select Marketing action(s) to associate consent policies to the messages using the LINE channel configuration.
* Select the Marketing or Transactional message type for the LINE channel configuration.
* Select the LINE user ID to map and type in a Sender Name, such as your brand's name, for the LINE channel configuration.
* Set up channel settings for connecting to the LINE Messaging API with the LINE Channel settings API.

**Glossary:**

* **LINE user ID** *(product-specific)*: The identifier used to link messages to individual users within your LINE channel.
* **Marketing (message type)** *(product-specific)*: The LINE message type for promotional messages, such as weekly promotions for a retail store. These messages require user consent and should comply with LINE's policy regarding user opt-ins.
* **Transactional (message type)** *(product-specific)*: The LINE message type for non-commercial messages, such as order confirmations, password reset notifications, or delivery updates. These messages can be sent even to users who have unsubscribed from marketing communications but are strictly limited to specific transactional contexts.
* **Marketing action** *(product-specific)*: Selected in the LINE channel configuration to associate consent policies to the messages using this configuration. All consent policies associated with the marketing action are leveraged in order to respect the preferences of your customers.
* **LINE Channel settings API** *(product-specific)*: The API that sets up channel settings that store the necessary authorization and configuration details for connecting to the LINE Messaging API. These settings enable Adobe Journey Optimizer to authenticate and send messages through LINE using the provided credentials.

**Guardrails:**

* Channel configuration names must begin with a letter (A-Z) and can only contain alpha-numeric characters. Underscore `_`, dot `.` and hyphen `-` characters can also be used.
* In the LINE Channel settings API, the Content-Type header must be application/json.

**Prerequisites and permissions:**

* The LINE user ID you map in the LINE channel configuration must already exist on your customers' Real-Time Customer Profile.
* Capture the LINE user ID (for example, through LINE Login or the LIFF SDK), ingest it into Adobe Experience Platform, and stitch it to a known identifier with Identity Service so that Journey Optimizer can reach the unified profile.

**Terminology:**

* Canonical name: Object level access control — Acronym: OLAC — variants: Object Level Access Control
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer

**FAQ:**

* **How do I set up the Channel settings of a LINE channel configuration?** Reach out to your Adobe representative to set up your Channel settings.
* **Which LINE user ID can I map in the LINE channel configuration?** The LINE user ID you map must already exist on your customers' Real-Time Customer Profile.
* **Can Transactional LINE messages be sent to users who have unsubscribed from marketing communications?** Yes. Transactional messages can be sent even to users who have unsubscribed from marketing communications, but they are strictly limited to specific transactional contexts.
* **Which endpoint does the LINE Channel settings API use?** `POST https://platform.adobe.io/journey/imp/config/channel-settings`.
* **What can I do once the LINE channel configuration is submitted?** You can select the configuration when creating your LINE message.

**Examples:**

* LINE Channel settings API request body: `name` set to your defined name, `channelRegistryId` set to `line`, `channel` set to `line`, and `channelSettings` with `channelId` (your LINE channel ID) and `channelSecret` (your LINE channel secret).
* LINE Channel settings API response: returns the `id` of the channel settings, the request fields, `channelPublicationId` set to `v1_line`, `createdAt`, `modifiedAt`, `isFromLatestVersion` and `_etag`.

**Related pages:**

* To assign custom or core data usage labels to the configuration: [Learn more on Object Level Access Control (OLAC)](/help/using/administration/object-based-access.md)
* For the consent policies associated with marketing actions: [Work with consent policies](/help/using/action/consent.md)
* For identity in Journey Optimizer and the LINE user ID on the Real-Time Customer Profile: [Learn more about identity in Journey Optimizer](/help/using/audience/get-started-identity.md)

**Personas:**

* **admin:** Can create a LINE channel configuration from the Channels > General settings > Channel configurations menu with Create channel configuration. Can assign custom or core data usage labels to the configuration with Manage access. Can select Marketing action(s) to associate consent policies to the messages using this configuration. Can select the Marketing or Transactional message type and the LINE user ID to map, and type in a Sender Name. Can set up channel settings for connecting to the LINE Messaging API with the LINE Channel settings API. The page states that names must begin with a letter (A-Z) and can only contain alpha-numeric characters, underscore, dot and hyphen characters. Where: "Configure the LINE channel".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Access the Channels > General settings > Channel configurations menu, then select Create channel configuration.
* **Success check:** You can now select your configuration when creating your LINE message.

+++

<!-- ai-section-version: 1 | source-hash: 4db749fd -->
