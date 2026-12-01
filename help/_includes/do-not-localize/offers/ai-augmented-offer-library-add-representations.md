---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to add and configure representations of an offer in the legacy Decision Management capability (channel, placement, content, destination link and language) and how to personalize representations with context data passed in the Edge decisioning call.

**Intents:**

* Add one or multiple representations to an offer: select the Channel and a placement for each representation, and use the Add representation button to add as many representations as needed.
* Browse all the placements with the button next to the Placement drop-down list, and filter them according to their channel and/or content type.
* Add content to a representation: an image from the Asset library when the selected placement is image-type, an HTML or JSON file from the Asset Library when the selected placement is HTML-type, content from an external public location with the URL option, or text with the Custom option.
* Specify a Destination link when adding content such as an image or URL, and select the language of a representation to help identify and manage what to display to the users.
* Personalize URLs, the Destination link URL and custom text with the personalization editor. For URLs, use the personalization editor to retrieve Profile attributes stored in Adobe Experience Platform using union schemas.
* Personalize representations dynamically with context data passed in the Edge decisioning call.

**Glossary:**

* **Representation** *(product-specific)*: A way an offer is displayed at a place in a message, for example in a top banner with an image, as text in a paragraph, or as an HTML block.
* **Adobe Experience Cloud Asset library** *(product-specific)*: A centralized repository of assets provided by Adobe Experience Manager Assets, from which you can add images, HTML or JSON content to a representation.
* **Destination link** *(product-specific)*: The page to which the users who click the offer will be directed.
* **Context data**: Data passed in the Edge decisioning call that you can use to personalize representations dynamically. You incorporate the context data variable directly within the representation content by using the `profile.timeSeriesEvents.` namespace.

**Guardrails:**

* Only the available placements for the selected channel display in the Placement drop-down list.
* Only content corresponding to the placement's content type is available for use in a representation.
* When you use the personalization editor in Decision management, only a subset of functions is supported.
* The Custom option is not available for image-type placements.
* For custom text content, only the Profile attributes, Audiences and Helper functions sources are available for Decision Management.

**Prerequisites and permissions:**

* To work with Adobe Experience Manager Assets Essentials, you need to deploy Assets Essentials for your organization.
* To work with Adobe Experience Manager Assets Essentials, make sure that users are a part of the Assets Essentials Consumer Users or/and Assets Essentials Users Product profiles.

**Terminology:**

* Canonical name: Decision Management — variants: Decision management
* Canonical name: Adobe Experience Cloud Asset library — variants: Asset library, Asset Library
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Adobe Experience Manager — Acronym: AEM
* Do not confuse: "Decision Management" (the legacy capability whose offer representations this page covers) ≠ "Decisioning" (the new capability, which uses Decision items).

**FAQ:**

* **Why add several representations to an offer?** The more representations an offer has, the more opportunities exist to use the offer in different placement contexts.
* **Which placements display in the Placement drop-down list?** Only the available placements for the selected channel. You can also use the button next to the Placement drop-down list to browse all the placements.
* **Can I add custom text to an image-type placement?** No. The Custom option is not available for image-type placements.
* **Can I reuse an HTML email template created in Adobe Experience Manager in an offer?** Yes. Instead of creating a new file, you can upload the template into the Asset Library and select the HTML or JSON file of your choice in a representation when the selected placement is HTML-type.
* **How do I use context data in an offer representation?** When context data is passed in the Edge decisioning call, incorporate the context data variable directly within the representation content by using the `profile.timeSeriesEvents.` namespace.
* **Are all personalization editor functions supported in Decision management?** No. Only a subset of functions is supported; see Supported functions in the personalization editor.

**Examples:**

* Personalized URL content: to personalize the image shown as an offer, users who favor city vacations see the NYC skyline and users who favor beach vacations see the Hawaii northshore.
* Context data: you can tailor the representation of an offer based on real-time factors such as current weather conditions at the moment the decision is made.
* Context data syntax to personalize an offer's representation based on users' operating systems: `{%#if profile.timeSeriesEvents.device.model = "Apple"%}ios{%else%}android{%/if%}`. The corresponding Edge decisioning request passes `"device": { "model": "Apple" }` in the `xdm` object of the request body.

**Related pages:**

* For representations in the new Decisioning capability: [Decision items](/help/using/experience-decisioning/items.md)
* To find out which capability you are using: [Learn about Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* For the functions supported in Decision management: [Supported functions in the personalization editor](/help/using/offers/offer-library/personalization-editor-supported-functions.md)
* To learn more about personalization with the personalization editor: [personalization](/help/using/personalization/personalize.md)
* For the call in which context data is passed: [Edge decisioning](/help/using/offers/api-reference/offer-delivery-api/edge-decisioning-api.md)

**Personas:**

* **marketer:** Can select the Channel and a placement for each representation. Can add content with the Asset library, URL or Custom option. Can specify a Destination link when adding content such as an image or URL. Can use the Add representation button to add as many representations as needed. The page states that the Custom option is not available for image-type placements. Where: "Configure the offer's representations".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** For the first representation, select the Channel that will be used.

+++

<!-- ai-section-version: 1 | source-hash: 69acbb5c -->
