---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Learn which platforms the Guided Channel Setup supports, what it requires and which resources it automatically creates to set up mobile and web channels in Adobe Journey Optimizer.

**Intents:**

* Open the Guided Channel Setup under Administration > Channels > Channel configuration to set up mobile and web channels.
* Identify the SDK and the channels that the Guided Channel Setup supports for iOS, Android and Web.
* Check the permissions required to run the Guided Channel Setup.
* Check the Adobe Experience Platform Mobile SDK extension versions to use with the Existing configuration option for iOS and Android.
* Review the resources that the Guided Channel Setup auto-creates for the Initial configuration and for the Channel setup.

**Glossary:**

* **Guided Channel Setup** *(product-specific)*: A streamlined workflow in Adobe Journey Optimizer that helps you quickly configure mobile and web marketing channels. It automates the creation of essential resources, such as tag properties, datastreams, and channel configurations, across Adobe Experience Platform, Journey Optimizer, and Data Collection, so your marketing team can start creating In-app messages, push notifications, and web experiences.

**Guardrails:**

* For each platform that you would like to set up, it is required to create a separate configuration, because each app requires a unique Channel Configuration.

**Prerequisites and permissions:**

* It is essential that a member of the organization with the authority and technical ability to modify website or mobile code oversees the setup.
* Data collection permissions required to run the Guided Channel Setup: Company Rights > Properties; Property Rights: Develop, publish, manage extensions and environments; App Surfaces: Manage app Configuration.
* Adobe Experience Platform permissions required to run the Guided Channel Setup: Data Collection: Manage datastreams; Sandbox: grant access to sandboxes; Manage segments: read, create, edit, and delete segment definitions; Manage profiles: read, create, edit, and delete profiles; Read datasets: read-only access to datasets; Read schemas: read-only access to schemas; Read Identity namespace: read-only access to identity namespace.
* Adobe Journey Optimizer permission required to run the Guided Channel Setup: Campaigns: Manage and publish campaigns.
* If you are using the Existing configuration option on iOS, make sure that you are using Mobile Core v5.2.0 or later and Adobe Journey Optimizer v5.1.1 or later (Adobe Experience Platform Mobile SDK extension versions).
* If you are using the Existing configuration option on Android, make sure that you are using Mobile Core v3.1.0 or later and Adobe Journey Optimizer v3.1.0 or later (Adobe Experience Platform Mobile SDK extension versions).

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Guided Channel Setup — variants: Guided channel setup

**FAQ:**

* **Which platforms and channels does the Guided Channel Setup support?** iOS uses the Swift by Apple SDK with the Mobile In-App and Mobile Push Message channels. Android uses the Kotlin SDK with the Mobile In-App and Mobile Push Message channels. Web uses the JavaScript SDK with the Web Basic channel.
* **Is a separate configuration needed for each platform?** Yes. Each app requires a unique Channel Configuration, and this provides the flexibility to determine which channels you would like for each platform.
* **Which resources are created for the Initial configuration?** For iOS, Android and Web, selecting Auto-Create Resources on the Configuration Details screen creates, in Tags, a Mobile Tag Property, Rules, Data Elements, a Library and Environments (staging, production, development); the Tags Extensions Adobe Experience Platform Edge Network, Adobe Journey Optimizer, AEP Assurance, Consent (with default consent policies enabled), Identity (with default ECID, with default stitching rules) and Mobile Core; an Assurance Session; a Datastream with Services; and an Experience Platform Dataset and Schema.
* **Which resources are created for the Channel setup?** For iOS and Android, the Add Channels screen creates, in Journey Optimizer, a Channel Configuration and an Upload Push Credential (mobile push message only).

**Personas:**

* **admin:** Can find the Guided Channel Setup under Administration > Channels > Channel configuration to set up mobile and web channels. Can check the permissions required to run the Guided Channel Setup in the Required permissions table. Can check the Adobe Experience Platform Mobile SDK extension versions to use with the Existing configuration option on iOS and Android. Can review the resources created on the Configuration Details screen for the Initial configuration. Can review the resources created on the Add Channels screen for the Channel setup. The page states that for each platform that you would like to set up, it is required to create a separate configuration. Where: "Prerequisites".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Select Auto-Create Resources on the Configuration Details screen for the Initial configuration.

+++

<!-- ai-section-version: 1 | source-hash: 00fc487a -->
