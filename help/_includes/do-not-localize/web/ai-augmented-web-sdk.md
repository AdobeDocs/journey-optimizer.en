---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Adobe Experience Platform Web SDK can deliver and render personalized experiences managed in Adobe Journey Optimizer to the web channel; this page explains how to enable Adobe Journey Optimizer with the Web SDK, render the personalized content and debug the implementation.

**Intents:**

* Add the `renderDecisions` option to your events and set it to `true` for automatic rendering of delivered Journey Optimizer content propositions on your web page surfaces.
* Optionally specify additional surfaces in your events, in the `personalization.surfaces` option of the `sendEvent` command or in the corresponding Surfaces configuration of the Send event action of the Web SDK Extension.
* Add a prehiding snippet to hide only certain portions of the page while fetching experiences.
* Debug Adobe Journey Optimizer personalization implementations with Web SDK debugging, and with the Adobe Journey Optimizer debug traces available when troubleshooting using Adobe Experience Platform Assurance.

**Glossary:**

* **Surface** *(product-specific)*: A web surface is a web page or location on a page identified by a URI where the Adobe Journey Optimizer experience content will be delivered.
* **Propositions** *(product-specific)*: In Adobe Journey Optimizer, propositions correlate to the experience selected from a Journey Optimizer Campaign.

**Prerequisites and permissions:**

* Set up Adobe Experience Cloud Visual Editing Helper.
* Enable Adobe Journey Optimizer in your datastream.
* Enable the Active-On-Edge Merge Policy option.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform Web SDK — variants: Experience Platform Web SDK, Web SDK
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform, Platform
* Do not confuse: "Web Channel" (a WYSIWYG editor) ≠ "Code-based Experience Channel" (a non-visual interface). Both can be used to create, activate, and deliver Journey Optimizer Web campaigns and personalization experiences.

**FAQ:**

* **How do I get delivered Journey Optimizer content rendered automatically on my web page?** Set the `renderDecisions` option to `true` in your events. When `renderDecisions` is set to `true` in the `sendEvent` command, Adobe Journey Optimizer propositions for web surfaces are automatically rendered by the Web SDK.
* **Which surface does the Web SDK include in the request by default?** By default, the Web SDK automatically generates the web surface for the current web page and includes it in the request to the Edge Network.
* **Where are event surfaces included in the request?** Event surfaces are included in the `query.personalization.surfaces` request field.
* **How are Adobe Journey Optimizer propositions for web surfaces processed?** They are processed in a similar manner to the `__view__` decision scope propositions.
* **How do I find Adobe Journey Optimizer debug traces in Assurance?** Check for events with the `AJO:` prefix.

**Examples:**

* Additional surfaces in the `sendEvent` command: `"personalization": { "surfaces": [ "web://my.site.com/about.html", "web://my.site.com/contact.html" ] }`.
* Sample Journey Optimizer content proposition: `"scope": "web://ajostage.weebly.com/"`, `"decisionProvider": "AJO"` in `scopeDetails`, and an item with the schema `https://ns.adobe.com/personalization/dom-action` and `"type": "setHtml"`.

**Related pages:**

* To use a WYSIWYG editor to create, activate, and deliver Journey Optimizer Web campaigns: [Web Channel](/help/using/web/get-started-web.md)
* To use a non-visual interface to create, activate, and deliver Journey Optimizer Web campaigns: [Code-based Experience Channel](/help/using/code-based/get-started-code-based.md)
* To go through the prerequisites before using Adobe Journey Optimizer: [prerequisites](/help/using/web/web-prerequisites.md)

**Personas:**

* **developer:** Can set the `renderDecisions` option to `true` in the `sendEvent` command for automatic rendering of delivered Journey Optimizer content propositions. Can specify additional surfaces in the `personalization.surfaces` option of the `sendEvent` command. Can find event surfaces in the `query.personalization.surfaces` request field. Can check for events with the `AJO:` prefix when troubleshooting using Adobe Experience Platform Assurance. Where: "Intents".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Go through the prerequisites, such as enabling Adobe Journey Optimizer in your datastream.
* **Previous:** Before adding the `renderDecisions` option to your events, go through the prerequisites: [prerequisites](/help/using/web/web-prerequisites.md)

+++

<!-- ai-section-version: 1 | source-hash: 9d51706d -->
