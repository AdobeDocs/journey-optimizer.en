---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Seed lists in Journey Optimizer enable you to automatically include specific seed addresses in your email deliveries, for monitoring and mailing list protection.

**Intents:**

* Create a seed list from the Administration > Channels > Email settings > Seed list menu, with a name, the channel, a test profile and seed addresses.
* Add seed addresses to a seed list by importing a CSV file, by manually entering email addresses, or by combining both options.
* Use a seed list in a campaign or journey by selecting it in a configuration created with the Email channel, then selecting that configuration in the campaign or journey.
* Search seed lists by name, and/or filter them on the user who created the list or on the creation date.
* Edit a seed list by selecting its name, or permanently remove an entry with Delete.
* Monitor the email copies sent out to ensure that all display formats, images and links are correct, and keep track of the actual messages sent out to your recipients.

**Glossary:**

* **Seed list** *(product-specific)*: A list of seed addresses that, when selected in a specific campaign or journey, are included at the delivery execution time.
* **Seed address** *(product-specific)*: A recipient belonging to internal stakeholders, stored in the system. Seed addresses are used to target recipients who do not match the defined target criteria, so that recipients who are out of the delivery scope can receive the delivery, as any other target recipient would.
* **Test profile (in a seed list)**: The profile selected when creating a seed list. It is only used to display the personalization data in the message sent to the seed addresses.
* **Mailing list protection**: Inserting seed addresses into your mailing list lets you be noticed if it is being used by a third party, as the seed addresses it contains will receive the deliveries sent to your mailing list.

**Guardrails:**

* The total number of addresses in a seed list cannot exceed 300, whether the addresses come from a CSV file, manual entry, or both (hard limit).
* Seed list names must begin with a letter (A-Z) and include only alpha-numeric characters or special characters ( _, ., -).
* Only one test profile can be selected at a time in a seed list.
* Only one seed list can be selected at a time in a configuration.
* It is not possible to delete a seed list which is used in an active campaign or journey, or which is associated with a channel configuration.
* Messages sent to seed addresses are not included in journey or campaign reports.
* Separate seed emails are not sent for conditional content.

**Prerequisites and permissions:**

* To be able to view, edit and manage seed lists, you must have the Manage Seedlist permission.

**Applicability:**

* Applies: the email channel. Currently this feature only applies to the email channel, and only the email channel is available when creating a seed list.

**Terminology:**

* Canonical name: Seed list — variants: seed lists
* Do not confuse: "seed address" ≠ "real profile" ≠ "test profile". Seed addresses are not real profiles nor test profiles, as they do not include any profile details.
* Do not confuse: "Test mode" ≠ "preview and test". Test mode journeys do not send emails to the seed list; to check your email content, use the preview and test functionality before sending your message.

**FAQ:**

* **Are messages sent to seed addresses included in reports?** No. Messages sent to seed addresses are not included in journey or campaign reports.
* **When do seed addresses receive the email?** Each time an email message is sent out to your customers through the campaign or journey, the email addresses on the selected seed list also receive it in the same conditions, at the same time and with the same content as the targeted recipients.
* **Do seed addresses receive emails from recurring journeys?** Yes. For recurring journeys, the email delivery is sent to the seed addresses at every journey execution, provided that at least one profile reaches the Action activity with the Email channel selected.
* **How are message variants handled for seed addresses?** Variants are supported, including multilingual and experimentation variants. Each seed address receives a single copy of every variant of the same message, for example different versions from a content experiment.
* **Why can I not delete a seed list?** A seed list cannot be deleted when it is used in an active campaign or journey, or when it is associated with a channel configuration. Deactivate the campaign or journey, or edit it to use another configuration that does not have the seed list selected, and remove the seed list from the channel configuration.
* **How many addresses can a seed list contain?** You can combine a CSV file import and manual entry, but the total number of addresses in a seed list cannot exceed 300.

**Examples:**

* Marketing manager: you want all your team members to receive copies of sent messages at the same time as your customers, so that your team can ensure that messages are sent out with the expected layout, active URLs, correct text and images.
* Product owner: you need to keep track of actual messages sent out to customers; your team and leadership may be interested in some campaigns and need to be added on an ad hoc basis to receive copies of messages at the delivery time.

**Related pages:**

* For different versions of a message from a content experiment: [content experiment](/help/using/content-management/get-started-experiment.md)
* To create a configuration with the Email channel and select the seed list in it: [Configure email settings](/help/using/email/email-settings.md)
* To select the configuration that includes the seed list: [configuration](/help/using/configuration/channel-surfaces.md)
* To create a campaign: [campaign](/help/using/campaigns/create-campaign.md)
* To create a journey: [journey](/help/using/building-journeys/journey-gs.md)
* To activate a campaign: [campaign](/help/using/campaigns/review-activate-campaign.md)
* To publish a journey: [journey](/help/using/building-journeys/publish-journey.md)
* For Test mode journeys: [Test mode](/help/using/building-journeys/testing-the-journey.md)
* To check your email content before sending your message: [preview and test](/help/using/content-management/preview-test.md)

**Personas:**

* **marketer:** Can create a seed list from the Administration > Channels > Email settings > Seed list menu by selecting Create seed list. Can fill in a name, the channel, a test profile and the seed addresses. Can import a CSV file or manually enter email addresses, or combine both options. The page states that the total number of addresses in a seed list cannot exceed 300. Where: "Create a seed list".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Access the Administration > Channels > Email settings > Seed list menu and select Create seed list.
* **Success check:** The newly created seed list displays in the Seed list screen.

+++

<!-- ai-section-version: 1 | source-hash: b1c06b06 -->
