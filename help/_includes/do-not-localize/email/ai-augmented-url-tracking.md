---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** When configuring a new email channel configuration, you can define URL tracking parameters that are appended to the end of the URLs included in your email message content, to measure the effectiveness of your marketing efforts across channels.

**Intents:**

* Define URL tracking parameters when configuring a new email channel configuration.
* Add tracking parameters with Add new parameter and enter the desired values in the Name and Value fields.
* Edit a Value field with the personalization editor, selecting the available contextual attributes and/or directly editing the text.
* Capture the URL tracking parameters in web analytics tools such as Adobe Analytics or Google Analytics, and create various performance reports.
* Dynamically preview the resulting tracking URL, which is automatically updated each time you add, edit or remove a parameter.

**Glossary:**

* **URL tracking parameters** *(product-specific)*: Parameters defined in the email channel configuration that are appended to the end of the URLs included in your email message content. Activating this feature is optional.
* **Message profile id** *(product-specific)*: Predefined value of the personalization editor. Message-oriented attribute identifying uniquely each message sent to each targeted profile in a delivery.
* **Offer id** *(product-specific)*: Predefined value of the personalization editor. ID of the offer used in the email.
* **Source action id** *(product-specific)*: Predefined value of the personalization editor. ID of the action added to the journey or campaign to send the email (in a journey, an Action activity with the Email channel selected).
* **Source action name** *(product-specific)*: Predefined value of the personalization editor. Name of the action added to the journey or campaign to send the email (in a journey, an Action activity with the Email channel selected).
* **Source id** *(product-specific)*: Predefined value of the personalization editor. ID of the journey or campaign the email was sent with.
* **Source name** *(product-specific)*: Predefined value of the personalization editor. Name of the journey or campaign the email was sent with.
* **Source version id** *(product-specific)*: Predefined value of the personalization editor. ID of the journey or campaign version the email was sent with.

**Guardrails:**

* You can add up to 10 tracking parameters.
* Each Value field can contain a number of characters up to the limit of 5 KB.
* The order of URL tracking parameters appended to the URL is random and cannot be controlled. If your system requires parameters in a specific order, you will need to parse and reorder them on your side.

**Terminology:**

* Canonical name: URL tracking parameters — variants: tracking parameters
* Canonical name: Adobe Journey Optimizer — Acronym: AJO

**FAQ:**

* **Is activating URL tracking parameters required?** No. Activating this feature is optional.
* **Can I control the order of the URL tracking parameters appended to the URL?** No. The order is random and cannot be controlled; if your system requires a specific order, you will need to parse and reorder the parameters on your side.
* **How many tracking parameters can I add?** You can add up to 10 tracking parameters using Add new parameter.
* **Can I combine typed text and contextual attributes in a Value field?** Yes. You can combine typing text values and using contextual attributes from the personalization editor, up to the limit of 5 KB for each Value field.
* **How do I check the resulting tracking URL?** You can dynamically preview the resulting tracking URL; the preview is automatically updated each time you add, edit or remove a parameter.
* **Why do tracking URLs show empty placeholders for some journeys?** Journeys that were closed or not republished after a product change may fail to populate `context.system.source.actionId` in tracking URLs.

**Troubleshooting:**

* Empty placeholders in tracking URLs (for example, `cid=em-acou-adob{}`): journeys that were closed or not republished after a product change may fail to populate `context.system.source.actionId` in tracking URLs. To ensure tracking parameters are correctly populated, republish the affected journey or remove the reference to this context field for closed journeys.

**Examples:**

* Adobe Analytics compatible URL: `www.YourLandingURL.com?cid=email_AJO_{{context.system.source.id}}_image_{{context.system.source.name}}`
* Google Analytics compatible URL: `www.YourLandingURL.com?utm_medium=email&utm_source=AJO&utm_campaign={{context.system.source.id}}&utm_content=image`

**Related pages:**

* To configure the email channel configuration where URL tracking parameters are defined: [email channel configuration](/help/using/email/email-settings.md)
* To edit a Value field: [personalization editor](/help/using/personalization/personalization-build-expressions.md)
* To ensure tracking parameters are correctly populated for an affected journey: [republish the affected journey](/help/using/building-journeys/publish-journey.md)
* For tracking parameters in closed journeys: [Troubleshoot your live journey execution](/help/using/building-journeys/troubleshooting-execution.md)
* To add dynamic personalized tracking parameters to the links present in your email content: [Personalize email configuration settings](/help/using/email/surface-personalization.md)

**Personas:**

* **admin:** Can define URL tracking parameters when configuring a new email channel configuration, adding them with Add new parameter. Can enter the desired values in the Name and Value fields, or edit each Value field using the personalization editor. Can dynamically preview the resulting tracking URL. The page states that up to 10 tracking parameters can be added, and each Value field can contain characters up to the limit of 5 KB. Where: "URL tracking".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Define URL tracking parameters when configuring a new email channel configuration.
* **Success check:** The preview of the resulting tracking URL is automatically updated each time you add, edit or remove a parameter.

+++

<!-- ai-section-version: 1 | source-hash: 50b89921 -->
