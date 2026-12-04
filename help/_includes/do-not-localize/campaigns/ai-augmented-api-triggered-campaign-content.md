---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to design the content of an API triggered campaign, attach personalized PDF files, personalize the message with contextual data passed in the API payload, and test the content.

**Intents:**

* Configure the message content from the Content tab or with the Edit content button of an API triggered campaign.
* Create the message content for the channel selected in the campaign: Email, Mobile message or Push notification.
* Include static and personalized PDF attachments in a transactional API-triggered email campaign.
* Personalize an API triggered campaign message with contextual data passed in the API payload, using the personalization editor.
* Preview and test the API triggered campaign content with Simulate content or Simulate content (AEP profiles).

**Glossary:**

* **Contextual data** *(product-specific)*: additional data passed into the API payload of an API triggered campaign that you can leverage to personalize the message.
* **`{{context.<contextualAttribute>}}`** *(product-specific)*: the syntax used in the personalization editor to add contextual data to the message, where `<contextualAttribute>` should match the name of the variable in the API payload that contains the data.
* **High Throughput campaigns** *(product-specific)*: API triggered campaigns that do not rely on Adobe profiles; all personalization must be included in the API payload as context data.
* **Simulate content** *(product-specific)*: the simulation method that tests content variations with sample input data or AI auto-generation.
* **Simulate content (AEP profiles)** *(product-specific)*: the simulation method, selected from the Simulate content dropdown, that previews the content with test profiles.

**Guardrails:**

* The contextual attributes passed into the request cannot exceed 200kb (hard limit) and are always considered of type string.
* The `context.system` syntax is restricted to Adobe internal usage only, and should not be used to pass contextual attributes.
* For now, no contextual attribute is available for use in the left rail menu: attributes must be typed directly in the personalization expression, with no check performed by Journey Optimizer.
* Because no check is performed, make sure the contextual attribute path entered manually in the expression matches the payload structure exactly, including nesting and key names.
* Unlike profile-enabled events, the contextual data passed in the REST API is used for one-off communication and is not stored against profile. At maximum, a profile is created with the namespace details, if it was found missing.
* Using a large number or heavy contextual data in the content may impact performance.
* Decisioning based on context attributes is not supported in API triggered campaigns. This capability is available in Limited Availability. Contact your Adobe representative to gain access.
* For transactional API-triggered email campaigns, an email can include up to five PDF attachments, including both static and personalized attachments.
* The High Throughput mode is available only for the email channel, across all regions except Switzerland.
* High Throughput channel configurations themselves do not support contextual or profile-based personalization.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Contextual data — variants: context data
* Canonical name: API triggered campaign — variants: API-triggered campaign

**FAQ:**

* **How do I add data from the API payload to an API triggered campaign message?** Pass the data into the API payload and add it in the message with the personalization editor, using the `{{context.<contextualAttribute>}}` syntax.
* **Can I select contextual attributes in the left rail menu?** No. For now, no contextual attribute is available in the left rail menu: type the attributes directly in the personalization expression.
* **Is the contextual data stored against the profile?** No. The contextual data passed in the REST API is used for one-off communication and is not stored against profile.
* **How many PDF attachments can a transactional API-triggered email campaign include?** Up to five PDF attachments in an email, including both static and personalized attachments. Each recipient can receive different personalized PDFs.
* **How do I preview and test API triggered campaign content?** Select Simulate content to test content variations with sample input data or AI auto-generation, or select Simulate content, then Simulate content (AEP profiles) from the dropdown to preview with test profiles.
* **Which channel supports High Throughput campaigns?** The email channel, across all regions except Switzerland.

**Examples:**

* Password reset in an API triggered campaign: customers want to reset their password, and the password reset URL is generated in a third-party tool. The generated URL is passed into the API payload and added into the message.

**Related pages:**

* To create email content: [Email](/help/using/email/create-email.md)
* To create mobile message content: [Mobile message](/help/using/mobile/create-mobile-message.md)
* To create push notification content: [Push notification](/help/using/push/create-push.md)
* For High Throughput campaigns and their guardrails: [High Throughput campaigns](/help/using/campaigns/api-triggered-high-throughput.md)
* To attach personalized PDF files: [Learn how to attach personalized PDF files](/help/using/email/pdf-attachments.md#personalized-attachments)
* To preview and test content: [Learn how to preview and test content](/help/using/content-management/preview-test.md)
* To define the campaign audience once the campaign configuration and content are ready: [Define the API triggered campaign audience](/help/using/campaigns/api-triggered-campaign-audience.md)

**Personas:**

* **developer:** Can pass additional data into the API payload and add it in the message with the personalization editor, using the `{{context.<contextualAttribute>}}` syntax. The page states that the contextual attributes passed into the request cannot exceed 200kb and are always considered of type string. Where: "Personalize content using contextual data".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Navigate to the Content tab or select the Edit content button to configure the message content.

+++

<!-- ai-section-version: 1 | source-hash: 68c761ef -->
