---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page shows use cases for Generate Content in Adobe Journey Optimizer campaigns: reusing existing content, refining text variations, generating similar images, using style references, reference content, supported languages, custom or Gemini generative models, text overlays and the Image settings Mode.

**Intents:**

* Generate variations from the content and context already in a campaign with Use original content.
* Refine an AI-generated text variation with the Refine options, Tone and Communication strategy before selecting it.
* Generate image variations that closely resemble a selected image, or follow the style of an uploaded reference image.
* Give Generate Content more context with reference content from a web page or uploaded files.
* Generate text in a supported language with Text settings and Languages.
* Generate images with a custom generative model or with Gemini 2.5, add text overlays, and choose how images are sourced with the Image settings Mode.

**Glossary:**

* **Generate Content** *(product-specific)*: The section or menu opened from Edit content where you enter a prompt, adjust settings and generate variations.
* **Use original content** *(product-specific)*: A feature within Generate Content that tailors new content according to your campaign details, including the campaign name and targeted audience.
* **Refine** *(product-specific)*: An option in the Preview window to further customize a variation: Use as reference content, Elaborate (expand on certain points), Summarize (concise summaries of lengthy information), Rephrase (present the message in different ways) and Use simpler language (simplify the language).
* **Tone** and **Communication strategy**: Settings you can adjust for your content from the Preview window.
* **Generate Similar** *(product-specific)*: An option to explore image variations that closely resemble the current option, offering alternative designs with a similar theme.
* **Uploaded reference content**: The list where you enable or disable individual references, or delete the ones you no longer need.
* **Generative Models** tab *(product-specific)*: A tab of the Brands menu where you add a model with a Name, a Model ID and an optional Description, use Test connection to verify the model configuration, and save it to the models list.
* **Generative model** *(product-specific)*: The setting where you select the model used for image generation: under Image settings for a model you configured, or under Open settings for Gemini 2.5 (nano-banana).
* **Create an image overlay** *(product-specific)*: An option of the advanced menu that adds a text overlay from a URL, an uploaded file, or Generate text overlay with AI and a prompt. You review Overlay Variations, apply one, then position it on the image.
* **Mode** *(product-specific)*: The option under Image settings that controls how images are sourced from your Digital Asset Management library and generated content.
* **Balanced**: A Mode where AI uses a matching image from your Digital Asset Management library first and generates images with AI when that is not enough to cover the visuals you need.
* **DAM**: A Mode where AI looks for a matching image in your Digital Asset Management library and uses it as part of the generated content.
* **Creative** (default): A Mode where AI creates images with generative AI and does not pull images directly from your Digital Asset Management library.
* **Image options**: An option to browse through your other relevant assets when the image is coming from your library.

**Guardrails:**

* Prompt languages: the Prompt box accepts a request in French, Spanish, German, Italian, Japanese, Swedish, Dutch or Norwegian for content across supported languages.
* Reference content files: supported formats include .pdf, .png, .jpg, .jpeg, .zip, .md, .doc, .txt, and .docx.

**Prerequisites and permissions:**

* A campaign that is set up and configured before you select Edit content.
* For the custom model use case, a model added in the Generative Models tab of the Brands menu, because you select the Generative model you previously configured under Image settings.
* For the Balanced Mode, Use images from DAM enabled and a folder chosen from your Digital Asset Management library to set your DAM path.
* For the DAM Mode, a folder chosen from your Digital Asset Management library to set your DAM path.

**Terminology:**

* Canonical name: Digital Asset Management — Acronym: DAM
* Canonical name: Adobe Experience Manager — Acronym: AEM — variants: AEM assets (as in Save to AEM assets)
* Canonical name: Gemini 2.5 — variants: Gemini 2.5 (nano-banana)
* **Do not confuse:**
  * "Reference style" (an option that uses an uploaded image so new visuals follow a desired style, palette, or composition) ≠ "Reference content" (a web page or uploaded files that add context) ≠ "Use as reference content" (a Refine option that uses the selected variation as a reference).

**FAQ:**

* **How do I generate content that stays consistent with my campaign?** Turn on Use original content within Generate Content to tailor new content according to your campaign details, including the campaign name and targeted audience.
* **How do I refine a generated variation?** Select Preview, then use the Refine option, for example Elaborate, Summarize, Rephrase or Use simpler language. You can also adjust the Tone and Communication strategy.
* **How do I generate text in another language?** Enter your request in the Prompt box in a supported language, then use the Text settings option and select the desired Languages.
* **How do I add a web page as reference content?** In Reference content, enter the page URL and a name that identifies it, then select the upload icon to fetch the page and add it as reference content.
* **How do I use my own generative model?** Add the model in the Generative Models tab of the Brands menu, then open Image settings in Generate Content and select the Generative model you previously configured.
* **Which Mode is the default?** Creative is the default Mode: AI creates images with generative AI and does not pull images directly from your Digital Asset Management library.

**Troubleshooting:**

* Symptom: the variation shows a placeholder image. Cause: AI does not find a matching image in your Digital Asset Management library. Resolution: add reference content or upload an image manually, then generate again.

**Related pages:**

* Before starting using Generate Content, read the related guardrails and limitations: [Guardrails and Limitations](/help/using/content-management/gs-generative.md)

**Personas:**

* **marketer:** Can turn on Use original content, refine variations with Elaborate, Summarize, Rephrase or Use simpler language, and generate text in supported languages. Can also add reference content, select a Generative model you previously configured under Image settings, and choose the Image settings Mode. The page states that supported formats for reference content files include .pdf, .png, .jpg, .jpeg, .zip, .md, .doc, .txt, and .docx. Where: "FAQ".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** After setting up your campaign, select Edit content and open the Generate Content section.
* **Success check:** After you select Generate, you can explore the available Variations and select Preview to see the selected variation in full screen.
* **Previous:** Before starting using this capability, read the related guardrails and limitations: [Guardrails and Limitations](/help/using/content-management/gs-generative.md)
* **Next:** When you have defined your content, audience and schedule, you are ready to prepare your email campaign: [Review and activate an Action campaign](/help/using/campaigns/review-activate-campaign.md)

+++

<!-- ai-section-version: 1 | source-hash: afee4b05 -->
