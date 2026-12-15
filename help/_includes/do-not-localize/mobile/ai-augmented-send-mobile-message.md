---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Learn how to preview, validate, and send your Mobile messages in Adobe Journey Optimizer, including checking character encoding and limits and resolving alerts before delivery.

**Intents:**

* Preview a Mobile message with sample input data or AI auto-generation using Simulate content.
* Preview a Mobile message with test profiles by selecting Simulate content (AEP profiles) from the Simulate content dropdown.
* Use the character count displayed in either simulation method to plan and manage Mobile messages.
* Check the alerts in the upper section of the editor and resolve the errors that prevent testing or activating the journey, or publishing the campaign.
* Send a Mobile message by completing the configuration of the journey or campaign.

**Glossary:**

* **Simulate content** *(product-specific)*: Simulation method to test content variations with sample input data or AI auto-generation.
* **Simulate content (AEP profiles)** *(product-specific)*: Simulation method, selected from the Simulate content dropdown, to preview the message with test profiles.
* **Character count** *(product-specific)*: Count displayed when accessing either simulation method from Simulate content, to assist in planning and managing Mobile messages. It does not reflect variations introduced by dynamic personalization or non-GSM 7-bit special characters.
* **Warnings** *(product-specific)*: Alerts that refer to recommendations and best practices, for example when the Mobile message is empty or when character limits may be exceeded with dynamic content.
* **Errors** *(product-specific)*: Alerts that prevent you from testing or activating the journey, or publishing the campaign, as long as they are not resolved.

**Guardrails:**

* Journey Optimizer uses UTF-8 encoding in its SMS editor, which allows you to type or paste double-byte or Unicode characters. These characters are then transmitted to the service provider for delivery.
* Most SMS providers use GSM 7-bit encoding for standard messages with a 160-character limit, and switch to UTF-16 (UCS-2) with a 70-character limit when non-GSM characters are detected.
* SMS character limits stated with the warnings: 160 characters per segment (GSM 7-bit), 70 for Unicode/emojis, up to 1500 characters total.
* Journey Optimizer SMS delivery reporting does not account for concatenated messages and dynamic personalization, and may not reflect the actual number of messages sent from the provider. For detailed usage and billing information, contact your Adobe representative.
* Twilio and Sinch only support phone numbers in E.164 format.

**Prerequisites and permissions:**

* If your campaign is subject to an approval policy, you need to request approval to be able to send your Mobile messages.

**Terminology:**

* Canonical name: Mobile message — variants: SMS
* Canonical name: Adobe Experience Platform — Acronym: AEP

**FAQ:**

* **How can I preview my Mobile message?** Select Simulate content to test content variations with sample input data or AI auto-generation, or select Simulate content, then Simulate content (AEP profiles) from the dropdown to preview with test profiles.
* **Does the character count include dynamic personalization?** No. The character count does not reflect variations introduced by dynamic personalization or non-GSM 7-bit special characters.
* **What is the difference between warnings and errors?** Warnings refer to recommendations and best practices. Errors prevent you from testing or activating the journey, or publishing the campaign, as long as they are not resolved.
* **Does SMS delivery reporting show the actual number of messages sent?** Journey Optimizer SMS delivery reporting does not account for concatenated messages and dynamic personalization, so it may not reflect the actual number of messages sent from the provider. For detailed usage and billing information, contact your Adobe representative.
* **Why does the character limit alert appear when my simulated message is shorter?** Validation calculates the maximum possible length for all possible profile data, while simulation shows actual output for one test profile.
* **How do I send my Mobile message?** When your Mobile message is ready, complete the configuration of your journey or campaign to send it.

**Troubleshooting:**

* "The SMS text character limit has been exceeded": this alert may appear even when your simulated message is shorter. Cause: validation calculates the maximum possible length by evaluating all conditional branches, personalization fields, and dynamic content at their longest. Validation calculates maximum length for all possible profile data, while simulation shows actual output for one test profile.

**Best practices:**

* To improve your deliverability, use the phone numbers in the formats supported by the provider.

**Related pages:**

* To simulate content variations with sample input data or AI auto-generation: [Learn how to simulate content variations](/help/using/test-approve/simulate-sample-input.md)
* For detailed information on how to preview and test content: [Content Management](/help/using/content-management/preview-test.md)
* For best practices for minimizing SMS billing overages: [SMS Best Practices for Character Optimization](/help/using/mobile/mobile-cost-optimization.md)
* To request approval when your campaign is subject to an approval policy: [Get started with journeys & campaigns approval](/help/using/test-approve/gs-approval.md)
* To complete the configuration of a journey to send the message: [journey](/help/using/building-journeys/journey-gs.md)
* To complete the configuration of a campaign to send the message: [campaign](/help/using/campaigns/create-campaign.md)
* To configure the SMS channel: [Configure SMS channel](/help/using/mobile/mobile-configuration.md)
* For SMS, RCS, and MMS reports: [SMS/RCS/MMS reports](/help/using/reports/journey-global-report-cja-sms.md)
* To create a Mobile message: [Create a Mobile message](/help/using/mobile/create-mobile-message.md)
* To add a message in a journey: [Add a message in a journey](/help/using/building-journeys/journey-action.md)

**Personas:**

* **marketer:** Can select Simulate content to test content variations with sample input data or AI auto-generation. Can select Simulate content (AEP profiles) from the Simulate content dropdown to preview with test profiles. Can view the character count displayed when accessing either simulation method from Simulate content. Can check alerts in the upper section of the editor, where errors prevent testing or activating the journey, or publishing the campaign, as long as they are not resolved. Can complete the configuration of the journey or campaign to send the Mobile message when it is ready. The page states that character limits are 160 characters per segment (GSM 7-bit), 70 for Unicode/emojis, up to 1500 characters total. Where: "Validate your content".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Select Simulate content to test content variations with sample input data or AI auto-generation.
* **Next:** When your Mobile message is ready and you send it through a journey: [journey](/help/using/building-journeys/journey-gs.md); When your Mobile message is ready and you send it through a campaign: [campaign](/help/using/campaigns/create-campaign.md)

+++

<!-- ai-section-version: 1 | source-hash: 0c4158da -->
