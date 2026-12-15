---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create multilingual content with automated translation by adding a provider, optionally adding locales, creating a translation project and language settings, sending campaign or journey content to a Translation provider, optionally reviewing the translation, and publishing it.

**Intents:**

* Create a translation project from the Translation menu under Content management, with a Source locale and Target locale(s), each linked to a Translation provider.
* Create language settings from Administration > Channel > General settings, linked to a previously created Translation project, with a fallback preference and either profile language preference attributes or custom conditional rules.
* Send the content of an Email, Mobile message or Push notification campaign or journey to translation with Add languages and Send to translate.
* Follow the status of a translation project and review its translation: accept or reject each translation string, or use Reject all or Approve all.
* Translate content directly in a Translation project with Insourcing, including export and import of a CSV file.
* Publish the translation to the campaign and activate the multilingual campaign or journey.

**Glossary:**

* **Automated flow** *(product-specific)*: The flow in which you select your target language and language provider; your content is then directly sent to translation, ready for a final review upon completion.
* **Translation project** *(product-specific)*: A project that specifies the Target locale and the Translation provider to use for each locale. Once created, it can be used in a multilingual campaign.
* **Target locale**: The specific language or region for your content.
* **Language settings** *(product-specific)*: Settings in which you set your different locales for managing your multilingual content and choose the attribute used to look up information related to profile language.
* **Fallback preferences**: A backup option for when a profile does not meet the necessary criteria for content delivery.
* **Automatically publish approved translations**: A translation project setting; once translations are approved, they are automatically integrated into the campaign without the need for manual intervention.
* **Enable Review workflow**: A translation project setting that allows an internal reviewer to evaluate and either approve or reject translated content.
* **Custom conditional rules**: Rules created for a selected locale, built on factors like user location, language preferences, or other contextual elements.
* **Insourcing** *(product-specific)*: Lets you translate your content directly in your Translation project.
* **Translation in progress** (translation project status): Your service provider is actively working on the translation.
* **Ready for review** (translation project status): The review process is ready to begin, giving you the ability to access the translation and either reject or approve it.
* **Reviewed** (translation project status): The translation has been approved and is ready to be published and sent to the campaign.
* **Ready to publish** (translation project status): Machine translation has been completed and can now be sent to your campaign.
* **Completed** (translation project status): The translation is now available in your campaign.

**Guardrails:**

* In language settings, if no fallback option is selected, the campaign or journey will not be sent.
* After setting up your language preferences in language settings, you no longer have the option to edit them.
* After your content is sent for translation, it is no longer editable. To make changes to the original content, select the lock icon. To make any alterations to this content, you will need to create a new translation project and resend it for translation.
* If contextual data is used for the Email, Mobile message, Push notification or Direct mail channels without additional attributes, the campaign or journey will be sent in the language of the first option on the list.
* Preview for Code-based experiences and Content cards content is currently unavailable with the automated flow.
* Contract management with the Translation provider falls outside the scope of this feature.
* The Translation provider holds ownership of the translated content's quality.

**Prerequisites and permissions:**

* For automated flow, users need permissions related to the Translation Service capability.
* Make sure that you have a valid and active contract in place with the designated Translation Partner.
* Set up your Translation project and Language settings before you create your campaign or journey and customize your content for your different locales.
* To use contextual events in conditions for the In-app and Content cards channels, you must attach additional data to the personalization request payload with a rule in Adobe Experience Platform Data Collection: IF a personalization request is sent, THEN attach extra data to the request, defining the attribute to match with the language field in your schema.
* If your campaign is subject to an approval policy, you need to request approval to be able to send your multilingual campaign.

**Applicability:**

* Enable Review workflow: applies only to human-translated locales.
* Contextual data in conditions: applies exclusively to the Web, In-App, Code-based Experience and Content cards channels.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Experience Data Model — Acronym: XDM
* Canonical name: Translation provider — variants: language provider, service provider
* Canonical name: Translation project — variants: language project
* Do not confuse: "Completed" (translation project status) ≠ "Translation complete" (translation status in your Campaign); "Ready for review" ≠ "Reviewed" (translation project statuses).

**FAQ:**

* **What happens if no fallback option is selected in language settings?** The campaign or journey will not be sent.
* **What does it mean when a provider is greyed out for a target locale?** It indicates that the provider does not support that particular locale.
* **What can I do if a locale is missing when I add locales to a translation project?** You can manually create it beforehand from the Translation menu or by API.
* **What happens when Enable Review workflow is disabled?** Once the translation is finished by your provider, the translation task status is automatically set to Reviewed, and you can proceed by selecting Publish.
* **Where can Translation provider settings be accessed?** From the Translation menu in the Administration menu section.
* **How do I check that the translation reached my campaign?** In your Campaign, check that the translation status has changed to Translation complete; you can then send your multilingual content.

**Examples:**

* Attach Data action payload for contextual events (In-app and Content cards channels): `{"xdm":{"application":{"_dc":{"language":"{%%Language%%}"}}}}`. In this example, "language" is the attribute used to retrieve the language to use; make sure that it matches the name of the attribute specified in the schema where your data collection datastream is flowing into.

**Related pages:**

* To add your translation provider: [Add your provider](/help/using/content-management/multilingual-provider.md)
* To add locales (optional): [Add locales (optional)](/help/using/content-management/multilingual-locale.md)
* For permissions related to the Translation Service capability: [Learn more about permissions](/help/using/administration/permissions.md)
* To create and configure an Email, Mobile message or Push notification campaign: [Create an Action campaign](/help/using/campaigns/create-campaign.md)
* To create and configure an Email, Mobile message or Push notification journey: [Use the Action activity](/help/using/building-journeys/journey-action.md)
* To request approval when your campaign is subject to an approval policy: [Get started with journeys & campaigns approval](/help/using/test-approve/gs-approval.md)
* When multilingual content returns an error code: [Multilingual content errors](/help/using/content-management/multilingual-errors.md)

**Personas:**

* **marketer:** Can select Add languages in an Email, Mobile message or Push notification campaign or journey and select previously created Language settings. Can select Send to translate to forward the content to the previously selected Translation provider. Can select Open translation to follow the status of the translation project. Can select Review to activate to display a summary of the campaign, then select Activate. The page states that after your content is sent for translation, it is no longer editable. Where: "Create multilingual content".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** From the Translation menu under Content management, select Create project in the Projects tab.
* **Success check:** In your Campaign, your translation status has changed to Translation complete.
* **Previous:** Before you create a language project, add your provider: [Add your provider](/help/using/content-management/multilingual-provider.md); Before you create a language project, add locales if needed, as this step is optional: Add locales (optional) (content-management/multilingual-locale.md)

+++

<!-- ai-section-version: 1 | source-hash: 7b1ec00a -->
