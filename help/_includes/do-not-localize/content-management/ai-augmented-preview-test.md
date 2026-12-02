---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The page explains how to preview and test message content in Adobe Journey Optimizer with the Simulate content button, using sample input data or test profiles, before sending the message.

**Intents:**

* Preview message content before sending the message, to ensure that it is accurate and free of errors both in content and personalization settings.
* Test content variations using sample input data by selecting Simulate content.
* Preview content with test profiles by selecting Simulate content (AEP profiles) from the Simulate content dropdown.
* Send test deliveries of email messages to specific recipients or subscribers for testing and validation, and check their rendering in popular desktop, mobile and web-based clients.
* Evaluate general content quality aspects such as readability and effectiveness.
* For API-triggered and Action (scheduled) campaigns, send proofs programmatically using the Simulations API.

**Glossary:**

* **Simulate content** *(product-specific)*: The button accessible from the edit content screen of your message, or from the email and web designers for the email and web channels; selecting it tests content variations using sample input data.
* **Simulate content variations** *(product-specific)*: The default way to test content, with variants of your content created from sample input data (entered manually or uploaded from a CSV / JSON file), with AI auto-generation, or from simulated users.
* **Simulate content (AEP profiles)** *(product-specific)*: The option you select from the dropdown, after selecting Simulate content, to simulate content with test profiles. If you have added personalized fields, you can check how they are displayed using test profile data.

**Guardrails:**

* When previewing a message or sending proofs, only profile personalization data is displayed. Personalization based on context data, such as event information, can only be tested in the context of a journey.
* Mirror page links are not active in proofs, including proofs sent from test profiles or from content variations tested with sample input data. Proofs let you validate content, rendering, and personalization, but not the mirror page link, which only activates in final messages.
* Sending proofs programmatically using the Simulations API is not supported for Orchestrated campaigns.

**Prerequisites and permissions:**

* You need to have the Manage Simulate Content permission included in the Content Library Manager product profile.
* To send proofs, you must have Approve and publish permissions for the specific resource (campaign or journey) associated with the email.
* To send proofs in a journey, the Publish journey permission is also required.
* Sending a proof from a standalone content template currently also requires the Manage Messages Preview and Test permission.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Simulate content — variants: Simulate Content

**FAQ:**

* **What does selecting Simulate content do by default?** Selecting Simulate content tests content variations using sample input data. To preview with test profiles, select Simulate content (AEP profiles) from the dropdown.
* **Can I send proofs and check email rendering with both methods?** Yes. You can send proofs and check email rendering with either Simulate content or Simulate content (AEP profiles).
* **Which profile attributes can be used to create variants?** All the profile attributes used in your content for personalization are automatically detected by the system and can be used for your tests to create multiple variants.
* **Is personalization based on context data displayed when previewing or sending proofs?** No. Only profile personalization data is displayed. Personalization based on context data, such as event information, can only be tested in the context of a journey.
* **Are mirror page links active in proofs?** No. Mirror page links are not active in proofs; the mirror page link only activates in final messages.
* **Can I send proofs programmatically?** For API-triggered and Action (scheduled) campaigns, you can send proofs programmatically using the Simulations API. This is not supported for Orchestrated campaigns.

**Troubleshooting:**

* Timeouts or error messages when simulating or rendering proofs for emails containing multiple conditional variants: Journey Optimizer may require more processing time for emails containing multiple conditional variants. Consider reducing the total number of variants or simplifying conditional rules.

**Related pages:**

* For content quality validation: [Learn more about content quality validation](/help/using/content-management/brands-score.md)
* If you use Simulate Content from an Orchestrated campaign channel activity: [Check and test your content](/help/using/orchestrated/activities/channels.md)
* To simulate content variations: [Simulate content variations](/help/using/test-approve/simulate-content-variations.md)
* To simulate content variations in the classic experience: [Simulate content variations (classic experience)](/help/using/test-approve/simulate-sample-input.md)
* To simulate content with test profiles: [Select test profiles](/help/using/content-management/test-profiles.md)
* To preview content with test profiles: [Preview using test profiles](/help/using/content-management/preview.md)
* To send email proofs: [Send email proofs](/help/using/content-management/proofs.md)
* To check email rendering: [Check email rendering](/help/using/content-management/rendering.md)
* For the Content Library Manager product profile: [Journey Optimizer built-in Roles](/help/using/administration/ootb-product-profiles.md)
* For the permissions required to send proofs: [Learn more about permissions](/help/using/administration/ootb-permissions.md)
* To test personalization based on context data in the context of a journey: [Personalization use case: order status notification](/help/using/personalization/personalization-use-case.md)
* For conditional content: [Create dynamic content](/help/using/personalization/dynamic-content.md)
* For the mirror page: [Track your messages](/help/using/email/message-tracking.md)
* If a preview or test returns an error code: [Proof and simulation errors](/help/using/content-management/proof-simulation-errors.md)

**Personas:**

* **marketer:** Can select Simulate content, from the edit content screen or the email and web designers, to test content variations using sample input data. Can select Simulate content (AEP profiles) from the dropdown to preview content with test profiles. Can send proofs and check email rendering with either method. Can create variants from sample input data entered manually or uploaded from a CSV / JSON file, with AI auto-generation, or from simulated users. The page states that personalization based on context data, such as event information, can only be tested in the context of a journey. Where: "Testing using test profile data or sample input data".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Select Simulate content from the edit content screen of your message.

+++

<!-- ai-section-version: 1 | source-hash: 5ca0cf8d -->
