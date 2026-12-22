---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to use Generate Content in Adobe Journey Optimizer to generate, refine, and finalize complete text and image content for the email, web, landing page, and push notification channels.

**Intents:**

* Open Generate Content from the right-hand menu after you select Edit content (email), Edit web page (web) or Open designer (landing page); for web, select Show Content Assistant.
* Open Generate Content for a push notification campaign from the Show Generate Content menu.
* Configure a generation with a Brand, a Prompt, Text settings, Image settings and reference content, and select Generate.
* Include the Subject line and Preheader options in the variant generation for emails, or choose which field to generate (Title, Message and/or Image) for push notifications.
* Browse the generated Variations, check the Brand Alignment Score, preview, apply or refine a variation, and select the appropriate content.
* Insert personalization fields and control the rendering with Simulate content or Simulate content (AEP profiles).

**Glossary:**

* **Generate Content** *(product-specific)*: The Journey Optimizer capability that uses AI to generate complete content experiences, with text and images, across the email, web, landing page, and push notification channels.
* **Prompt Library** *(product-specific)*: Provides a diverse range of prompt ideas to improve your campaigns, for assistance in crafting the text of the Prompt field.
* **Text settings**: Settings that tailor the prompt: Communication strategy (the most suitable communication style for the generated text), Languages (the language of the generated content) and Tone (Generate Content can adapt the message to sound informative, playful, or persuasive, for example).
* **Mode** (Image settings): How images are sourced from your Digital Asset Management library and reference content.
  * Assets: Uses matching images from the Digital Asset Management as reference content, otherwise add reference content manually.
  * Balanced: For email, web and landing pages, reference content first, then AI if needed. For push notifications, reference content first, then Firefly if needed.
  * Creative: Generative AI without relying directly on the Digital Asset Management.
* **Generative model** (Image settings): Selection from available built-in models, custom Firefly models trained on your brand assets, or third-party image generation providers.
* **Content type** (Image settings): Categorizes the nature of the visual element, distinguishing between forms of visual representation such as photos, graphics, or art.
* **Visual intensity** (Image settings): Controls the image's impact. A lower setting (2) creates a softer, more restrained appearance; a higher setting (10) makes the image more vibrant and visually powerful.
* **Color & tone** (Image settings): The overall appearance of the colors within an image and the mood or atmosphere it conveys.
* **Lighting** (Image settings): The lighting present in an image, which shapes its atmosphere and highlights specific elements.
* **Composition** (Image settings): The arrangement of elements within the frame of an image.
* **Reference content** (menu): From the Reference content menu, select Upload file to add any brand asset which contains content that can provide additional context to Generate Content, or select a previously uploaded one. Previously uploaded files are available in the Uploaded reference content drop-down, where you toggle the assets to include in your generation.
* **Brand Alignment Score** *(product-specific)*: Viewed by selecting the percentage icon; helps identify any misalignments with your brand.
* **Preview** and **Apply**: Preview shows a full-screen version of the selected variation; Apply replaces your current content.
* **Refine** *(product-specific)*: Option within the Preview window that gives access to additional customization features:
  * Rephrase: Rewrites the message while preserving its meaning, to generate alternative wording, improve flow, or adjust phrasing without changing the core message.
  * Use simpler language: Uses AI to simplify the language, for clarity and accessibility for a wider audience.
  * Change tone: Adjusts the tone of the message to match your communication style, for example more friendly, professional, urgent, or inspirational.
  * Change Communication strategy: Modifies the messaging approach based on your objectives, such as creating urgency, or emphasizing exciting appeal.
  * Translate: Listed among the Refine features for email, web and landing pages.
  * Use as reference content: For push notifications, the chosen variant serves as the reference content for generating other results.
* **Use original content** (push notifications): When enabled, Generate Content personalizes new content based on the selected content.
* **Simulate content**: Tests content variations with sample input data or AI auto-generation.
* **Simulate content (AEP profiles)**: Selected from the dropdown after Simulate content, to preview with test profiles.

**Prerequisites and permissions:**

* You must agree to a user agreement before you can use Generate Content in Journey Optimizer. For more information, contact your Adobe representative.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Brand Alignment Score — variants: Brand alignment score

**FAQ:**

* **Which channels does Generate Content support?** Email, web, landing pages, and push notifications.
* **How do I open Generate Content for a web page?** After you select Edit web page, select Show Content Assistant from the right-hand menu.
* **Can the subject line and preheader of an email be generated?** Yes. For emails, toggle the Subject line and Preheader options to include them in the variant generation.
* **What is the difference between Preview and Apply?** Preview shows a full-screen version of the selected variation, and Apply replaces your current content.
* **How can I control the rendering and check personalization settings?** Select Simulate content to test content variations with sample input data or AI auto-generation, or select Simulate content, then select Simulate content (AEP profiles) from the dropdown to preview with test profiles.
* **What is needed before using Generate Content?** You must agree to a user agreement. For more information, contact your Adobe representative.

**Related pages:**

* Before using this capability: [Guardrails and Limitations](/help/using/content-management/gs-generative.md)
* To create and configure an email campaign: [Create an Action campaign](/help/using/campaigns/create-campaign.md)
* To create and configure a web page, and to review and activate a web campaign: [Create web experiences](/help/using/web/create-web.md)
* To create a landing page and publish it: [Create a landing page](/help/using/landing-pages/create-lp.md)
* For Brands: [Manage brand](/help/using/content-management/brands.md)
* For prompt best practices: [Learn more on prompt best practices](/help/using/content-management/ai-assistant-prompting-guide.md)
* For the image Mode settings: [Generate content use cases](/help/using/content-management/generative-uc.md)
* For the generative models: [Create and manage generative models](/help/using/content-management/generative-models.md)
* For the Brand Alignment Score: [Brand alignment score](/help/using/content-management/brands-score.md)
* For the simulation methods: [Preview and test your content](/help/using/content-management/preview-test.md)
* To prepare an email or push campaign: [Review and activate an Action campaign](/help/using/campaigns/review-activate-campaign.md)
* To configure a push notification campaign: [Configure a push notification](/help/using/push/create-push.md)
* To personalize a push notification: [Design a push notification](/help/using/push/design-push.md)
* To plan, generate, review, and save on-brand content across channels with the Orchestrate Content Authoring skill: [Coworker for content management](/help/using/content-management/content-management-coworker-skills.md)

**Personas:**

* **marketer:** Can configure a generation with a Brand, a Prompt, Text settings, Image settings and reference content, then select Generate. Can include the Subject line and Preheader options in the variant generation for emails. Can choose to generate the Title, Message and/or Image of a push notification. Can browse the generated Variations, check the Brand Alignment Score, and preview, apply or refine a variation. Can insert personalization fields and control the rendering with Simulate content or Simulate content (AEP profiles). The page states that users must agree to a user agreement before they can use Generate Content in Journey Optimizer. Where: "Generate full content".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Create and configure your campaign or journey, then select Generate Content (or Show Content Assistant for web) from the right-hand menu.
* **Previous:** Before starting to use Generate Content: [Guardrails and Limitations](/help/using/content-management/gs-generative.md)

+++

<!-- ai-section-version: 1 | source-hash: 55627572 -->
