---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Adobe Experience Manager Content Advisor enables unified, AI-powered discovery of Assets, Dynamic media and Content Fragments directly within Journey Optimizer authoring workflows.

**Intents:**

* Open Adobe Experience Manager Content Advisor from the Personalization Editor of an HTML or Text component in email content, through Assets or AEM Content Fragment, then Open AEM Content Advisor.
* Search for assets using natural language instead of exact keywords or file names, for example "coffee in the mountains", in your preferred language.
* Upload a marketing brief document to surface assets that align with your campaign context.
* View the metadata and properties of an asset, such as dimensions, file size, creation date and tags, using the Info icon.
* Access dynamic renditions, smart crops and on-the-fly modifications in the Dynamic Media panel, and enter modifiers in the panel to create custom renditions.
* Browse Content Fragments in thumbnail or table view, preview their JSON structure, and open a Content Fragment in Adobe Experience Manager for editing.

**Glossary:**

* **Adobe Experience Manager Content Advisor** *(product-specific)*: Replaces deterministic discovery with standardized intent-driven discovery from a unified surface, for Assets, Dynamic media and Content Fragments, directly within Journey Optimizer authoring workflows.
* **AI semantic search** *(product-specific)*: Asset search in natural language; the AI surfaces contextually relevant assets based on meaning and content, not just text matches. Multi-lingual search is also supported.
* **Recent search history** *(product-specific)*: Access to your recent searches to reuse keywords and contexts.
* **Upload brief** *(product-specific)*: Upload of a marketing brief document; the AI analyzes the brief and suggests relevant assets based on the content and requirements described in the document.
* **Asset information panel** *(product-specific)*: Detailed metadata and properties of an asset, opened with the Info icon, including asset dimensions, file size, creation date, tags and other relevant information.
* **Cross-organization repository access** *(product-specific)*: Discovery and selection of assets from repositories across organizations to which you have access, without leaving the Journey Optimizer authoring workflow.
* **Dynamic Media panel** *(product-specific)*: Panel that provides access to dynamic renditions, smart crops and on-the-fly modifications, based on repository configuration.
* **Template view listing** *(product-specific)*: Switch between thumbnail view, which provides visual context, and table view, which shows detailed information in a structured format, to browse Content Fragments.
* **Info panel** *(product-specific)*: For Content Fragments, a right panel opened with the Info icon that displays fragment variations, properties and Referenced By details.
* **Referenced By** *(product-specific)*: Section of the Content Fragment Info panel that shows all Adobe Experience Manager entities where the fragment is used, with links to view these references directly in Adobe Experience Manager.
* **JSON preview** *(product-specific)*: Preview of the JSON structure of Content Fragments in a tabular format.

**Guardrails:**

* Dynamic Media availability depends on your repository configuration.
* With Scene7, Dynamic Media is available for published assets, except Video and PDF.
* With OpenAPI, Dynamic Media is available for approved assets, except Video.
* With both Scene7 and OpenAPI, Dynamic Media is available when both configurations exist and the asset meets the criteria.
* Scene7 button only: the repository has Scene7 configuration and the asset is published to Dynamic Media.
* OpenAPI button only: the repository has OpenAPI configuration and the asset is approved.
* Both buttons: the repository has both configurations and the asset is both published and approved.

**Terminology:**

* Canonical name: Adobe Experience Manager — Acronym: AEM
* Canonical name: Adobe Experience Manager Content Advisor — variants: AEM Content Advisor, Adobe Experience Manager content advisor
* Canonical name: Content Fragment — variants: content fragment, AEM Content Fragment
* Canonical name: Dynamic Media — variants: Dynamic media

**FAQ:**

* **How do I open Adobe Experience Manager Content Advisor from email content?** In the content editor, hover over an HTML or Text component and select Show the source code (HTML components) or Add Personalization (Text components). In the Personalization Editor, select Assets or AEM Content Fragment, then Open AEM Content Advisor, and select your Adobe Experience Manager repository.
* **Can I search for assets in a language other than the one they were tagged or named in?** Yes. Multi-lingual search is supported, so you can query in your preferred language and still find the right assets regardless of the language in which they were tagged or named.
* **Why do I see only the Scene7 button or only the OpenAPI button in the Dynamic Media panel?** The buttons you see depend on your repository configuration. You see only the Scene7 button when the repository has Scene7 configuration and the asset is published to Dynamic Media, and only the OpenAPI button when the repository has OpenAPI configuration and the asset is approved.
* **Is Dynamic Media available for Video and PDF assets?** With Scene7, Dynamic Media is available for published assets except Video and PDF. With OpenAPI, it is available for approved assets except Video.
* **How do I find where a Content Fragment is used?** Select the Info icon to open the Info panel. Its Referenced By section shows all Adobe Experience Manager entities where the fragment is used, with links to view these references in Adobe Experience Manager.
* **Can I edit a Content Fragment in Adobe Experience Manager from Journey Optimizer?** Yes. Use the icon next to the title to open the Content Fragment directly in Adobe Experience Manager for editing.

**Personas:**

* **marketer:** Can open Adobe Experience Manager Content Advisor from the Personalization Editor of an HTML or Text component, through Assets or AEM Content Fragment. Can search for assets in natural language, reuse recent searches and upload a marketing brief document to surface relevant assets. Can view asset metadata and properties using the Info icon. Can enter modifiers in the Dynamic Media panel to create custom renditions. Can browse Content Fragments in thumbnail or table view, preview their JSON structure and open them in Adobe Experience Manager for editing. The page states that Dynamic Media availability depends on your repository configuration. Where: "Available capabilities".

**Onboarding:**

* **Level:** Beginner, Intermediate
* **First minimal step:** Create a campaign in Adobe Journey Optimizer and add a channel action, for example Email.

+++

<!-- ai-section-version: 1 | source-hash: 5af1a9ae -->
