---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to access Generate Content in Adobe Journey Optimizer, set up the required permissions, and understand the guardrails for generating text and image content.

**Intents:**

* Assign the Generate Content permission to a role in the Permissions product, and assign that role to users.
* Check the languages in which Generate Content is available.
* Upload a brand asset to have accurate, on brand content.
* Use a brand specific or custom template to create email content with Generate Content.
* Generate multiple variants and build an experiment with Journey Optimizer Content Experiment to compare them, for example different main titles and images.
* Report problematic outputs using the thumb up, thumb down or flag icons when selecting variants.

**Glossary:**

* **Generate Content** *(product-specific)*: The capability of Adobe Journey Optimizer, powered by Microsoft Azure OpenAI and Adobe Firefly, that brings proactive content variation suggestions for text and images and provides prompt based text and image generation. Image generation is managed with Adobe Firefly.
* **Journey Optimizer Content Experiment** *(product-specific)*: Lets you define multiple message treatments in order to measure which one performs best for your target audience. You can choose to vary the delivery content, or subject. The message audience is randomly allocated to each treatment to determine which one works best in terms of the specified metric.

**Guardrails:**

* Generate Content is only available for the email, push, web and mobile channels.
* The quality of the generated content is strongly impacted by the marketing objective or prompt you define.
* GenAI content might not always be accurate.
* Without an uploaded brand asset, Generate Content bases the content on publicly available info.
* An uploaded brand asset can be in the following formats: PDF, JPEG, PNG, or ZIP files (with supported file formats).
* You may upload multiple brand assets, but you can leverage only one brand asset for a specific generation.
* Images in an email template used to create email content with Generate Content: up to 8-10 images (recommended).
* Your use of Generate Content is subject to the Adobe Experience Cloud Generative AI User Guidelines.
* Adobe applies Content Credentials when content or a project that included a Firefly generated asset is downloaded or exported, as part of its commitment to promote transparency in the use of generative AI tools in media creation.
* For Generate content for personalization expressions, in the Personalization Editor and in the Email Designer, the following are not supported: Offer and Experience Decisioning, Favorites, Saved conditions, and Adobe Experience Manager Content Fragments.

**Prerequisites and permissions:**

* To access Generate Content in Adobe Journey Optimizer, users need to be granted the Generate Content permission. In the Permissions product, a role gets it through the AI Assistant resource, with Generate Content selected from the drop-down menu.
* You must agree to a user agreement before you can use Generate Content in Adobe Journey Optimizer. For more information, contact your Adobe representative.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Generate Content — variants: Generate content
* Canonical name: Journey Optimizer Content Experiment — variants: Content Experiment

**FAQ:**

* **Which permission do users need to access Generate Content?** Users need to be granted the Generate Content permission, added to a role through the AI Assistant resource in the Permissions product.
* **What happens to users already assigned to a role when the Generate Content permission is saved for that role?** Any users already assigned to this role have their permissions automatically updated.
* **In which languages is Generate Content available?** Chinese (Hong Kong), Chinese (Simplified), Chinese (Taiwan), Dutch, French, German, Italian, Japanese, Norwegian, Portuguese, Spanish and Swedish.
* **For which channels is Generate Content available?** Only for the email, push, web and mobile channels.
* **What is the content based on when no brand asset is uploaded?** Content is based on publicly available info. Upload a brand asset to have accurate, on brand content.
* **What manages image generation in Generate Content?** Image generation is managed with Adobe Firefly.

**Related pages:**

* To learn more about Content Experiment: [Create a Content Experiment](/help/using/content-management/content-experiment.md)
* To learn more about the Generate Content permission: [Manage users and roles](/help/using/administration/permissions.md)
* To generate content for personalization expressions in the Personalization Editor and in the Email Designer: [Generate content for personalization expressions](/help/using/content-management/generative-personalization-expressions.md)
* To generate full content: [Generate full content](/help/using/content-management/generative-full-content.md)
* To generate text: [Generate text](/help/using/content-management/generative-text.md)
* To generate images: [Generate images](/help/using/content-management/generative-image.md)
* To learn through use cases how to use Generate Content: [Generate content use cases](/help/using/content-management/generative-uc.md)
* To generate content for your journey messages with the Channel Content Create skill: [Coworker for journeys](/help/using/building-journeys/journeys-coworker-skills.md)

**Personas:**

* **marketer:** Can use Generate Content in the email, push, web and mobile channels, the only channels where it is available. Can upload a brand asset in PDF, JPEG, PNG, or ZIP files (with supported file formats) to have accurate, on brand content. Can use a brand specific or custom template to create email content, with email templates with up to 8-10 images recommended. The page states that multiple brand assets may be uploaded, but only one can be leveraged for a specific generation. Where: "Guardrails and limitations".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** In the Permissions product, go to the Roles tab and select the desired Role.
* **Success check:** The user will receive an email with instructions to access your instance.

+++

<!-- ai-section-version: 1 | source-hash: 2b970767 -->
