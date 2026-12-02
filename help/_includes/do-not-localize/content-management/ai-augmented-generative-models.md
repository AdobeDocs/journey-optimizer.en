---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Learn how to manage the generative models used for AI image generation in Adobe Journey Optimizer and how to add a custom Firefly model.

**Intents:**

* View all available generative models from the Generative models tab of the Brands menu.
* Filter generative models by Type or Status, and search for a specific generative model by name.
* Enable or disable a generative model, or delete a Custom model, from the advanced menu of the Generative models tab.
* Add a custom Firefly model with a Name, a Model ID and an optional Description, and verify the model configuration with Test connection before saving it.
* Find the model ID of a trained Firefly model.
* Select any of your generative models when creating images in your content.

**Glossary:**

* **Adobe model** *(product-specific)*: Generative model powered by Firefly Image Model 4, provided out of the box and ready to use for immediate image generation without additional setup.
* **Partner model** *(product-specific)*: Generative model powered by Gemini 2.5 Flash that offers specialized capabilities for specific use cases.
* **Custom models** *(product-specific)*: Brand-specific models trained on your own assets and added by your organization.
* **Model ID** *(product-specific)*: Identifier entered when adding a model. For a trained Firefly model, it is the value after `customModelId=` in the URL of the Preview & test menu on the Firefly website.

**Guardrails:**

* Only Custom models can be deleted.

**Prerequisites and permissions:**

* Creating custom Firefly models requires a Firefly ETLA agreement.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO
* Canonical name: Generative models — variants: Generative Models

**FAQ:**

* **Which generative models can I use for AI image generation?** Adobe model, powered by Firefly Image Model 4; Partner model, powered by Gemini 2.5 Flash; and Custom models, which are brand-specific models trained on your own assets and added by your organization.
* **Where do I manage my generative models?** From the Brands menu, in the Generative models tab, where you can filter models by Type or Status, search by name, enable or disable a model, and delete a Custom model.
* **Which generative models can be deleted?** Only Custom models can be deleted.
* **What is required to create a custom Firefly model?** Creating custom Firefly models requires a Firefly ETLA agreement.
* **Where do I find my Firefly model ID?** On the Firefly website, navigate to your trained models, access the Preview & test menu and copy the value after `customModelId=` in the URL.
* **When do I save a new model?** Once the connection test is successful, select Save to save your model configuration.

**Related pages:**

* For a step-by-step workflow that uses Gemini with text overlays on images in Generate Content: [Use Gemini as generative model for text-overlay image](/help/using/content-management/generative-uc.md)
* To select your generative models when creating images in your content: [Learn more about generating images](/help/using/content-management/generative-image.md)

**Personas:**

* **marketer:** Can view the generative models in the Generative models tab of the Brands menu, filter them by Type or Status, and search for one by name. Can enable or disable a generative model from the advanced menu, and can delete only Custom models. Can select Add model and enter a Name, a Model ID and an optional Description for a custom Firefly model. Can select Test connection to verify the model configuration, then select Save once the connection test is successful. Can select any configured generative model when creating images in content. The page states that creating custom Firefly models requires a Firefly ETLA agreement. Where: "Manage generative models".

**Onboarding:**

* **Level:** Beginner, Intermediate
* **First minimal step:** From the Brands menu, select the Generative models tab.
* **Success check:** After saving, your custom model is added to your models list.

+++

<!-- ai-section-version: 1 | source-hash: c0e80801 -->
