---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** A code-based experience surface is an entity designed for user or system interaction, uniquely identified by a surface URI, and the way you specify it in a code-based experience channel configuration depends on the selected platform.

**Intents:**

* Understand what a code-based experience surface can be, from a web page or mobile app to a specific content location, a non-standard display pattern, a content container for non-display purposes, or a wildcard surface.
* Understand the sections that compose a surface URI: Type, Property and Container.
* Find surface URI definition examples for web, mobile, other device types and wildcard surfaces.
* Understand how surface URIs are composed and handled with the Web/Mobile SDK and with the Edge Network APIs.
* Know what to enter to specify the surface in a code-based experience channel configuration for the Web, iOS and Android platforms and for the Other platform.

**Glossary:**

* **Surface:** In code-based experiences, any entity designed for user or system interaction, uniquely identified by a URI. A surface can be seen as a container at any level of hierarchy with an entity (touchpoint) that exists. *(product-specific)*
* **Surface URI:** A precise identifier directing to distinct user interface elements or components within an application. It is composed of a Type (for example web, mobileapp, atm, kiosk, tvcd, service), a Property (page URL or app bundle) and a Container (location on the page/app activity). *(product-specific)*
* **Wildcard surface:** A surface that matches a variety of client-surface definitions, for example a hero image location on every page of your website, which could translate in a surface URI like `web://mydomain.com/*#hero_image`. *(product-specific)*
* **Priority score:** When you have multiple code-based experience actions running on the same surface, the Priority score of the campaign or journey determines what is delivered to the end-user if they qualify for more than one action. *(product-specific)*

**Guardrails:**

* The surface is specified in the application implementation and must match the surface referenced in your code-based experience channel configuration.
* With the Edge Network APIs, the app/page developer must define full surface URIs that include the full path and location where the content will be consumed, because the full URIs are required in this type of implementation.

**Terminology:**

* Canonical name: Surface URI — variants: surface identifier, URI
* Canonical name: Adobe Experience Platform — Acronym: AEP
* Canonical name: Edge Network APIs — variants: AEP Edge Network Server APIs

**FAQ:**

* **What can a code-based experience surface be?** It can be a web page, a mobile app, a desktop app, a specific content location within a larger entity (for example a `div`), or a non-standard display pattern (for example, a kiosk or a desktop app banner).
* **Can a surface be used for non-display purposes?** Yes. A surface can extend to specific pieces of content containers for non-display or abstracted-display purposes, for example JSON blobs delivered to services.
* **Which types of customer implementations does the code-based experience channel support?** Implementations based on the Adobe Experience Platform Web SDK for websites or the Adobe Experience Platform Mobile SDK for mobile apps, and server-side or hybrid implementations using AEP Edge Network Server APIs.
* **What does a web or mobile developer define when using the Web/Mobile SDK?** The web/mobile developer needs to define the granular locations as simple strings, because the Web/Mobile SDK is capable of automatically composing the surface URI based on the current URL/app ID and the location string.
* **How do I specify the surface in a code-based experience channel configuration?** For the Web, iOS and Android platforms, you need to enter the URL/app ID and a location or path to compose the surface. If the platform is Other, you need to enter the full surface URI.

**Examples:**

* Web surface URI: `web://domain.com/path/page.html#element` represents an individual element within a specific page of a specific domain, where an element can be a label such as hero_banner, top_nav, menu or footer.
* iOS app surface URI: `mobileapp://com.vendor.bundle/activity#element` represents a specific element within a native app activity, such as a button or other view element.
* Android app surface URI: `mobileapp://com.vendor.bundle/#element` represents a specific element within a native app.
* Desktop surface URI: `desktop://com.vendor.bundle/#element` represents a specific element within an application, such as a button, menu or hero banner.
* TV app surface URI: `tvcd://com.vendor.bundle/#element` represents a specific element within a smart TV or TV connected device app - bundle ID.
* Service surface URI: `service://servicename/#element` represents a server-side process or other manual entity.
* Kiosk and ATM surface URIs: `kiosk://location/screen#element` and `atm://location/screen#element` are examples of potential additional surface types that can be added easily.
* Wildcard web surface URI: `wildcard:web://domain.com/*#element` represents an individual element in each of the pages under a specific domain.
* Wildcard web surface URI: `wildcard:web://*domain.com/*#element` represents an individual element in each of the pages under all domains that end with "domain.com".

**Related pages:**

* For the implementation prerequisites of code-based experiences: [application implementation](/help/using/code-based/code-based-prerequisites.md)
* To create the code-based experience channel configuration that references the surface: [code-based experience channel configuration](/help/using/code-based/code-based-configuration.md)
* To learn more about the Priority score used when several code-based experience actions run on the same surface: [Assign priority scores](/help/using/conflict-prioritization/priority-scores.md)

**Personas:**

* **admin:** Can enter the URL/app ID and a location or path to compose the surface for the Web, iOS and Android platforms. Can enter the full surface URI when the platform is Other. The page states that the surface is specified in the application implementation and must match the surface referenced in your code-based experience channel configuration. Where: "URI composition".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** When creating a code-based experience channel configuration for the Web, iOS or Android platform, enter the URL/app ID and a location or path.

+++

<!-- ai-section-version: 1 | source-hash: 208198f7 -->
