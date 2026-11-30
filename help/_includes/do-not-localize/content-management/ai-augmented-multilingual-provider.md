---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Learn how to add and configure third-party translation providers and an Agentic Translation provider, and their supported locales, so they can be used for your multilingual content.

**Intents:**

* Add a translation provider from the Providers tab of Translation in the Content Management menu, using Add Provider, and select its Supported Locales.
* When using Microsoft Translator as the provider, input the Subscription Key and Endpoint URL and use Validate Credentials to test the connection.
* Add an Agentic Translation provider and, in the LLM configuration menu, select a provider (Azure OpenAI or Gemini (Vertex AI)) and enter its details.
* Select the Supported Locales of an Agentic Translation provider in the Locales tab.
* Configure guidelines for a locale of an Agentic Translation provider in the Guidelines tab, with Document upload for a PDF guideline or JSON upload for a guideline in the extracted JSON format.
* Update or delete an uploaded guideline of an Agentic Translation provider from the menu of the More icon.

**Glossary:**

* **Translation Provider:** A third-party provider that offers both machine and human translation services, independent of Adobe Journey Optimizer, whose translation services are available to Adobe Journey Optimizer users via an integration.
* **Agentic Translation provider:** A provider configured with an LLM and locale-specific translation guidelines. *(product-specific)*
* **Guideline:** A locale-specific translation guideline of an Agentic Translation provider. *(product-specific)*
* **Sample guideline:** Downloads the sample guideline file from the Guidelines tab of an Agentic Translation provider.
* **Base Path (Azure OpenAI):** The endpoint URL for your Azure OpenAI resource.
* **Deployment Name (Azure OpenAI):** The deployment associated with the model.
* **Service Account Credentials (Gemini (Vertex AI)):** The credentials for your Google Cloud service account.
* **Location (Gemini (Vertex AI)):** The Google Cloud region where the model is hosted.

**Prerequisites and permissions:**

* An account with the respective Translation Provider: ensure you have created it before adding your chosen Translation Provider.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO
* Canonical name: Translation Provider — variants: translation provider, Provider
* Do not confuse: "Translation Provider" ≠ the provider selected in the LLM configuration menu of an Agentic Translation provider (Azure OpenAI or Gemini (Vertex AI)).
* Canonical name: Agentic Translation provider — variants: Agentic provider

**FAQ:**

* **What do I need before adding a Translation Provider?** Ensure you have created an account with the respective provider.
* **How do I add a new Provider to the Providers list?** You can ask your Provider to follow the instructions detailed in the onboarding document (https://developer.adobe.com/gcs/partner) to complete the onboarding process.
* **What do I enter when using Microsoft Translator as the provider?** Input your Subscription Key and Endpoint URL, then use Validate Credentials to test your connection.
* **Which files can I upload as guidelines for an Agentic Translation provider?** A PDF guideline with Document upload, or a guideline in the extracted JSON format with JSON upload. You can select Sample guideline to download the sample file.
* **How do I edit a configured provider?** Open the Providers menu and select the Edit icon.
* **Is Adobe responsible for the translation services of a Translation Provider?** No. Your use of a Translation Provider's translation services is subject to additional terms and conditions from that applicable provider, and Adobe does not control and is not responsible for third-party products.

**Personas:**

* **marketer:** Can add a translation provider from the Providers tab of Translation, using Add Provider, and select its Supported Locales. Can input the Subscription Key and Endpoint URL if using Microsoft Translator as the provider, and use Validate Credentials to test the connection. Can add an Agentic provider, select Azure OpenAI or Gemini (Vertex AI) in the LLM configuration menu and enter its details. Can select the Supported Locales of an Agentic provider in the Locales tab. Can upload a guideline for a locale in the Guidelines tab, with Document upload for a PDF or JSON upload for the extracted JSON format. Can download the sample file with Sample guideline, and update or delete an uploaded guideline from the More icon menu. Can edit a configured provider from the Providers menu with the Edit icon. Where: "Set up a translation provider".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** In the Content Management menu, navigate to Translation.
* **Success check:** Your Provider is now configured. To edit it, open the Providers menu and select the Edit icon.

+++

<!-- ai-section-version: 1 | source-hash: 4c81ccba -->
