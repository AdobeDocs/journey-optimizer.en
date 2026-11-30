---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Create multilingual content with manual translation by creating language settings and translating or importing content directly in your campaigns and journeys for each locale.

**Intents:**

* Create language settings with Manual Translation from Administration > Channel > General settings, in the Language settings menu.
* Choose a sending preference for the language settings: Select profile language preference attributes, or Create custom conditional rules with conditions built from an attribute, event, or audience.
* Reuse a condition created for one locale on other locales with Copy to..., and drag and drop the locales to reorder them and manage their priority in the list.
* Add languages to your original content from the Actions menu, copy the content to all locales and translate each locale with Edit email body.
* Disable a locale from its More action menu, or deactivate the multilingual configuration by selecting Add languages from the Actions menu and selecting the language to retain.
* Import pre-existing multilingual content with the Import HTML option.

**Glossary:**

* **Manual flow** *(product-specific)*: Lets you translate your content directly in your campaigns and journeys, giving you precise control and customization options for your multilingual messages.
* **Language settings** *(product-specific)*: Where you set your different locales for managing your multilingual content. You can also choose the attribute that you want to use to look up information related to profile language.
* **Fallback preferences** *(product-specific)*: Defines a backup option for when a profile does not meet the necessary criteria for content delivery.
* **Select profile language preference attributes** *(product-specific)*: Sending preference where you choose the relevant attribute from the Profile language preference attributes menu to look up profile language information.
* **Create custom conditional rules** *(product-specific)*: Sending preference where you select a locale and build rules based on factors like user location, language preferences, or other contextual elements.
* **Copy primary to all** *(product-specific)*: Copies content from the enabled primary variant to all locales, including disabled locales.

**Guardrails:**

* A language setting can have a maximum of 50 locales (hard limit).
* A language setting needs at least two locales.
* If no fallback option is selected, the campaign or journey will not be sent.
* After setting up your language preferences, you will no longer have the option to edit them.
* Copying a condition with Copy to... overwrites any existing condition on the selected target locales.
* Copy to all locales processes the full email payload and is subject to the same message content size guardrail as journey publication: a maximum of 2 MB (hard limit), with a recommended size below 1 MB (recommended).
* Contextual data is available exclusively for Web, In-App, Code-based Experience and Content cards channels. If contextual data is used for Email, Mobile message, Push notification or Direct mail channels, without additional attributes, the campaign or journey will be sent in the language of the first option on the list.

**Prerequisites and permissions:**

* For manual flow, users need to be granted the Manage Language settings permission.
* To leverage contextual data in your conditions, you must attach additional data to the personalization request payload, with a rule in Adobe Experience Platform Data Collection: IF a personalization request is sent, THEN attach extra data to the request, defining the attribute to match with the language field in your schema. These prerequisites are required for the In-app and Content cards channels only.

**Terminology:**

* Canonical name: Manual translation — variants: manual flow, Manual Translation
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform

**FAQ:**

* **How many locales can a language setting have?** You can add a maximum of 50 locales, and a language setting needs at least two locales.
* **What happens if no fallback option is selected?** The campaign or journey will not be sent.
* **How do I add a locale or change the conditions of an active Language settings?** Access the More icon and select Duplicate. This creates a copy of the existing setting that you can then edit.
* **How do I reuse a condition for other locales?** Select Copy to... and select one or more target locales. Copying a condition overwrites any existing condition on the selected target locales.
* **How do I re-enable a disabled locale?** Select Copy primary to all, then translate the copied content as required once the locale is re-enabled.
* **What if my content is too large for Copy to all locales?** Copy to all locales is subject to a maximum of 2 MB, with a recommended size below 1 MB. For larger content, copy to fewer locales at a time.

**Examples:**

* Attach Data JSON payload for contextual events in Adobe Experience Platform Data Collection: the attribute used to retrieve the language is "language", under `xdm` > `application` > `_dc`, with the value `{%%Language%%}`. Make sure that this attribute matches the name of the attribute specified in the schema where your data collection datastream is flowing into.

**Best practices:**

* We recommend including only one translation project per journey.

**Related pages:**

* To add your provider before creating language settings: Add your provider (optional) (content-management/multilingual-provider.md)
* To add locales before creating language settings: Add locales (optional) (content-management/multilingual-locale.md)
* When a Locale is missing from the language settings: Create a new Locale (content-management/multilingual-locale.md)
* To create and configure an email, mobile message, or push notification campaign: campaign (campaigns/create-campaign.md)
* To create and configure an email, mobile message, or push notification journey: journey (building-journeys/journey-action.md)
* For the message content size guardrail that applies to Copy to all locales: message content size guardrail (start/guardrails.md)
* When your campaign is subject to an approval policy: Get started with journeys & campaigns approval (test-approve/gs-approval.md)
* When multilingual content returns an error code: Multilingual content errors (content-management/multilingual-errors.md)

**Personas:**

* **marketer:** Can add languages to an email, mobile message, or push notification campaign or journey from the Actions menu. Can select the Language settings created previously and the locale to associate with the existing content. Can select Copy to all locales, then open each locale and select Edit email body to translate the content. Can disable a locale from its More action menu. Can preview the multilingual content to verify how it renders in each language. The page states that Copy to all locales is subject to a maximum of 2 MB, with a recommended size below 1 MB. Where: "Create a multilingual content".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** From the Administration menu, access Channel > General settings, and in the Language settings menu, select Create language settings.
* **Previous:** To add your provider, an optional step before you create language settings: Add your provider (optional) (content-management/multilingual-provider.md); To add locales, an optional step before you create language settings: Add locales (optional) (content-management/multilingual-locale.md)

+++

<!-- ai-section-version: 1 | source-hash: 9fda5a50 -->
