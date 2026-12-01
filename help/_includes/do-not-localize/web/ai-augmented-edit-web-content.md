---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to edit the content of a web experience added to a journey or a campaign with the Journey Optimizer web designer, including components, personalization, breadcrumbs, Browse mode and device size.

**Intents:**

* Open the web designer by selecting Edit content from the Action tab of the campaign or of the Action activity with the Web channel selected in the journey, then Edit web page.
* Enter a URL matching a pages matching rule so that the changes are applied to all pages matching the rule.
* Edit, duplicate, delete or hide elements of the page, and edit their styles such as background, typography, border, size, position, spacing, effects or inline styles from the right panel.
* Add Divider, HTML, Image, Heading, Paragraph and Link components to the web page with Insert before or Insert after.
* Add personalization to a container with the personalization icon of the contextual menu bar and the personalization editor.
* Navigate the page with the breadcrumbs, the Browse mode, and change the device size or the zoom of the web designer display.

**Glossary:**

* **Web designer** *(product-specific)*: the Journey Optimizer editor used to edit the content of your site once a web experience is added to a journey or a campaign. The page states that it is mostly similar to the Email Designer.
* **Adobe Experience Cloud Visual Helper** *(product-specific)*: the Chrome browser extension that powers web authoring in Journey Optimizer.
* **Pages matching rule** *(product-specific)*: a rule you created; when editing, you must enter any URL matching this rule, and the changes are applied to all pages matching the rule.
* **Breadcrumbs**: displayed with Expand/Collapse Breadcrumbs on the lower left side of the screen; they quickly display information about the selected element, highlight the corresponding element in the editor on hover, and let you navigate to any parent, sibling, or child element within the visual editor.
* **Design mode**: the default mode of the web designer, in which you perform the changes on the page.
* **Browse mode** *(product-specific)*: the mode from which you can navigate to the exact page from the selected configuration you want to personalize.

**Guardrails:**

* Changes made while editing a web experience with a specific device size apply to all sizes and devices as long as the selectors are the same, not just the device size you are working in. Editing in the normal desktop view also applies the changes to all screen sizes.
* Currently, Journey Optimizer does not support device size-specific page changes. If you have a separate mobile website with a separate site structure, you should make the changes specific to your mobile site in a different campaign.
* The zoom focus of the web designer can be changed from 25% to 400%.

**Prerequisites and permissions:**

* A web experience added to a journey or a campaign.
* To access and author web pages in the Journey Optimizer user interface, make sure you follow the prerequisites listed on the web channel prerequisites page.
* The web page must include the Adobe Experience Platform Web SDK.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Web designer — variants: web content designer, visual editor, editor
* Do not confuse: "Design mode" (default, where you perform the changes) ≠ "Browse mode" (where you navigate to the exact page you want to personalize).

**FAQ:**

* **How do I start editing my web content?** From the Action tab of the campaign or of the Action activity with the Web channel selected in the journey, select Edit content, then Edit web page. The web designer displays.
* **Which URL do I enter when I use a pages matching rule?** You must enter any URL matching this rule; the changes are applied to all pages matching the rule. If you entered a single URL as the web configuration, the URL to personalize is already populated.
* **What happens if the website fails to load?** A message displays suggesting that you install the Visual Editing Helper browser extension. Tips for troubleshooting are in the web channel prerequisites page.
* **How do I edit a page that is behind authentication or not available from the start at a certain URL?** Swap to Browse mode, for example to authenticate and navigate to your account page or your cart page, then switch back to Design mode to perform the changes on your desired page.
* **How do I unselect a component?** Select ESC in the contextual blue banner displayed on top of the canvas.
* **Do changes made in a specific device size apply only to that size?** No. As long as the selectors are the same, these changes apply to all sizes and devices.

**Examples:**

* Browse mode: authenticate, navigate to your account page or to your cart page, and then switch back to Design mode to perform the changes on that page.
* Browse mode also enables you to navigate through all the views of your website when authoring single-page applications.
* Predefined device sizes include Tablet and Mobile landscape; you can also define a custom size by entering the desired number of pixels.

**Related pages:**

* To add a web experience to a journey or a campaign before editing it: [added a web experience](/help/using/web/create-web.md)
* For the prerequisites to access and author web pages, the visual authoring prerequisites and troubleshooting tips: [Web channel prerequisites](/help/using/web/web-prerequisites.md)
* To view and manage the modifications added to your web experience: [Manage modifications](/help/using/web/manage-web-modifications.md)
* To monitor your web campaigns: [Monitor your web campaigns](/help/using/web/monitor-web-experiences.md)
* For more on designing content, since the web content designer is mostly similar to the Email Designer: [designing content with Journey Optimizer](/help/using/email/get-started-email-design.md)
* For the Divider, HTML, Image and Text components of the Email Designer: [Use Email Designer content components](/help/using/email/content-components.md)
* To build personalization with the personalization editor: [Add personalization](/help/using/personalization/personalization-build-expressions.md)
* To author single-page applications with Browse mode: [Author single-page applications](/help/using/web/web-spa.md)

**Personas:**

* **marketer:** Can open the web designer from the Action tab with Edit content, then Edit web page. Can select any element from the canvas and edit, duplicate, delete or hide it. Can edit its background, typography, border, size, position, spacing, effects or inline styles from the right panel. The page states that the web page must include the Adobe Experience Platform Web SDK. Where: "Work with the web designer".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** From the Action tab of the campaign or of the Action activity with the Web channel selected in the journey, select Edit content.
* **Success check:** The web designer displays.
* **Previous:** Before editing the content, a web experience is added to a journey or a campaign: [added a web experience](/help/using/web/create-web.md)

+++

<!-- ai-section-version: 1 | source-hash: f103dd7d -->
