---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Define the execution fields that determine which email address or phone number Adobe Journey Optimizer prioritizes for sending when several are available on a profile, and override them at the journey or channel configuration level.

**Intents:**

* Check the execution fields that are currently used by default, in the Administration > Channels > General settings > Executions fields menu.
* Change the execution fields globally at the sandbox level by selecting a new field from the list of available email-type XDM fields.
* Override the execution field set globally with a different value at the journey level, under the journey advanced parameters.
* Change the default execution address for a specific email, mobile or WhatsApp channel configuration.

**Glossary:**

* **Execution fields** *(product-specific)*: The fields that Journey Optimizer uses to determine which email address or phone number to use from the profile service in priority, when several are available in the database. The current values are used for all deliveries at the sandbox level.
* **Enable parameter override** *(product-specific)*: The icon to the right of the field in the journey advanced parameters, used to override the primary email address or phone number displayed there.
* **Execution dimension** *(product-specific)*: The channel configuration section where you edit the dedicated field under Execution Address to change the default execution address for that channel configuration.

**Guardrails:**

* Execution fields are available for the Email, Mobile and WhatsApp channels.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Experience Data Model — Acronym: XDM — variants: XDM fields
* Canonical name: Mobile message — variants: Mobile, SMS
* Canonical name: Execution fields — variants: Executions fields, execution field

**FAQ:**

* **Which email address or phone number does Journey Optimizer use when several are available on a profile?** Journey Optimizer uses the Execution fields to determine which email address or phone number to use from the profile service in priority.
* **Where can I check the execution fields used by default?** In the Administration > Channels > General settings > Executions fields menu.
* **How do I change the execution fields globally?** In the Channels > General settings > Executions fields menu, select Edit, select the current field or the edit icon, select a field from the list of available email-type XDM fields, then select Save. The updated execution field is then used as the primary address.
* **Can I override the default execution field in a journey?** Yes. When you add an Action activity with the Email, Mobile message or WhatsApp channel selected to a journey, the primary email address or phone number is displayed under the journey advanced parameters. Override it with the Enable parameter override icon to the right of the field.
* **Can I override the default execution field for one channel configuration?** Yes. In the Execution dimension section, edit the dedicated field under Execution Address and select an item from the list of available email-type XDM fields. It is then used as the primary address for the campaigns or journeys using this channel configuration, and it overrides the general setting defined at the sandbox level.
* **Where is the execution field for the WhatsApp channel configuration?** The WhatsApp Execution Field is under the WhatsApp Settings section.

**Examples:**

* Journey-level override to test a delivery: add your own email address or phone number; after you publish the journey, the email, mobile or WhatsApp message is sent to you.
* Journey-level override to send a message to the subscribers of a list.

**Best practices:**

* Email address or phone number override should only be used for specific use cases. Most of the time, you do not need to change it, because the value defined as the primary field in the Execution fields at the sandbox level is the one that should be used.

**Related pages:**

* For the use case of sending a message to the subscribers of a list: [Send a message to subscribers](/help/using/building-journeys/message-to-subscribers-uc.md)
* For channel configurations: [channel configuration](/help/using/configuration/channel-surfaces.md)
* For the WhatsApp channel configuration: [WhatsApp channel](/help/using/whatsapp/whatsapp-configuration.md)

**Personas:**

* **admin:** Can check the execution fields currently used by default in the Administration > Channels > General settings > Executions fields menu. Can change the execution fields globally at the sandbox level by selecting a new field from the list of available email-type XDM fields. Can override the default execution field at the journey level with the Enable parameter override icon. The page states that execution fields are available for the Email, Mobile and WhatsApp channels. Where: "Update the Administration settings".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Access the Administration > Channels > General settings > Executions fields menu to check the fields that are currently used by default.
* **Success check:** The execution field is updated and will now be used as the primary address.

+++

<!-- ai-section-version: 1 | source-hash: 75a23550 -->
