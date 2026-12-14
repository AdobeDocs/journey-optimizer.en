---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to configure your Adobe Journey Optimizer environment before sending Live activities: add your app push credentials (optional when they are already configured) and create a Live activity channel configuration.

**Intents:**

* Add app push credentials for an iOS app (.p8 Apple Push Notification Authentication Key file, Key ID and Team ID) or for an Android app (.json private key file) in Journey Optimizer.
* Reuse push credentials that are already configured for the Live activity channel configuration.
* Create a Live activity channel configuration with a name, an optional description, marketing actions, a Platform and an App ID. The Live activity channel delivers Live activities on iOS and Live Updates on Android, and you choose the platform in the configuration.
* Select the same App ID as for your push credential, or choose an existing one, in the Live activity channel configuration.
* Follow the status of the channel configuration in the list until it is ready to be used to deliver messages.

**Glossary:**

* **Push credential** *(product-specific)*: The mobile app push credential registration is required to authorize Adobe to send push notifications on your behalf.
* **Apply to all sandboxes** *(product-specific)*: Option that makes the push credentials available across all sandboxes. If a specific sandbox has its own credentials for the same Platform and App ID pair, those sandbox-specific credentials take precedence.
* **.p8 Apple Push Notification Authentication Key file**: The key file added to iOS push credentials. This key can be acquired from the Certificates, Identifiers and Profiles page.
* **Key ID**: A 10 character string assigned during the creation of the p8 auth key. It can be found under the Keys tab in the Certificates, Identifiers and Profiles page.
* **Team ID**: A string value that can be found under the Membership tab.
* **Marketing action(s)** *(product-specific)*: Selected in the channel configuration to associate consent policies to the messages using this configuration. All consent policies associated with the marketing action are leveraged in order to respect the preferences of your customers.
* **Processing** *(product-specific)*: The status the channel configuration displays with in the list once it has been created.
* **Active** *(product-specific)*: The status the channel configuration gets once the checks are successful. It is then ready to be used to deliver messages.

**Guardrails:**

* Channel configuration names must begin with a letter (A-Z).
* Channel configuration names can only contain alpha-numeric characters, plus the underscore (`_`), dot (`.`) and hyphen (`-`) characters.

**Prerequisites and permissions:**

* Push credentials for your app: if no credentials are defined, you must create new push credentials for your app before creating the Live activity channel configuration.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Live activity — variants: Live activities

**FAQ:**

* **Do I have to create new push credentials for Live activities?** Step 1 is optional if your push credentials have already been configured, as these can be reused for the Live activity channel configuration. If no credentials are defined, you must create new push credentials for your app.
* **Which credentials take precedence when Apply to all sandboxes is enabled?** If a specific sandbox has its own credentials for the same Platform and App ID pair, those sandbox-specific credentials take precedence.
* **Can I save a Live activity channel configuration before all parameters are configured?** Yes. You can save the channel configuration as draft and resume its configuration later on.
* **When is the Live activity channel configuration ready to deliver messages?** Once the checks are successful, the channel configuration gets the Active status and is ready to be used to deliver messages.
* **What do the marketing actions do in the channel configuration?** Selecting Marketing action(s) associates consent policies to the messages using this configuration, so that the preferences of your customers are respected.

**Related pages:**

* For the possible failure reasons when the channel configuration checks are not successful: [Set up channel configurations](/help/using/configuration/channel-surfaces.md)
* To start integration with Adobe Experience Platform Mobile SDK to enable real-time, dynamic updates on the Lock Screen and Dynamic Island: [Learn more on Adobe Experience Platform Mobile SDK integration](/help/using/mobile-live/mobile-live-configuration-sdk.md)
* For debugging steps when you encounter issues with Live activity configuration or delivery: [Troubleshoot Live activities](/help/using/mobile-live/troubleshoot-mobile-live.md)

**Personas:**

* **admin:** Can add app push credentials for an iOS app with a .p8 Apple Push Notification Authentication Key file, a Key ID and a Team ID. Can add app push credentials for an Android app with a .json private key file. Can enable the Apply to all sandboxes option to make these push credentials available across all sandboxes. Can reuse push credentials that are already configured for the Live activity channel configuration. Can create a Live activity channel configuration with a name, an optional description, Marketing action(s), a Platform and an App ID. Can save the channel configuration as draft and resume its configuration later on. The page states that channel configuration names must begin with a letter (A-Z). Where: "Intents".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Access the Channels > Push settings > Push credentials menu and select Create push credential.
* **Success check:** Once the checks are successful, the channel configuration gets the Active status and is ready to be used to deliver messages.
* **Next:** Start integration with Adobe Experience Platform Mobile SDK to enable real-time, dynamic updates on the Lock Screen and Dynamic Island: [Learn more on Adobe Experience Platform Mobile SDK integration](/help/using/mobile-live/mobile-live-configuration-sdk.md)

+++

<!-- ai-section-version: 1 | source-hash: d5207c3f -->
