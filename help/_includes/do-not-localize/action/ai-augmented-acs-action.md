---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** If you have Adobe Campaign Standard, the built-in AdobeCampaignStandard action connects Journey Optimizer to Adobe Campaign Standard so journeys can send emails, push notifications and mobile messages using its Transactional Messaging capabilities.

**Intents:**

* Configure the built-in AdobeCampaignStandard action by pasting your Adobe Campaign Standard instance URL in the URL field.
* Test the validity of the Adobe Campaign Standard instance with Test the instance URL.
* Use the Email, Push and Mobile message actions of the Action category when designing a journey, once the configuration is done.
* Use a Reactions event to react to tracking data related to a Campaign Standard message sent within the same journey.

**Glossary:**

* **AdobeCampaignStandard action** *(product-specific)*: The dedicated built-in action in the action list that sets up the Adobe Campaign Standard integration. Selecting it opens the action configuration pane on the right side of the screen.
* **Test the instance URL** *(product-specific)*: Tests the validity of the Adobe Campaign Standard instance. It verifies that the host is ".campaign.adobe.com", ".campaign-sandbox.adobe.com", ".campaign-demo.adobe.com", ".ats.adobe.com" or ".adls.adobe.com", that the URL starts with https, and that the Organization associated with the Adobe Campaign Standard instance is the same as the Journey Optimizer Organization.
* **Campaign Standard actions** *(product-specific)*: Once the configuration is done, three actions are available in the Action category when designing a journey: Email, Push and Mobile message.
* **Reactions event** *(product-specific)*: An event used to react to tracking data related to a Campaign Standard message sent within the same journey. For push notifications, journeys can react to clicked, sent or failed messages. For mobile messages, journeys can react to sent or failed messages. For emails, journeys can react to clicked, sent, opened or failed messages.

**Guardrails:**

* A capping rule of 4,000 calls per 5 minutes is automatically defined for Adobe Campaign Standard actions.
* The AdobeCampaignStandard built-in action must be configured for each sandbox.
* In Journey Optimizer, you must configure one action per transactional message.
* You cannot use a Campaign Standard action with an Audience qualification or Read audience activity.
* A journey cannot use both built-in channel actions and Campaign Standard actions.

**Prerequisites and permissions:**

* The Campaign Standard transactional message and its associated event must be published in order to be used in Journey Optimizer.

**Terminology:**

* Canonical name: Adobe Campaign Standard — Acronym: ACS — variants: Campaign Standard
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer

**FAQ:**

* **How many actions do I configure in Journey Optimizer for Campaign Standard transactional messages?** You must configure one action per transactional message.
* **What does Test the instance URL verify?** It verifies that the host is one of the hosts listed on the page (".campaign.adobe.com", ".campaign-sandbox.adobe.com", ".campaign-demo.adobe.com", ".ats.adobe.com" or ".adls.adobe.com"), that the URL starts with https, and that the Organization associated with the Adobe Campaign Standard instance is the same as the Journey Optimizer Organization.
* **Can I use a Campaign Standard action with an Audience qualification or Read audience activity?** No. You cannot use a Campaign Standard action with an Audience qualification or Read audience activity.
* **Can a journey use both built-in channel actions and Campaign Standard actions?** No. A journey cannot use both.
* **Which reactions can a journey use for a Campaign Standard email?** For emails, journeys can react to clicked, sent, opened or failed messages.

**Troubleshooting:**

* **The transactional message is not visible in the Journey Optimizer interface:** If the event is published but the message is not, the message is not visible in the Journey Optimizer interface.
* **The transactional message is visible but not usable:** If the message is published but its associated event is not, it is visible in the Journey Optimizer interface but it is not usable.

**Related pages:**

* For the built-in channel actions that a journey cannot use together with Campaign Standard actions: [built-in channel actions](/help/using/building-journeys/journey-action.md)
* To use the Email, Push and Mobile message actions in a journey: [Campaign Standard actions](/help/using/building-journeys/using-adobe-campaign-standard.md)
* To react to tracking data of a Campaign Standard message: [Learn more about reactions events](/help/using/building-journeys/reaction-events.md)
* When using a third-party system to send messages: [Learn more about custom action configuration](/help/using/action/about-custom-action-configuration.md)

**Personas:**

* **developer:** Can paste the Adobe Campaign Standard instance URL in the URL field of the built-in AdobeCampaignStandard action. Can use Test the instance URL to verify the host and that the URL starts with https. Can use the same test to verify that the instance Organization is the same as the Journey Optimizer Organization. Where: "Configure the action".
* **admin:** Can configure the built-in AdobeCampaignStandard action, which must be configured for each sandbox. The page states that a capping rule of 4,000 calls per 5 minutes is automatically defined for Adobe Campaign Standard actions. Where: "Guardrails and limitations".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Select Configurations in the ADMINISTRATION menu section, then select Manage in the Actions section.
* **Success check:** Once this configuration is done, three actions are available in the Action category when designing a journey: Email, Push and Mobile message.

+++

<!-- ai-section-version: 1 | source-hash: 4ba0120d -->
