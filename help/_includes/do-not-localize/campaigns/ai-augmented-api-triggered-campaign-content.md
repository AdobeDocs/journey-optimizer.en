---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to design, personalize with contextual data passed in the API payload, and test the content of an API triggered campaign.

**Intents:**

* Open the content of an API triggered campaign from the Content tab or the Edit content button.
* Design the message content for the Email, Mobile message or Push notification channel.
* Attach personalized PDF files to a transactional API-triggered email campaign.
* Personalize the message with contextual data passed in the API payload, using the `{{context.<contextualAttribute>}}` syntax.
* Preview and test the content with Simulate content or Simulate content (AEP profiles).

**Glossary:**

* **Contextual data** *(product-specific)*: additional data passed into the API payload and leveraged to personalize the message. Unlike profile-enabled events, it is used for one-off communication and is not stored against the profile. At maximum, a profile is created with the namespace details, if it was found missing.
* **Contextual attribute** *(product-specific)*: a variable of the API payload, referenced in the message with `{{context.<contextualAttribute>}}`, where `<contextualAttribute>` should match the name of the variable in the API payload that contains the data.
* **High Throughput campaigns** *(product-specific)*: a mode of API triggered campaigns that does not rely on Adobe profiles; all personalization must be included in the API payload as context data.
* **Simulate content** *(product-specific)*: the button used to test content variations with sample input data or AI auto-generation.
* **Simulate content (AEP profiles)** *(product-specific)*: the option selected from the Simulate content dropdown to preview the content with test profiles.

**Guardrails:**

* The contextual attributes passed into the request cannot exceed 200kb (hard limit) and are always considered of type string.
* The `context.system` syntax is restricted to Adobe internal usage only, and should not be used to pass contextual attributes.
* For now, no contextual attribute is available for use in the left rail menu: attributes must be typed directly in the personalization expression, and Journey Optimizer performs no check.
* Using a large number or heavy contextual data in your content may impact performance.
* Decisioning based on context attributes is not supported in API triggered campaigns. This capability is available in Limited Availability: contact your Adobe representative to gain access.
* High Throughput channel configurations do not support contextual or profile-based personalization.
* For transactional API-triggered email campaigns, an email can include up to five PDF attachments, including both static and personalized attachments. Each recipient can receive different personalized PDFs.

**Applicability:**

* High Throughput mode: applies to the email channel only, across all regions except Switzerland.

**Terminology:**

* Canonical name: API triggered campaign — variants: API-triggered campaign.
* Canonical name: Adobe Experience Platform — Acronym: AEP (used in the option name Simulate content (AEP profiles)).
* Do not confuse: "Simulate content" (sample input data or AI auto-generation) ≠ "Simulate content (AEP profiles)" (test profiles).
* Do not confuse: contextual data passed in the REST API (one-off communication, not stored against profile) ≠ profile-enabled events.

**FAQ:**

* **How do I add contextual data to the message?** Pass the data into the API payload, then add it in your message using the personalization editor with the `{{context.<contextualAttribute>}}` syntax.
* **Can I pick contextual attributes from the left rail menu?** For now, no. Attributes must be typed directly in your personalization expression, with no check being performed by Journey Optimizer.
* **What is the size limit for contextual attributes?** The contextual attributes passed into the request cannot exceed 200kb and are always considered of type string.
* **Is the contextual data stored against the profile?** No. It is used for one-off communication and not stored against profile.
* **Can I use decisioning based on context attributes?** It is not supported in API triggered campaigns. It is available in Limited Availability: contact your Adobe representative to gain access.
* **How many PDF attachments can a transactional API-triggered email include?** Up to five, including both static and personalized attachments.

**Examples:**

* Password reset (API triggered campaigns): a customer wants to reset their password, and a password reset URL is generated in a third-party tool. You pass the generated URL into the API payload and add it to the message.

**Best practices:**

* Because no check is performed, make sure the contextual attribute path entered manually in your expression matches the payload structure exactly, including nesting and key names.

**Related pages:**

* To create the message content for the email channel: [Email](/help/using/email/create-email.md)
* To create the message content for the mobile message channel: [Mobile message](/help/using/mobile/create-mobile-message.md)
* To create the message content for the push channel: [Push notification](/help/using/push/create-push.md)
* For High Throughput campaigns and their guardrails: [High Throughput campaigns](/help/using/campaigns/api-triggered-high-throughput.md)
* For other guardrails and limitations: [API triggered campaign guardrails](/help/using/campaigns/api-triggered-campaigns.md)
* To attach personalized PDF files: [Learn how to attach personalized PDF files](/help/using/email/pdf-attachments.md)
* To preview and test content: [Learn how to preview and test content](/help/using/content-management/preview-test.md)

**Personas:**

* **developer:** Can pass additional data into the API payload and add it to the message with the `{{context.<contextualAttribute>}}` syntax, matching the name of the payload variable. The page states that the contextual attributes passed into the request cannot exceed 200kb and are always considered of type string. Where: "Personalize content using contextual data".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Navigate to the Content tab or select the Edit content button to configure the message content.
* **Next:** Once your content is defined, to preview and test it with Simulate content: [Learn how to preview and test content](/help/using/content-management/preview-test.md)

+++

<!-- ai-section-version: 1 | source-hash: d12708db -->
