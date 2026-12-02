---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to implement XDM views in single-page applications (SPAs) with Adobe Experience Platform Web SDK, so that marketers can run web personalization and experimentation campaigns on SPAs via the Journey Optimizer web visual editor.

**Intents:**

* Understand how single-page applications (SPAs) differ from traditional websites that work on "page-to-page" navigation models.
* Determine all XDM views in a single-page application that you want to personalize.
* Implement the `sendEvent()` function with `renderDecisions` set to `true` and the corresponding XDM view passed in `xdm.web.webPageDetails.viewName`.
* Complete the one-time developer setup that allows marketers to discover XDM views inside the Journey Optimizer web editor and apply content modifications for them.
* Invoke the `sendEvent()` function in React for a hypothetical e-commerce SPA, for an A/B test on the home page or for personalized products.

**Glossary:**

* **Single-page application (SPA):** A modern web application that adopts a model that propels rapid use of browser UI rendering, which is often independent of page reloads. Experiences can be triggered by customer interactions, such as scrolls, clicks, and cursor movements.
* **Multi-page application:** The "page-to-page" navigation model of traditional websites, where website designs are tightly coupled to URLs and transitions from one web page to another require a page load.
* **View** *(product-specific)*: A logical group of visual elements which together make up an SPA experience. A single-page application can be considered as transitioning through views, instead of URLs, based on user interactions. A view can typically represent a whole site, a single page or grouped visual elements within a page.

**Prerequisites and permissions:**

* Adobe Experience Platform Web SDK is installed, and the web channel prerequisites page is checked, as the first step of the one-time developer setup for XDM views.

**Terminology:**

* Canonical name: Single-page application — Acronym: SPA — variants: single-page applications, SPAs
* Canonical name: Experience Data Model — Acronym: XDM
* Canonical name: XDM view — variants: view, views
* Canonical name: Journey Optimizer web visual editor — variants: Journey Optimizer web editor, Adobe Journey Optimizer Web visual editor
* Canonical name: Adobe Experience Platform Web SDK — variants: Web SDK
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer

**FAQ:**

* **What are the benefits of using Web SDK for single-page applications?** Web SDK offers the ability to cache all offers on page-load to reduce multiple server calls to a single server call, and shows offers immediately via the cache, without lag time introduced by traditional server calls. A one-time developer setup enables marketers to create and run personalization and experimentation activities via the Adobe Journey Optimizer Web visual editor on your SPA.
* **Where must the XDM view be passed?** The XDM view must be passed in `xdm.web.webPageDetails.viewName`, in a `sendEvent()` call with `renderDecisions` set to `true`.
* **What happens on the first `sendEvent()` call?** On the first `sendEvent()` call, all XDM views that should be rendered to the end-user are fetched and cached. Subsequent `sendEvent()` calls with XDM views passed in are read from the cache and rendered without a server call.
* **Can a view be created when the website URL does not change?** Yes. In the page example, when the customer selects the ALL MEN'S PRODUCTS button, the website URL does not change, but a view can be created to represent only the second row of products that are shown.
* **What does implementing `sendEvent()` with XDM views allow marketers to do?** It allows marketers to discover these views inside the Journey Optimizer web editor and apply content modifications for them.

**Examples:**

* Views on a hypothetical online e-commerce site: a view named "home" for the entire home screen; a view named "men" for the entirety of the Men page; a view named "products" for the four products shown on the products site; a view named "products-page-2" for only the second row of products shown after the ALL MEN'S PRODUCTS button; a view named "cart" for the cart screen, or a different view inside the checkout screen to handle the recommended products below.
* Example 1: A/B test home page: to run A/B tests on the whole home site, `sendEvent()` must be invoked with the XDM `viewName` set to `home`. The React sample calls an `onViewChange()` function through `history.listen(onViewChange)` (react router v4) or `onUpdate={onViewChange}` on the `Router` (react router v3).
* Example 2: Personalized products: the marketing team personalizes the second row of products by changing the price label color to red after a user clicks to see all Men products. In the React sample, the `handleLoadMoreClicked()` function increments the page number and calls `onViewChange('PRODUCTS-PAGE-' + page)`, which invokes `sendEvent()` with that `viewName`.

**Related pages:**

**Personas:**

* **developer:** Can implement the `sendEvent()` function with `renderDecisions` set to `true` and the corresponding XDM view passed in `xdm.web.webPageDetails.viewName`. The page states that on the first `sendEvent()` call, all XDM views that should be rendered to the end-user will be fetched and cached. Where: "Implementing XDM views".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Install Adobe Experience Platform Web SDK and check the web channel prerequisites page.
* **Success check:** Marketers are able to discover these views inside the Journey Optimizer web editor and apply content modifications for them.
* **Previous:** As the first step of the one-time developer setup, check the web channel prerequisites page: [web channel prerequisites](/help/using/web/web-prerequisites.md)

+++

<!-- ai-section-version: 1 | source-hash: f36e19cb -->
