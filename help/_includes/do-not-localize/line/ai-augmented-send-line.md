---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Preview and validate a LINE message, resolve warnings and errors, request approval when required, and complete the journey or campaign configuration to send the message.

**Intents:**

* Preview a LINE message with Simulate content, using sample input data or AI auto-generation to test content variations.
* Preview a LINE message with test profiles from Simulate content > Simulate content (AEP profiles).
* Review the alerts shown at the top of the message editor and resolve all errors before continuing.
* In a journey, select Validate to display errors and warnings in the Alerts panel.
* Request approval for a campaign that is subject to an approval policy before sending the message.
* Activate the journey, or publish the campaign, after completing its configuration.

**Glossary:**

* **Simulate content** *(product-specific)*: Simulation option used to test content variations with sample input data or AI auto-generation.
* **Simulate content (AEP profiles)** *(product-specific)*: Simulation option, under Simulate content, used to preview the message with test profiles.
* **Warning**: Alert shown at the top of the message editor that gives a recommendation or best-practice suggestion.
* **Error**: Alert shown at the top of the message editor that identifies an issue that must be resolved.
* **Approval policy** *(product-specific)*: Policy created by an admin user. If your campaign is subject to an approval policy, you request approval before sending the message.

**Guardrails:**

* Errors must be resolved before you can test or activate the journey, or publish the campaign.
* Warnings do not prevent you from testing or sending the message.

**Prerequisites and permissions:**

* Make sure that LINE is enabled for your organization. If LINE is not available, contact your Adobe representative to request activation.
* Make sure that a LINE channel configuration is available in Journey Optimizer.
* Make sure that you have added a LINE message to a journey (an Action activity with the LINE channel selected) or to a campaign, and defined the message content.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform

**FAQ:**

* **What is the difference between Simulate content and Simulate content (AEP profiles)?** Simulate content tests content variations with sample input data or AI auto-generation; Simulate content (AEP profiles) previews the message with test profiles.
* **Do warnings prevent me from sending the LINE message?** No. Warnings are recommendations or best-practice suggestions and do not prevent you from testing or sending the message. Address them when they indicate that the message may not provide the intended customer experience.
* **Do I need approval before sending the message?** If your campaign is subject to an approval policy, request approval before sending the message. If no policy applies, you can activate the campaign without approval.
* **What do I do when I cannot activate the journey or publish the campaign?** Return to the message editor and resolve any remaining errors.
* **How do I send the LINE message once it is ready?** Return to the journey or campaign that contains the message and complete its configuration, then activate the journey or publish the campaign.

**Related pages:**

* To set up the LINE channel configuration: [Configure the LINE channel](/help/using/line/line-configuration.md)
* To add the LINE message and define its content: [Create a LINE message](/help/using/line/create-line.md)
* For detailed information about previewing and testing content: [Preview and test content](/help/using/content-management/preview-test.md)
* To validate a journey and display errors and warnings in the Alerts panel: [Publish your journey](/help/using/building-journeys/publish-journey.md#validate)
* To request approval for a campaign subject to an approval policy: [Learn how to request approval](/help/using/test-approve/gs-approval.md)
* Related LINE task: [Get started with LINE](/help/using/line/get-started-line.md)

**Personas:**

* **marketer:** Can preview a LINE message with Simulate content to test content variations with sample input data or AI auto-generation. Can preview the message with test profiles from Simulate content > Simulate content (AEP profiles). Can review the alerts shown at the top of the message editor. Can select Validate in a journey to display errors and warnings in the Alerts panel. Can complete the journey configuration and activate the journey, or complete the campaign configuration and publish the campaign. The page states that errors identify issues that must be resolved before testing or activating the journey, or publishing the campaign. Where: "Intents".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** After you define your message content, use Simulate content to preview the message before sending it.
* **Success check:** The message content and personalized values are displayed as expected in each variation.
* **Previous:** Before you start, a LINE channel configuration is available in Journey Optimizer: [Configure the LINE channel](/help/using/line/line-configuration.md); Before you start, you have added a LINE message to a journey or campaign and defined the message content: [Create a LINE message](/help/using/line/create-line.md)

+++

<!-- ai-section-version: 1 | source-hash: 04a94b77 -->
