---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Design templates in Adobe Experience Manager, send them to Adobe Journey Optimizer, and personalize and use them as content templates in the Email Designer.

**Intents:**

* Send an Adobe Experience Manager template to Journey Optimizer by selecting Send to from the advanced menu, entering the Name of the content template and selecting the target Sandbox.
* Incorporate Journey Optimizer personalization syntax into an Adobe Experience Manager template to enhance its customization capabilities.
* Access an imported template from the Content template menu in Journey Optimizer and select Edit content to add custom personalization.
* Assign custom or core data usage labels to an imported template with the Manage access button in the Template properties window.
* Use the content template when creating a new email by browsing the Saved templates collection and selecting Use this template.
* Preview how personalized content from an Experience Manager template will appear in the message with Simulate content or Simulate content (AEP profiles).

**Glossary:**

* **Content template** *(product-specific)*: The form an Experience Manager template takes once it is sent to Journey Optimizer; it is added to the content templates of the selected sandbox.
* **Outbound Marketing** *(product-specific)*: The entry selected from the Adobe Experience Manager homepage to start exporting a template to Journey Optimizer.
* **Alert button** *(product-specific)*: A button on the imported template that lets you quickly check if any important settings are missing.
* **Saved templates** *(product-specific)*: The collection browsed when creating a new email to find and use a content template.
* **Simulate content** *(product-specific)*: Tests content variations with sample input data or AI auto-generation.
* **Simulate content (AEP profiles)** *(product-specific)*: Selected from the Simulate content dropdown to preview the message with test profiles; personalized elements are automatically replaced with the corresponding data from the selected test profile.

**Guardrails:**

* Integration with Adobe Experience Manager is currently available as a beta to select users only.
* Proper Journey Optimizer syntax is required for personalization in the Experience Manager template to be effective.
* Bulk template export is not currently supported; templates must be exported individually.
* Syncing between Experience Manager and Journey Optimizer is currently not available.
* To edit and personalize an imported template, you will only be able to use the compatibility mode.

**Prerequisites and permissions:**

* The capability is available with Adobe Experience Manager as a Cloud Service.
* As a part of the beta program, the Cloud Service configuration is performed by Adobe in Adobe Experience Manager to connect to Adobe Journey Optimizer.
* To create, edit and delete content templates in Adobe Journey Optimizer, you must have the Manage Library Items permission included in the Content Library Manager product profile.

**Terminology:**

* Canonical name: Adobe Experience Manager — Acronym: AEM — variants: Experience Manager
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Object level access control — Acronym: OLAC — variants: Object Level Access Control
* Canonical name: Adobe Experience Platform — Acronym: AEP

**FAQ:**

* **Can I export several Experience Manager templates at once?** No. Bulk template export is not currently supported; templates must be exported individually.
* **What do I do if I change an Experience Manager template after sending it to Journey Optimizer?** Syncing between Experience Manager and Journey Optimizer is currently not available. If changes are made to an Experience Manager template after it has been sent, you will need to re-export the template and re-send it to Journey Optimizer.
* **How do I know the export is complete?** The user interface shows the message "Template "XX" sent successfully to AJO".
* **Where does the exported template appear in Journey Optimizer?** It is added to the Adobe Journey Optimizer content templates of the sandbox selected during the export.
* **Which mode can I use to edit and personalize an imported template?** You will only be able to use the compatibility mode.
* **What happens to personalized elements in the message preview?** They are automatically replaced with the corresponding data from the selected test profile. Additional test profiles can be added through the Manage test profiles button.

**Related pages:**

* To write personalization in the Experience Manager template: [Personalization syntax](/help/using/personalization/personalization-syntax.md)
* For the Manage Library Items permission of the Content Library Manager product profile: [Journey Optimizer built-in Roles](/help/using/administration/ootb-product-profiles.md)
* To assign data usage labels with Manage access: [Learn more about Object Level Access Control (OLAC)](/help/using/administration/object-based-access.md)
* To further personalize the template with Edit content: [Design emails](/help/using/email/get-started-email-design.md)
* When the content template is ready: [test and validate it](/help/using/content-management/content-templates.md)
* To build the email content: [Design content from scratch in Journey Optimizer](/help/using/email/content-from-scratch.md)
* To preview personalized content: [Learn more about preview and test profiles](/help/using/content-management/preview-test.md)
* To complete the configuration and send the message: [journey](/help/using/building-journeys/journey-gs.md)
* To complete the configuration and send the message: [campaign](/help/using/campaigns/create-campaign.md)

**Personas:**

* **marketer:** Can send an Adobe Experience Manager template to Journey Optimizer by selecting Send to from the advanced menu, entering the Name of the content template and selecting the target Sandbox. Can access the imported template from the Content template menu in Journey Optimizer and select Edit content to add custom personalization. Can use the content template when creating a new email by browsing the Saved templates collection and selecting Use this template. The page states that bulk template export is not currently supported; templates must be exported individually. Where: "Intents".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** From your Adobe Experience Manager homepage, select Outbound Marketing.
* **Success check:** Once the export is complete, the user interface shows the message "Template "XX" sent successfully to AJO".
* **Next:** When your content template is ready: [test and validate it](/help/using/content-management/content-templates.md); When your email is ready, to complete the configuration of your journey and activate it to send the message: [journey](/help/using/building-journeys/journey-gs.md)

+++

<!-- ai-section-version: 1 | source-hash: 4bbf1879 -->
