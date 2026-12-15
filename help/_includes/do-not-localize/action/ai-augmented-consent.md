---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Apply Adobe Experience Platform consent policies in Journey Optimizer through channel configurations or journey custom actions, so that communications respect each customer's consent choices.

**Intents:**

* Create a consent policy in Adobe Experience Platform with an associated marketing action.
* Select a marketing action in an email channel configuration so that communications using that configuration apply the associated consent policies.
* Associate a channel and a required marketing action with a custom action when configuring it.
* Define an additional marketing action when adding a custom action in a journey.
* Use Refresh policies in a journey to update and check the list of policies taken into consideration for a custom action.

**Glossary:**

* **Data usage policies:** Adobe Experience Platform rules defining which marketing actions you are allowed to perform on data.
* **Consent policy** *(product-specific)*: A policy created in Adobe Experience Platform, with an associated marketing action, that overrides the default logic where a profile that has opted out from receiving communications is excluded from subsequent deliveries. In the absence of a custom policy, the default policy applies.
* **Consent field** *(product-specific)*: The field of the Experience Platform Consent schema that Journey Optimizer uses to handle consent. By default its value is empty and treated as consent to receive your communications.
* **Channel (custom action field)** *(product-specific)*: The field used to select the channel related to a custom action. It prefills the Required marketing action field with the default marketing action for the selected channel. If you select other, no marketing action is defined by default.
* **Required marketing action** *(product-specific)*: The custom action field that defines the marketing action related to the custom action, for example Email targeting for a custom action that sends emails. When the custom action is used in a journey, all consent policies associated with that marketing action are retrieved and leveraged.
* **Additional marketing action** *(product-specific)*: A marketing action defined when adding a custom action in a journey, specific to the custom action in that particular journey. It defines the purpose of the custom action in that journey.

**Guardrails:**

* In a journey, the Channel and Required marketing action fields defined when configuring the custom action cannot be modified.
* Attributes that are part of a field group using the out-of-the-box Union Schema are not supported for consent management in custom actions and are hidden from the interface. You need to create another field group using a different schema.
* With live journeys, consent policies are retrieved and updated automatically every 6 hours.
* Refresh policies is for information purposes only, while building a journey.

**Prerequisites and permissions:**

* Consent policies are currently only available for organizations that have purchased the Adobe Healthcare Shield or Privacy and Security Shield add-on offerings.
* Before refreshing policies in a custom action positioned in a journey, make sure your journey has no error.

**Applicability:**

* Applies: custom actions, when a marketing action (required or additional) is set at the custom action level. Consent management takes into account the attributes used (action parameters) and the marketing actions defined.
* Applies: the Read audience activity. The retrieved audience is taken into account.
* Does not apply: all other activities used in a journey. If a journey starts with an Audience qualification, the audience is not taken into account.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer

**FAQ:**

* **What happens to a profile that is excluded by a consent policy in a custom action?** The message is not sent to the profile, but the profile continues the journey. The profile does not go to the timeout and error path when using a condition.
* **How do I use consent with the built-in message capabilities in a journey?** Use a condition activity to filter customers in your journey.
* **Can I skip consent policies for important communications such as a password reset message?** Yes. For certain types of important communications, for example a transactional message sent to reset the client's password, you may not want to apply a consent policy: select None in the Required marketing action field.
* **Do both the required and the additional marketing actions apply in a journey?** Yes. Both the required marketing action and the additional marketing action apply.
* **How do I display all parameters of a custom action in a journey?** Select Show read-only fields when adding the custom action in a journey.

**Examples:**

* Email consent through a channel configuration: in Adobe Experience Platform, create a Consent policy with the Email Targeting default marketing action under If and Email Marketing Consent as what happens, then save and enable it. In Journey Optimizer, select the Email Targeting marketing action in an email channel configuration. Any email using that configuration in a campaign or a journey is only sent to the profiles who have consented to receive emails from you.
* Additional marketing actions in a journey: a workout communication, a newsletter, a fitness communication.

**Related pages:**

* To create an email channel configuration: [Set up channel configurations](/help/using/configuration/channel-surfaces.md)
* For the email that uses the channel configuration: [email](/help/using/email/create-email.md)
* For the action parameters and the other steps for configuring a custom action: [action parameters](/help/using/action/about-custom-action-configuration.md)
* For the other steps for configuring a custom action in a journey: [Use custom actions](/help/using/building-journeys/using-custom-actions.md)

**Personas:**

* **developer:** Can select the channel related to a custom action in the Channel field, which prefills the Required marketing action field with the default marketing action for that channel. Can select None in the Required marketing action field for certain types of important communications, for example a transactional message sent to reset the client's password. The page states that if you select other in the Channel field, no marketing action is defined by default. Where: "Leverage consent policies when configuring a custom action".
* **admin:** Can create a custom Consent policy in Adobe Experience Platform from the Privacy > Policies menu, with the Email Targeting marketing action under If. Can select the Email Targeting marketing action in the email configuration details of an email channel configuration. The page states that consent policies are currently only available for organizations that have purchased the Healthcare Shield or Privacy and Security Shield add-on offerings. Where: "Leverage consent policies through channel configurations".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Create a consent policy in Adobe Experience Platform with an associated marketing action.
* **Success check:** In this example, any email using that configuration in a campaign or a journey is only sent to the profiles who have consented to receive emails from you.

+++

<!-- ai-section-version: 1 | source-hash: 64fe55fb -->
