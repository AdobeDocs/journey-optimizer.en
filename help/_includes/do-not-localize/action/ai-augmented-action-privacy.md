---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create labels, marketing actions and data governance policies, and how to apply marketing actions to journeys, campaigns and journey custom actions so that fields restricted by a policy block publishing.

**Intents:**

* Create a label in Privacy > Policies and apply it to a schema field with Apply access and data governance labels.
* Create a marketing action from the Marketing action tab of the Policies menu.
* Create a data governance policy that links a label and a marketing action.
* Apply marketing actions to journeys and campaigns by selecting them in the Marketing action field of a channel configuration.
* Apply a marketing action to a custom action with the Channel and Required marketing action fields, and define an Additional marketing action when adding the custom action in a journey.
* Detect a data governance policy violation from the Alerts button of a journey or campaign.

**Glossary:**

* **Data Usage Labelling and Enforcement (DULE) governance** *(product-specific)*: The Adobe Experience Platform framework that lets you manage and enforce data governance policies across channels by labelling fields and creating marketing actions for each channel.
* **Data governance policy** *(product-specific)*: A policy that links a label and a marketing action. For example, a policy that associates an "ePHI" label with an "email targeting" marketing action ensures that fields labeled "ePHI" are not used to personalize email messages.
* **Required marketing action** *(product-specific)*: The custom action field that defines the marketing action related to the custom action. The governance policies associated with that marketing action are retrieved and leveraged.
* **Additional marketing action** *(product-specific)*: A marketing action defined when adding a custom action in a journey, to set the purpose of the custom action in that particular journey (for example a workout communication, a newsletter or a fitness communication). Both the required marketing action and the additional marketing action apply.
* **Data lineage diagram** *(product-specific)*: The diagram in the policy violation dialog that helps you understand what other configuration changes need to be made before you can activate your journey or campaign.

**Guardrails:**

* When the system detects a field labeled and restricted by a data governance policy in the targeted audience or the message personalization, publishing the journey or campaign is blocked.
* If a field labeled with a restricted label is detected in the parameters of a custom action, an error is displayed, preventing you from publishing the journey.
* When adding a custom action in a journey, the Channel and Required marketing action defined when configuring the custom action are displayed at the top of the screen and cannot be modified.
* For marketing actions on custom actions, Campaign v7/v8 and Campaign Standard journeys actions are not supported.

**Applicability:**

* DULE policy enforcement only applies to profile attributes.
* DULE policies do not support event-based fields (context attributes), such as journey event fields: labels applied to event fields in the UI have no effect and do not restrict data usage.

**Terminology:**

* Canonical name: Data Usage Labelling and Enforcement — Acronym: DULE — variants: DULE governance, DULE policies
* Canonical name: Data governance policy — variants: governance policy
* Canonical name: Event-based fields — variants: context attributes

**FAQ:**

* **Which fields does DULE policy enforcement apply to?** DULE policy enforcement only applies to profile attributes. Labels applied to event fields, such as journey event fields, have no effect and do not restrict data usage.
* **How are data governance policies applied to journeys and campaigns?** You select the marketing action(s) in the Marketing action field of a channel configuration, then select that channel configuration when creating a message in your journey or campaign.
* **What does the system check before a journey or campaign is activated?** It verifies if the marketing action in the selected channel configuration is part of a data governance policy. If so, it checks whether any fields from the targeted audience or message personalization are labeled and restricted by the policy.
* **What happens if other is selected in the Channel field of a custom action?** No marketing action is defined by default in the Required marketing action field.
* **Can the Channel and Required marketing action of a custom action be changed in a journey?** No. They are defined when configuring the custom action and cannot be modified in the journey.
* **Where can a data governance policy violation be seen?** Errors are visible from the Alerts button. Select the error to display detailed information on the violation.

**Troubleshooting:**

* **An error prevents publishing the journey or campaign:** The system identified a restricted field in the journey, campaign or custom action. Select the error from the Alerts button to display details on the data governance policy violation, and use the data lineage diagram to understand what other configuration changes need to be made before you can activate your journey or campaign.

**Examples:**

* Data governance with a custom action: the label _ePHI1_ is applied to the "blood type" field, and a data governance policy links _ePHI1_ to a _Slack marketing action_. The Slack custom action uses the channel other and the _Slack marketing action_ as required marketing action. If the blood type field is detected in the action parameters, an error prevents publishing the journey.
* For a custom action that sends emails using a third-party, you can select Email targeting as the Required marketing action.

**Best practices:**

* Recommendation: create one marketing action for each channel and each third-party custom action used in your journeys.

**Related pages:**

* For the consent and data governance policies leveraged through the marketing action of a channel configuration: [Work with consent policies](/help/using/action/consent.md)
* To set up a channel configuration: [Learn how to set up channel configuration](/help/using/configuration/channel-surfaces.md)
* For the other steps of configuring a custom action: [Configure a custom action](/help/using/action/about-custom-action-configuration.md)

**Personas:**

* **developer:** Can create a label in the Labels tab of Privacy > Policies and apply it to a schema field, for example blood type, with Apply access and data governance labels. The page states that labels can only be applied to profile attribute fields, and that labels on event-based fields will not restrict data usage. Where: "Create labels and marketing actions".
* **admin:** Can select the marketing action(s) in the Marketing action field of a channel configuration, from the Channels > General settings > Channel configurations menu. The page states that all consent and data governance policies associated with the marketing action are leveraged. Where: "Apply marketing actions to journeys and campaigns".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** In the left menu, under Privacy, select Policies, then select the Labels tab and select Create label.

+++

<!-- ai-section-version: 1 | source-hash: cb0018a2 -->
