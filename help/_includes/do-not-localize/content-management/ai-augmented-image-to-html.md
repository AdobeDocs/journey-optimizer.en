---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to use the AI-powered image to HTML converter in Journey Optimizer to turn static image designs into editable, reusable email content templates that you refine in the Email Designer.

**Intents:**

* Convert an image of an email design into an email content template, from Content Management > Content templates, by creating a template with Email selected as the channel and using the Convert image to template section.
* Select a brand theme as input, when your organization has brand themes defined in Journey Optimizer, so that the generated HTML is styled according to your brand theme parameters. Styling such as background color, button color, fonts, line spacing, margins, and padding is applied to the generated template.
* Share thoughts and suggestions with Adobe in the Image to template converter feedback section.
* Open the converted template in the Email Designer with Edit email body to review and edit text, apply personalization, modify images, add links, adjust colors, fonts, and styling, and add, remove, or rearrange content components, then select Save.
* Reuse templates created with the image to HTML converter in emails across journeys and campaigns.

**Glossary:**

* **Image to HTML converter** *(product-specific)*: An integrated tool that uses generative AI technology to analyze the layout, typography, colors, and visual elements in an image and generate clean, modular HTML content that maintains design fidelity while ensuring full editability with the Email Designer.

**Guardrails:**

* Image size: you cannot upload images larger than 10MB (hard limit).
* Image formats: the converter supports JPEG (.jpg, .jpeg) and PNG (.png) image formats.
* Make sure to select an image that does not contain any personally identifiable information (PII) or other sensitive data.
* When you upload an image for conversion, all content currently added in the email is deleted and replaced with the generated template.
* The AI generates static HTML content based on visual interpretation of your image. It provides a strong starting point for email creation, but should be reviewed and refined using the Email Designer. You must add personalization, dynamic content, and tracking manually after conversion if needed.
* While the AI attempts to recognize and reproduce text accurately, always verify text content and make corrections as needed.
* Highly complex designs with intricate layering, unusual shapes, or non-standard elements may not convert perfectly.
* Processing time: conversion often finishes within about 5 minutes, depending on complexity and image size. Very large or complex images can sometimes take up to 10 minutes.
* The result is not shown automatically until you refresh the page.

**Prerequisites and permissions:**

* Your organization must have signed the Generative AI addendum with Adobe. If you are unsure, contact your Adobe representative.
* To use the image to HTML converter, you need to be granted the Generate Content permission.
* Before you can use this feature, you must agree to a user agreement, which displays the first time you use Generative AI in Journey Optimizer. Select Agree to continue.

**Applicability:**

* Applies: the Email channel only.
* Does not apply: landing pages or other content types. The image to HTML converter is currently designed specifically for email content templates; for other content types, use the standard design and import options available in the Email Designer.

**Terminology:**

* Canonical name: image to HTML converter — variants: AI-powered image to HTML converter, converter
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: personally identifiable information — Acronym: PII
* Canonical name: Generative AI addendum — variants: Gen AI addendum
* Canonical name: content template library — variants: Content Templates library

**FAQ:**

* **What happens to my existing email content when I convert an image to a content template?** All existing content in your email is deleted and replaced with the newly generated template when you upload an image for conversion. Make sure to save any important content before using this feature.
* **What file formats are supported?** The converter supports JPEG (.jpg, .jpeg) and PNG (.png) image formats.
* **How long does the conversion process take?** Conversion often finishes within about 5 minutes, depending on the complexity and size of your image design. Very large images can sometimes take up to 10 minutes. The AI processing happens in the background, so you can navigate away and work on other tasks; refresh the page to see the result.
* **Can I edit the generated template?** Yes. The generated content template opens in the Email Designer with full editing capabilities, and you can modify text, images, styling, layout, and structure.
* **What happens if the conversion does not match my design exactly?** Some manual refinement may be needed. Use the Email Designer to adjust any elements that need fine-tuning.
* **Can I use this for platform migration?** Yes. Export or screenshot your existing email designs from your previous platform, and convert them into AJO-ready HTML templates without needing to rebuild them from scratch.

**Examples:**

* Platform migration: convert existing email designs from another email marketing platform into Journey Optimizer-ready HTML templates without rebuilding from scratch.
* Design mockup conversion: transform design mockups from tools like Photoshop, Figma, or other design software into functional email templates.
* Quick template creation: generate email templates rapidly for time-sensitive campaigns without waiting for developer resources.
* Building template libraries: create a library of brand-consistent templates that non-technical team members can customize and deploy.
* Reducing technical dependencies: enable marketers to create and iterate on email templates independently.

**Best practices:**

* Recommendation: always save your current work before using the image to HTML converter.
* Recommendation: use the image to HTML converter at the beginning of your email creation process, or ensure you are ready to replace all current content.
* Recommendation: for best results, use clear, high-quality images with sharp visuals, readable text, and well-defined layout elements. Blurry, dark, or cluttered images reduce conversion quality.
* Recommendation: use high-resolution images for better text recognition and element detection, and avoid compressed or low-quality images.
* Recommendation (image width): images should ideally be between 600-800 pixels wide to match standard email dimensions.
* Recommendation: include the full email design in a single image, from header to footer.
* Recommendation: use common email design patterns (header, body sections, CTAs, footer), ensure sufficient contrast between text and backgrounds, and keep design elements clearly separated for better structure recognition.
* Recommendation: designs using common web-safe fonts will have better fidelity.
* Recommendation: after conversion, carefully review the generated draft for accuracy, test the email across different email clients and devices, verify that colors, fonts, and styling match your brand guidelines (using themes if available), and review and enhance accessibility features if needed.

**Related pages:**

* To edit the converted template with full editing capabilities: [Email Designer](/help/using/email/get-started-email-design.md)
* To select a brand theme as input for the generated HTML: [Learn more about themes](/help/using/email/apply-email-themes.md)
* To use the saved template when creating emails in journeys or campaigns: [Learn how to use content templates](/help/using/email/use-email-templates.md)
* To test the email across different email clients and devices: [Learn how to preview and test content](/help/using/content-management/preview-test.md)
* To add dynamic content and personalization tokens: [Learn more about personalization](/help/using/personalization/personalize.md)
* To review and enhance accessibility features: [Learn more about accessible email content](/help/using/email/accessible-content.md)
* To reuse converted templates from the Content Templates library: [Get started with content templates](/help/using/content-management/content-templates.md)
* To create content templates: [Create content templates](/help/using/content-management/create-content-templates.md)

**Personas:**

* **marketer:** Can create a content template from Content Management > Content templates, with Email selected as the channel. Can upload a JPEG or PNG image of up to 10MB in the Convert image to template section. Can select a theme as input, if the organization has brand themes defined, so the generated HTML is styled according to the brand theme parameters. Can refresh the page to see the generated content, which is automatically saved as a draft once the conversion is complete. Can share thoughts and suggestions with Adobe in the Image to template converter feedback section. Can select Edit email body to open the converted template in the Email Designer with full editing capabilities. Can select Save to make the template available in the content template library, for use when creating emails in journeys or campaigns. The page states that uploading an image for conversion deletes all content currently added in the email and replaces it with the generated template. Where: "Convert an image to an HTML template".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Select Content Management > Content templates from the left menu to access the content template list.
* **Success check:** Once the conversion is complete, the generated content displays and is automatically saved as a draft.
* **Next:** After you save the template, to use it when creating emails in journeys or campaigns: [Learn how to use content templates](/help/using/email/use-email-templates.md); After conversion, to test the email across different email clients and devices: [Learn how to preview and test content](/help/using/content-management/preview-test.md)

+++

<!-- ai-section-version: 1 | source-hash: 9d855222 -->
