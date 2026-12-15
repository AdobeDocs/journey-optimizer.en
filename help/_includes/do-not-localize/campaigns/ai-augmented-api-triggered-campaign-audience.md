---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** In the Audience tab of an API triggered campaign, you define the audience, the identity type, automatic profile creation at campaign execution, and webhooks for real-time delivery status.

**Intents:**

* Select an Adobe Experience Platform audience for a Marketing API triggered campaign.
* Understand that the targeted profiles of a Transactional API triggered campaign are defined in the API call.
* Choose the identity type used to identify the individuals from the selected audience.
* Create unknown profiles automatically when the campaign is executed.
* Enable webhooks to receive real-time feedback on the execution status of Transactional API triggered campaign messages.

**Glossary:**

* **Audience tab** *(product-specific)*: The tab of an API triggered campaign where you define the campaign audience.
* **Select audience** *(product-specific)*: The button that displays the list of available Adobe Experience Platform audiences for a Marketing API triggered campaign.
* **Identity type** *(product-specific)*: The field where you choose the type of key used to identify the individuals from the selected audience. You can use an existing identity type or create a new one using the Adobe Experience Platform Identity Service.
* **Create new profiles** *(product-specific)*: The option that, when toggled on, creates a profile that does not exist in the database when the campaign is executed, so that the message can be sent to this profile.
* **AJO Interactive Messaging Profile Dataset** *(product-specific)*: The dataset in which unknown profiles are created. They are created in three default namespaces (email, phone and ECID), respectively for each outbound channel (Email, Mobile and Push). With a custom namespace, the identity is created with the same custom namespace.
* **Enable webhooks** *(product-specific)*: The option that sends delivery status events to a configured webhook, to receive real-time feedback on the execution status of your messages.
* **Feedback Webhook** *(product-specific)*: The Administration / Channels / Feedback Webhook menu where webhook configurations are managed centrally. From there, administrators can create and edit webhook endpoints.

**Guardrails:**

* A single API call of a Transactional API triggered campaign supports up to 20 unique recipients.
* Each recipient must have a unique user ID. Duplicate user IDs are not permitted.
* Only one identity type is allowed per campaign.
* Individuals belonging to a segment that does not have the selected identity type among their different identities cannot be targeted by the campaign.
* The Create new profiles option is provided for very small volume profile creation in a large volume transactional sending use case, with the bulk of profiles already existing in Platform.

**Applicability:**

* Select audience: applies to Marketing API triggered campaigns.
* Targeted profiles defined in the API call: applies to Transactional API triggered campaigns.
* Enable webhooks: applies to Transactional API triggered campaigns.
* Audiences and attributes from audience composition: currently unavailable for use with Healthcare Shield or Privacy and Security Shield.
* Profile creation at execution: not available for High Throughput campaigns, as this mode does not rely on Adobe profiles. The system does not check whether the profiles exist or not.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Create new profiles — variants: profile creation at campaign execution, profile creation at execution
* Canonical name: Enable webhooks
* Do not confuse: "Marketing API triggered campaigns" (audience selected with Select audience) ≠ "Transactional API triggered campaigns" (targeted profiles defined in the API call).
* Do not confuse: "Enable webhooks" (the campaign option that sends delivery status events) ≠ "Feedback Webhook" (the Administration / Channels / Feedback Webhook menu where webhook configurations are managed).

**FAQ:**

* **Q: How do I define the audience of a Transactional API triggered campaign?** A: The targeted profiles need to be defined in the API call. A single API call supports up to 20 unique recipients.
* **Q: Can two recipients in the same API call have the same user ID?** A: No. Each recipient must have a unique user ID, and duplicate user IDs are not permitted.
* **Q: How many identity types can a campaign use?** A: Only one identity type is allowed per campaign.
* **Q: What happens to unknown profiles when Create new profiles is disabled?** A: Unknown profiles are rejected for any sending and the API call fails.
* **Q: Where are unknown profiles created?** A: In the AJO Interactive Messaging Profile Dataset dataset, in the default namespace of each outbound channel, or in the same custom namespace if you use one.
* **Q: Where are webhook configurations managed?** A: Centrally, in the Administration / Channels / Feedback Webhook menu, where administrators can create and edit webhook endpoints.

**Troubleshooting:**

* **The API call fails for an unknown profile:** Cause: the Create new profiles option is disabled, so unknown profiles are rejected for any sending. Resolution: toggle the Create new profiles option on to activate profile creation at campaign execution.

**Examples:**

* Profile creation at campaign execution: an unknown user tries to reset password on your website, and you need to send a transactional message to a profile that does not exist in the system.

**Related pages:**

* To learn about audiences: [Learn more about audiences](/help/using/audience/about-audiences.md)
* For audience composition, which is unavailable with Healthcare Shield or Privacy and Security Shield: [audience composition](/help/using/audience/get-started-audience-orchestration.md)
* For other guardrails and limitations: [API triggered campaign guardrails](/help/using/campaigns/api-triggered-campaigns.md)
* For the mode in which profile creation at execution is not available: [High Throughput campaigns](/help/using/campaigns/api-triggered-high-throughput.md)
* To create the webhooks used by Enable webhooks: [Learn how to create Feedback Webhooks](/help/using/configuration/feedback-webhooks.md)

**Personas:**

* **developer:** Can define the targeted profiles of a Transactional API triggered campaign in the API call. A single API call supports up to 20 unique recipients, and each recipient must have a unique user ID. The page states that if the Create new profiles option is disabled, unknown profiles are rejected for any sending and the API call will fail. Where: "Select the audience".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Use the Audience tab to define the campaign audience.
* **Next:** Once your campaign configuration and content are ready, you can schedule its execution: [Schedule an API triggered campaign](/help/using/campaigns/api-triggered-campaign-schedule.md)

+++

<!-- ai-section-version: 1 | source-hash: 88379ef2 -->
