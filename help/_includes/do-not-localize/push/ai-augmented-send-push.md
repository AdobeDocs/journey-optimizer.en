---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Learn how to preview, validate, and send your push notification in Adobe Journey Optimizer.

**Intents:**

* Preview push notification content with Simulate content to test content variations with sample input data or AI auto-generation.
* Preview push notification content with test profiles by selecting Simulate content (AEP profiles) from the Simulate content dropdown, then select the type of device: iOS, Android, or Web.
* Check the alerts in the upper section of the editor and resolve the errors that prevent testing or activating the journey.
* Request approval to be able to send the push notification when the campaign is subject to an approval policy.
* Complete the configuration of the journey or campaign to send the push notification when the push message is ready.

**Glossary:**

* **Simulate content:** Simulation method to test content variations with sample input data or AI auto-generation. *(product-specific)*
* **Simulate content (AEP profiles):** Simulation method, selected from the Simulate content dropdown, to preview content with test profiles. *(product-specific)*
* **Warnings:** Alerts in the upper section of the editor that refer to recommendations and best practices.
* **Errors:** Alerts in the upper section of the editor that prevent you from testing or activating the journey as long as they are not resolved.

**Guardrails:**

* The push notification size cannot exceed 4KB (hard limit).

**Prerequisites and permissions:**

* If your campaign is subject to an approval policy, you need to request approval in order to be able to send your push notification.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Push notification — variants: push message

**FAQ:**

* **How can I preview my push notification with test profiles?** Select Simulate content, then select Simulate content (AEP profiles) from the dropdown.
* **Which alerts prevent me from testing or activating the journey?** Errors prevent you from testing or activating the journey as long as they are not resolved.
* **How do I send my push notification?** When your push message is ready, complete the configuration of your journey or campaign to send it.

**Troubleshooting:**

* `The push version of the message is empty`: this error is displayed when the push notification body or title is missing.
* `configuration doesn't exist`: you cannot use your message if the configuration you have selected is deleted after the message creation. If this error occurs, select another configuration in the message Properties.
* `Push iOS/Android payload has exceeded limit of 4KB`: to respect the push notification size limit, try to reduce the use of images or emojis.

**Related pages:**

* To simulate content variations: [Learn how to simulate content variations](/help/using/test-approve/simulate-sample-input.md)
* For detailed information on how to preview and test content: [Preview & test your content](/help/using/content-management/preview-test.md)
* To define and manage push notification content: [Create a push notification](/help/using/push/create-push.md)
* For more about channel configurations: [Set up channel configurations](/help/using/configuration/channel-surfaces.md)
* To request approval when your campaign is subject to an approval policy: [Get started with journeys & campaigns approval](/help/using/test-approve/gs-approval.md)
* To complete the configuration of your journey and send the push message: [Create your first journey](/help/using/building-journeys/journey-gs.md)
* To complete the configuration of your campaign and send the push message: [Add a message in a campaign](/help/using/campaigns/create-campaign.md)
* To configure the push channel for mobile: [Configure push channel for mobile](/help/using/push/push-configuration.md)
* To configure the push channel for web: [Configure push channel for web](/help/using/push/push-configuration-web.md)
* For the push notification report: [Push notification report](/help/using/reports/journey-global-report-cja-push.md)
* To add a message in a journey: [Add a message in a journey](/help/using/building-journeys/journey-action.md)

**Personas:**

* **marketer:** Can select Simulate content to test content variations of the push notification with sample input data or AI auto-generation. Can select Simulate content (AEP profiles) from the Simulate content dropdown to preview with test profiles, then select the iOS, Android, or Web device type. Must check the alerts (warnings and errors) in the upper section of the editor, because some alerts can prevent sending the message. Can complete the configuration of the journey or campaign to send the push message when it is ready. The page states that the push notification size cannot exceed 4KB. Where: "Preview your push notification".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Select Simulate content to preview the content of your push notification once your message content has been defined.
* **Next:** When your push message is ready, complete the configuration of your journey to send it: [journey](/help/using/building-journeys/journey-gs.md); When your push message is ready, complete the configuration of your campaign to send it: [campaign](/help/using/campaigns/create-campaign.md)

+++

<!-- ai-section-version: 1 | source-hash: af458785 -->
