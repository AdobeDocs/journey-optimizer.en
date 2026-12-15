---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The page explains how to configure and use the Marketo Engage custom action so you can sync person and custom object data from your journeys into Marketo Engage.

**Intents:**

* Create a custom action for Marketo Engage by selecting Adobe Marketo Engage as the Action type in the Actions section of Configurations.
* Compose the Request and Response payloads of the Marketo Engage custom action and paste them in the dedicated popup.
* Pass payload values dynamically by changing Constant to Variable for each field.
* Use the Marketo Engage action activity in a journey and select, for each request parameter, the dynamic values configured in the payload.
* Ingest Persons (Profiles) and Custom Objects data into Marketo Engage from a journey.

**Glossary:**

* **Marketo Engage custom action** *(product-specific)*: A specific custom action available in journeys to integrate Adobe Journey Optimizer and Marketo Engage. It supports the ingestion of two data types: Persons (Profiles) and Custom Objects.
* **Persons (Profiles)**: A data type that the Marketo Engage custom action ingests. Marketo transforms profiles into actionable insights.
* **Custom Objects**: A data type that the Marketo Engage custom action ingests, used to tailor data with custom objects, such as products, for a personalized marketing approach.
* **Marketo Engage action activity** *(product-specific)*: The activity available in the journey designer palette for each Marketo Engage action configured.

**Prerequisites and permissions:**

* The customer instance of Marketo Engage must be IMS-enabled.
* The Marketo Engage instance and the Adobe Experience Platform/Journey Optimizer instance must be in the same organization.
* The customer must be provisioned with MktoSync: Ingestion Service access.

**Terminology:**

* Canonical name: Marketo Engage — variants: Adobe Marketo Engage, Marketo
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Persons — variants: Profiles, Person
* Canonical name: Custom Objects — variants: Custom Object, CustomObject

**FAQ:**

* **Which data types does the Marketo Engage custom action support?** It supports the ingestion of Persons (Profiles) and Custom Objects.
* **What are the prerequisites for the Marketo Engage integration?** The Marketo Engage instance must be IMS-enabled, the Marketo Engage and Adobe Experience Platform/Journey Optimizer instances must be in the same organization, and the customer must be provisioned with MktoSync: Ingestion Service access.
* **Where do I configure the Marketo Engage custom action?** Select Configurations in the ADMINISTRATION menu section, select Create Action in the Actions section, and select Adobe Marketo Engage as the Action type.
* **How do I pass payload values dynamically?** For each field, change Constant to Variable.
* **How do I use the Marketo Engage custom action in a journey?** Drag the custom action onto the journey canvas, enter its label and description, and in the Request parameters section select the Edit icon for each parameter and select the dynamic values configured in the payload.

**Examples:**

* Person payload example (Marketo Engage custom action): `munchkinID` set to `388-KKG-245`, and a `person` object with `priority` set to `normal`, `partitionName` set to `XYZ`, `dedupeFields` with `field1` set to `email` and `field2` set to `firstName`, and an `objects` list with `email`, `firstName` and `lastName`.
* Custom Object payload example (Marketo Engage custom action): `munchkinID` set to `388-KKG-245`, and a `customObject` object with `priority` set to `normal`, `objectName` set to `products`, and an `objects` list with `email`, `productName`, `productQty` and `priceTotal`.

**Personas:**

* **developer:** Can compose a Person payload with a munchkinID and a person object holding priority, partitionName, dedupeFields and objects. Can compose a Custom Object payload with a munchkinID and a customObject object holding priority, objectName and objects. Where: "Payload syntax".
* **admin:** Can configure the Marketo Engage custom action by selecting Create Action in the Actions section of Configurations and selecting Adobe Marketo Engage as the Action type. The page states that the customer must be provisioned with MktoSync: Ingestion Service access. Where: "FAQ".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Select Configurations in the ADMINISTRATION menu section.
* **Success check:** For each action configured, a Marketo Engage action activity is available in the journey designer palette.

+++

<!-- ai-section-version: 1 | source-hash: 535f482a -->
